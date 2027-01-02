import hashlib
import logging
import secrets
from datetime import UTC, datetime, timedelta
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Request, Response
from fastapi.responses import RedirectResponse
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy import delete, func, select
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.orm import Session as DbSession

from app import keycloak
from app.api.schemas import Error, Session, User
from app.config import Settings, get_settings
from app.db import SessionLocal
from app.models import Role, UserRole, UserSession
from app.models import User as UserRow

logger = logging.getLogger(__name__)
router = APIRouter(tags=["auth"])

SESSION_LIFETIME = timedelta(hours=12)
LOGIN_COOKIE = "login"
LOGIN_COOKIE_PATH = "/auth"
LOGIN_COOKIE_SECONDS = 600

bearer = HTTPBearer(auto_error=False)


def keycloak_settings() -> Settings:
    settings = get_settings()
    if not (
        settings.keycloak_issuer
        and settings.keycloak_client_secret.get_secret_value()
        and settings.keycloak_redirect_uri
    ):
        raise HTTPException(503, "Chưa cấu hình đăng nhập")
    return settings


def hash_token(token: str) -> str:
    return hashlib.sha256(token.encode()).hexdigest()


def to_user(db: DbSession, row: UserRow) -> User:
    roles = db.scalars(
        select(Role.name).join(UserRole).where(UserRole.user_id == row.id).order_by(Role.id)
    )
    return User(
        id=row.id,
        email=row.email,
        displayName=row.fullname,
        avatarUrl=row.avatar_url,
        roles=list(roles),
    )


def require_token(
    credentials: Annotated[HTTPAuthorizationCredentials | None, Depends(bearer)],
) -> str:
    if credentials is None:
        raise HTTPException(401, "Chưa đăng nhập", {"WWW-Authenticate": "Bearer"})
    return credentials.credentials


def current_user(token: Annotated[str, Depends(require_token)]) -> User:
    """Nơi duy nhất kiểm phiên. Vai trò đọc từ database nên đổi vai trò có tác dụng ngay."""
    with SessionLocal() as db:
        row = db.scalar(
            select(UserRow)
            .join(UserSession)
            .where(
                UserSession.token_hash == hash_token(token),
                UserSession.expires_at > func.now(),
                UserRow.is_active,
            )
        )
        if row is None:
            raise HTTPException(
                401, "Phiên không hợp lệ hoặc đã hết hạn", {"WWW-Authenticate": "Bearer"}
            )
        return to_user(db, row)


@router.get(
    "/auth/login",
    operation_id="startLogin",
    status_code=302,
    response_class=RedirectResponse,
    responses={503: {"model": Error}},
)
def start_login(settings: Annotated[Settings, Depends(keycloak_settings)]) -> RedirectResponse:
    state, nonce, verifier = (secrets.token_urlsafe(32) for _ in range(3))
    response = RedirectResponse(
        keycloak.authorization_url(settings, state, nonce, verifier), status_code=302
    )
    response.set_cookie(
        LOGIN_COOKIE,
        f"{state}.{nonce}.{verifier}",
        max_age=LOGIN_COOKIE_SECONDS,
        path=LOGIN_COOKIE_PATH,
        secure=settings.keycloak_redirect_uri.startswith("https://"),
        httponly=True,
        samesite="lax",
    )
    return response


@router.get(
    "/auth/callback",
    operation_id="finishLogin",
    responses={code: {"model": Error} for code in (400, 403, 502, 503)},
)
def finish_login(
    request: Request,
    response: Response,
    settings: Annotated[Settings, Depends(keycloak_settings)],
) -> Session:
    # Đọc query trực tiếp vì thiếu tham số là lỗi đăng nhập (400), không phải lỗi 422.
    query = request.query_params
    parts = request.cookies.get(LOGIN_COOKIE, "").split(".")
    if len(parts) != 3 or not secrets.compare_digest(
        parts[0].encode(), query.get("state", "").encode()
    ):
        raise HTTPException(400, "Lượt đăng nhập không hợp lệ hoặc đã hết hạn, hãy đăng nhập lại")
    if "code" not in query:
        raise HTTPException(400, "Đăng nhập bị huỷ")

    _, nonce, verifier = parts
    try:
        login = keycloak.fetch_login(settings, query["code"], nonce, verifier)
    except keycloak.LoginRejected as exc:
        logger.warning("Login rejected: %s", exc)
        raise HTTPException(400, "Hệ thống đăng nhập không xác nhận lượt này") from exc
    except keycloak.KeycloakUnavailable as exc:
        logger.warning("Keycloak is unavailable: %s", exc)
        raise HTTPException(502, "Không kết nối được hệ thống đăng nhập, hãy thử lại") from exc

    session = create_session(login)
    response.delete_cookie(LOGIN_COOKIE, path=LOGIN_COOKIE_PATH)
    response.headers["Cache-Control"] = "no-store"
    return session


def create_session(login: keycloak.Login) -> Session:
    """Tạo hoặc cập nhật hồ sơ theo subject, rồi mở phiên mới."""
    profile = login.profile
    now = datetime.now(UTC)
    details = {
        "email": profile.email,
        "fullname": profile.fullname,
        "avatar_url": profile.avatar_url,
        "last_login_at": now,
        "updated_at": now,
    }
    token = secrets.token_urlsafe(32)
    expires_at = now + SESSION_LIFETIME
    with SessionLocal.begin() as db:
        row = db.scalars(
            insert(UserRow)
            .values(subject=profile.subject, **details)
            .on_conflict_do_update(index_elements=[UserRow.subject], set_=details)
            .returning(UserRow)
        ).one()
        if not row.is_active:
            raise HTTPException(403, "Tài khoản đã bị khoá")
        # Mọi tài khoản đều có vai trò user (specs/actors-and-permissions.md).
        db.execute(
            insert(UserRole)
            .values(
                user_id=row.id,
                role_id=select(Role.id).where(Role.name == "user").scalar_subquery(),
            )
            .on_conflict_do_nothing()
        )
        db.add(
            UserSession(
                user_id=row.id,
                token_hash=hash_token(token),
                refresh_token=login.refresh_token,
                expires_at=expires_at,
            )
        )
        user = to_user(db, row)
    logger.info("User %s logged in", user.id)
    return Session(accessToken=token, expiresAt=expires_at, user=user)


@router.post(
    "/auth/logout",
    operation_id="logout",
    status_code=204,
    responses={401: {"model": Error}},
)
def logout(token: Annotated[str, Depends(require_token)]) -> None:
    with SessionLocal.begin() as db:
        refresh_token = db.scalar(
            delete(UserSession)
            .where(UserSession.token_hash == hash_token(token))
            .returning(UserSession.refresh_token)
        )
    if refresh_token is None:
        return
    # Phiên ở API đã huỷ xong. Keycloak lỗi thì chỉ ghi log, không chặn đăng xuất.
    try:
        keycloak.end_session(get_settings(), refresh_token)
    except (keycloak.LoginRejected, keycloak.KeycloakUnavailable) as exc:
        logger.warning("Could not end Keycloak session: %s", exc)


@router.get("/me", operation_id="getMe", responses={401: {"model": Error}})
def get_me(user: Annotated[User, Depends(current_user)]) -> User:
    return user
