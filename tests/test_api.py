from fastapi.testclient import TestClient
from sqlalchemy import create_engine

from app.api import main

client = TestClient(main.app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_ready(db):
    assert client.get("/health/ready").status_code == 200


def test_not_ready_when_database_is_down(monkeypatch):
    monkeypatch.setattr(main, "engine", create_engine("postgresql+psycopg://x@127.0.0.1:1/x"))
    assert client.get("/health/ready").status_code == 503
