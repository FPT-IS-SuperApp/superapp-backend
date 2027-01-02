import base64
import json
import threading
import time
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs

import pytest
from pydantic import SecretStr

from app import keycloak
from app.config import get_settings


@pytest.fixture
def server():
    """Máy chủ HTTP giả Keycloak, ghi lại yêu cầu nhận được."""
    requests, replies = [], []

    class Handler(BaseHTTPRequestHandler):
        def do_POST(self):
            form = parse_qs(self.rfile.read(int(self.headers["Content-Length"])).decode())
            requests.append((self.path, {key: value[0] for key, value in form.items()}))
            status, body = replies.pop(0)
            self.send_response(status)
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, *args):
            pass

    httpd = HTTPServer(("127.0.0.1", 0), Handler)
    thread = threading.Thread(target=httpd.serve_forever)
    thread.start()
    settings = get_settings().model_copy(
        update={
            "keycloak_internal_url": f"http://127.0.0.1:{httpd.server_port}/realms/superapp",
            "keycloak_client_secret": SecretStr("s"),
        }
    )
    yield settings, requests, replies
    httpd.shutdown()
    thread.join()
    httpd.server_close()


def token_reply(settings) -> bytes:
    claims = {
        "iss": settings.keycloak_issuer,
        "aud": settings.keycloak_client_id,
        "exp": time.time() + 60,
        "nonce": "n",
        "sub": "kc-an",
        "email": "an@example.com",
        "name": "An",
    }
    payload = base64.urlsafe_b64encode(json.dumps(claims).encode()).rstrip(b"=").decode()
    return json.dumps({"id_token": f"h.{payload}.s", "refresh_token": "r"}).encode()


def test_fetch_login_calls_internal_url_but_checks_public_issuer(server):
    settings, requests, replies = server
    replies.append((200, token_reply(settings)))
    login = keycloak.fetch_login(settings, "code-1", "n", "verifier-1")
    assert (login.profile.subject, login.refresh_token) == ("kc-an", "r")
    path, form = requests[0]
    assert path == "/realms/superapp/protocol/openid-connect/token"
    assert form == {
        "grant_type": "authorization_code",
        "code": "code-1",
        "redirect_uri": settings.keycloak_redirect_uri,
        "code_verifier": "verifier-1",
        "client_id": settings.keycloak_client_id,
        "client_secret": "s",
    }


def test_end_session(server):
    settings, requests, replies = server
    replies.append((204, b""))
    keycloak.end_session(settings, "r")
    path, form = requests[0]
    assert path == "/realms/superapp/protocol/openid-connect/logout"
    assert form["refresh_token"] == "r"


@pytest.mark.parametrize(
    ("reply", "error"),
    [
        ((400, b'{"error": "invalid_grant"}'), keycloak.LoginRejected),
        ((401, b"khong phai json"), keycloak.LoginRejected),
        ((503, b""), keycloak.KeycloakUnavailable),
        ((200, b"khong phai json"), keycloak.KeycloakUnavailable),
    ],
)
def test_fetch_login_errors(server, reply, error):
    settings, _, replies = server
    replies.append(reply)
    with pytest.raises(error):
        keycloak.fetch_login(settings, "c", "n", "v")


def test_keycloak_is_down():
    settings = get_settings().model_copy(
        update={"keycloak_internal_url": "http://127.0.0.1:1/realms/superapp"}
    )
    with pytest.raises(keycloak.KeycloakUnavailable):
        keycloak.end_session(settings, "r")
