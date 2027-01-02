"""Đăng nhập qua Keycloak theo OpenID Connect, luồng authorization code có PKCE."""

import base64
import hashlib
import json
import time
from dataclasses import dataclass
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from app.config import Settings


class LoginRejected(Exception):
    """Keycloak không chấp nhận yêu cầu, hoặc ID token không hợp lệ."""


class KeycloakUnavailable(Exception):
    """Không gọi được Keycloak."""


@dataclass(frozen=True)
class Profile:
    subject: str
    email: str
    fullname: str
    avatar_url: str | None


@dataclass(frozen=True)
class Login:
    profile: Profile
    refresh_token: str


def authorization_url(settings: Settings, state: str, nonce: str, verifier: str) -> str:
    digest = hashlib.sha256(verifier.encode()).digest()
    query = {
        "client_id": settings.keycloak_client_id,
        "redirect_uri": settings.keycloak_redirect_uri,
        "response_type": "code",
        "scope": "openid email profile",
        "state": state,
        "nonce": nonce,
        "code_challenge": base64.urlsafe_b64encode(digest).rstrip(b"=").decode(),
        "code_challenge_method": "S256",
    }
    return f"{settings.keycloak_issuer}/protocol/openid-connect/auth?{urlencode(query)}"


def fetch_login(settings: Settings, code: str, nonce: str, verifier: str) -> Login:
    body = _post(
        settings,
        "token",
        grant_type="authorization_code",
        code=code,
        redirect_uri=settings.keycloak_redirect_uri,
        code_verifier=verifier,
    )
    try:
        tokens = json.loads(body)
        id_token, refresh_token = tokens["id_token"], tokens["refresh_token"]
    except (ValueError, KeyError, TypeError) as exc:
        raise KeycloakUnavailable("Keycloak trả dữ liệu sai mẫu") from exc
    return Login(read_id_token(settings, id_token, nonce), refresh_token)


def end_session(settings: Settings, refresh_token: str) -> None:
    """Huỷ phiên ở Keycloak, để lần sau phải đăng nhập lại."""
    _post(settings, "logout", refresh_token=refresh_token)


def _post(settings: Settings, endpoint: str, **form: str) -> bytes:
    base = settings.keycloak_internal_url or settings.keycloak_issuer
    form |= {
        "client_id": settings.keycloak_client_id,
        "client_secret": settings.keycloak_client_secret.get_secret_value(),
    }
    request = Request(f"{base}/protocol/openid-connect/{endpoint}", data=urlencode(form).encode())
    try:
        with urlopen(request, timeout=10) as response:
            return response.read()
    except HTTPError as exc:
        if exc.code >= 500:
            raise KeycloakUnavailable(f"Keycloak trả HTTP {exc.code}") from exc
        # Mã lỗi như invalid_client hay invalid_grant, không chứa bí mật.
        try:
            error = json.load(exc).get("error")
        except ValueError, AttributeError:
            error = None
        raise LoginRejected(f"Keycloak trả HTTP {exc.code}: {error}") from exc
    except OSError as exc:
        raise KeycloakUnavailable(str(exc)) from exc


def read_id_token(settings: Settings, id_token: str, nonce: str) -> Profile:
    """Đọc và kiểm ID token.

    Không kiểm chữ ký vì token nhận thẳng từ Keycloak bằng client secret
    (OpenID Connect Core 3.1.3.7, mục 6). Ngoài máy local thì địa chỉ Keycloak phải là HTTPS.
    Không dùng hàm này cho token do app hoặc trình duyệt gửi lên.
    """
    try:
        payload = id_token.split(".")[1]
        claims = json.loads(base64.urlsafe_b64decode(payload + "=" * (-len(payload) % 4)))
        valid = (
            claims["iss"] == settings.keycloak_issuer
            and claims["aud"] == settings.keycloak_client_id
            and claims["exp"] > time.time()
            and claims["nonce"] == nonce
        )
        if not valid:
            raise LoginRejected("ID token không hợp lệ")
        return Profile(
            subject=claims["sub"],
            email=claims["email"],
            fullname=claims.get("name") or claims["email"],
            avatar_url=claims.get("picture"),
        )
    except (ValueError, KeyError, IndexError, TypeError) as exc:
        raise LoginRejected("ID token sai mẫu") from exc
