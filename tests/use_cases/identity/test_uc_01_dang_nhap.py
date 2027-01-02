import base64
import json
import time
from urllib.parse import parse_qs, urlsplit

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import text

from app import keycloak as keycloak_client
from app.api.main import app
from app.config import get_settings
from app.keycloak import KeycloakUnavailable, Login, LoginRejected, Profile, read_id_token

ISSUER = "http://localhost:8080/realms/superapp"
AN = Profile("kc-an", "an@example.com", "An", None)


@pytest.fixture
def client(db):
    return TestClient(app, follow_redirects=False)


@pytest.fixture
def keycloak(monkeypatch):
    """Thay lời gọi tới Keycloak. Đặt keycloak["result"] là hồ sơ hoặc lỗi cần trả."""
    fake = {"result": AN, "calls": [], "ended": []}

    def fetch_login(settings, code, nonce, verifier):
        fake["calls"].append((code, nonce, verifier))
        if isinstance(fake["result"], Exception):
            raise fake["result"]
        return Login(fake["result"], "refresh-1")

    monkeypatch.setattr(keycloak_client, "fetch_login", fetch_login)
    monkeypatch.setattr(
        keycloak_client, "end_session", lambda settings, token: fake["ended"].append(token)
    )
    return fake


def start(client):
    response = client.get("/auth/login")
    assert response.status_code == 302
    return response, parse_qs(urlsplit(response.headers["location"]).query)


def login(client):
    _, query = start(client)
    return client.get("/auth/callback", params={"code": "c", "state": query["state"][0]})


def bearer(session):
    return {"Authorization": f"Bearer {session['accessToken']}"}


def test_login_redirects_to_keycloak(client):
    response, query = start(client)
    assert response.headers["location"].startswith(f"{ISSUER}/protocol/openid-connect/auth?")
    assert query["client_id"] == ["test-client"]
    assert query["redirect_uri"] == ["http://localhost:8000/auth/callback"]
    assert query["code_challenge_method"] == ["S256"]
    assert "HttpOnly" in response.headers["set-cookie"]


def test_first_login_creates_user_with_user_role(client, keycloak, db):
    response = login(client)
    assert response.status_code == 200
    assert response.headers["cache-control"] == "no-store"
    session = response.json()
    assert session["user"]["displayName"] == "An"
    assert session["user"]["roles"] == ["user"]
    assert client.get("/me", headers=bearer(session)).json() == session["user"]
    with db() as connection:
        stored = connection.scalar(text("SELECT token_hash FROM sessions"))
    assert session["accessToken"] not in stored


def test_second_login_updates_the_same_user_and_keeps_roles(client, keycloak, db):
    first = login(client).json()["user"]
    with db.begin() as connection:
        connection.execute(
            text(
                "INSERT INTO user_roles (user_id, role_id)"
                " SELECT :id, id FROM roles WHERE name = 'admin'"
            ),
            {"id": first["id"]},
        )
    keycloak["result"] = Profile("kc-an", "an.moi@example.com", "An Mới", None)
    second = login(client).json()["user"]
    assert second["id"] == first["id"]
    assert second["email"] == "an.moi@example.com"
    assert second["roles"] == ["user", "admin"]


def test_second_login_keeps_department(client, keycloak, db):
    login(client)
    with db.begin() as connection:
        connection.execute(
            text(
                "WITH d AS (INSERT INTO departments (name) VALUES ('Kinh doanh') RETURNING id)"
                " UPDATE users SET department_id = d.id FROM d"
            )
        )
    login(client)
    with db() as connection:
        assert connection.scalar(text("SELECT department_id FROM users")) is not None


def test_ac_01_3_old_session_is_rejected_after_logout(client, keycloak):
    session = login(client).json()
    assert client.post("/auth/logout", headers=bearer(session)).status_code == 204
    assert client.get("/me", headers=bearer(session)).status_code == 401


def test_logout_ends_keycloak_session(client, keycloak):
    session = login(client).json()
    client.post("/auth/logout", headers=bearer(session))
    assert keycloak["ended"] == ["refresh-1"]


def test_logout_succeeds_when_keycloak_is_down(client, keycloak, monkeypatch):
    def end_session(settings, token):
        raise KeycloakUnavailable("x")

    monkeypatch.setattr(keycloak_client, "end_session", end_session)
    session = login(client).json()
    assert client.post("/auth/logout", headers=bearer(session)).status_code == 204
    assert client.get("/me", headers=bearer(session)).status_code == 401


def test_expired_session_is_rejected(client, keycloak, db):
    session = login(client).json()
    with db.begin() as connection:
        connection.execute(text("UPDATE sessions SET expires_at = now()"))
    assert client.get("/me", headers=bearer(session)).status_code == 401


def test_locked_user_cannot_login_or_use_old_session(client, keycloak, db):
    session = login(client).json()
    with db.begin() as connection:
        connection.execute(text("UPDATE users SET is_active = false"))
    assert client.get("/me", headers=bearer(session)).status_code == 401
    assert login(client).status_code == 403


@pytest.mark.parametrize("headers", [{}, {"Authorization": "Bearer sai"}])
def test_missing_or_wrong_token(client, headers):
    assert client.get("/me", headers=headers).status_code == 401


def test_callback_rejects_wrong_state(client, keycloak):
    start(client)
    response = client.get("/auth/callback", params={"code": "c", "state": "sai"})
    assert response.status_code == 400
    assert keycloak["calls"] == []


def test_callback_rejects_missing_cookie(client, keycloak):
    assert client.get("/auth/callback?code=c&state=").status_code == 400
    assert keycloak["calls"] == []


def test_callback_when_user_cancels(client, keycloak):
    _, query = start(client)
    response = client.get(
        "/auth/callback", params={"error": "access_denied", "state": query["state"][0]}
    )
    assert response.status_code == 400
    assert keycloak["calls"] == []


@pytest.mark.parametrize(
    ("error", "status"), [(LoginRejected("x"), 400), (KeycloakUnavailable("x"), 502)]
)
def test_callback_when_keycloak_fails(client, keycloak, error, status):
    keycloak["result"] = error
    assert login(client).status_code == status


def test_login_is_unavailable_without_config(client, monkeypatch):
    monkeypatch.setattr(get_settings(), "keycloak_issuer", "")
    assert client.get("/auth/login").status_code == 503


def id_token(**changes):
    claims = {
        "iss": ISSUER,
        "aud": "test-client",
        "exp": time.time() + 60,
        "nonce": "n",
        "sub": "kc-an",
        "email": "an@example.com",
        "name": "An",
    } | changes
    payload = base64.urlsafe_b64encode(json.dumps(claims).encode()).rstrip(b"=").decode()
    return f"header.{payload}.signature"


def test_read_id_token():
    assert read_id_token(get_settings(), id_token(), "n") == AN


@pytest.mark.parametrize(
    "changes",
    [
        {"iss": "https://example.com"},
        {"aud": "app-khac"},
        {"exp": 1},
        {"nonce": "khac"},
        {"sub": None, "exp": None},
    ],
)
def test_read_id_token_rejects_bad_claims(changes):
    with pytest.raises(LoginRejected):
        read_id_token(get_settings(), id_token(**changes), "n")


def test_read_id_token_rejects_garbage():
    with pytest.raises(LoginRejected):
        read_id_token(get_settings(), "khong-phai-jwt", "n")
