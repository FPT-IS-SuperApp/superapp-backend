import os

# Database riêng cho test, không đụng dữ liệu dev. Đặt trước khi import app.
TEST_DATABASE_URL = os.environ.get(
    "TEST_DATABASE_URL", "postgresql+psycopg://postgres:postgres@localhost:5433/superapp_test"
)
os.environ["DATABASE_URL"] = TEST_DATABASE_URL
# Giá trị giả, để test không dùng khoá thật trong .env.
os.environ["KEYCLOAK_ISSUER"] = "http://localhost:8080/realms/superapp"
os.environ["KEYCLOAK_INTERNAL_URL"] = ""
os.environ["KEYCLOAK_CLIENT_ID"] = "test-client"
os.environ["KEYCLOAK_CLIENT_SECRET"] = "test-secret"
os.environ["KEYCLOAK_REDIRECT_URI"] = "http://localhost:8000/auth/callback"

import pytest  # noqa: E402
from alembic import command  # noqa: E402
from alembic.config import Config  # noqa: E402
from sqlalchemy import create_engine, make_url, text  # noqa: E402


@pytest.fixture(scope="session")
def migrated_database():
    url = make_url(TEST_DATABASE_URL)
    assert url.database and url.database.endswith("_test"), "Test chỉ chạy trên database *_test"
    admin = create_engine(url.set(database="postgres"), isolation_level="AUTOCOMMIT")
    with admin.connect() as connection:
        connection.execute(text(f'DROP DATABASE IF EXISTS "{url.database}" WITH (FORCE)'))
        connection.execute(text(f'CREATE DATABASE "{url.database}"'))
    admin.dispose()
    command.upgrade(Config("alembic.ini"), "head")


@pytest.fixture
def db(migrated_database):
    from app.db import SessionLocal

    with SessionLocal.begin() as session:
        session.execute(text("TRUNCATE jobs, departments, users CASCADE"))
    return SessionLocal
