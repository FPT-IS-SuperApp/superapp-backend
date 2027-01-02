from functools import lru_cache

from pydantic import SecretStr, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    database_url: str
    worker_poll_seconds: float = 2.0

    # Trống thì API vẫn chạy, chỉ đăng nhập trả 503.
    # issuer là địa chỉ trình duyệt mở. internal_url là địa chỉ API gọi Keycloak, trống thì
    # dùng issuer. Hai địa chỉ khác nhau khi API chạy trong Docker.
    keycloak_issuer: str = ""
    keycloak_internal_url: str = ""
    keycloak_client_id: str = "superapp-backend"
    keycloak_client_secret: SecretStr = SecretStr("")
    keycloak_redirect_uri: str = ""

    @field_validator("database_url")
    @classmethod
    def use_psycopg_driver(cls, url: str) -> str:
        # Railway cấp postgresql://, còn SQLAlchemy cần tên driver.
        for prefix in ("postgresql://", "postgres://"):
            if url.startswith(prefix):
                return "postgresql+psycopg://" + url.removeprefix(prefix)
        return url


@lru_cache
def get_settings() -> Settings:
    return Settings()
