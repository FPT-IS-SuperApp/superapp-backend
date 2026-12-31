from alembic import command
from alembic.config import Config
from sqlalchemy import select

from app.models import Job
from app.worker.handlers import HANDLERS
from app.worker.main import run_next_job


def add_job(db, type_: str) -> int:
    with db.begin() as session:
        job = Job(type=type_, payload={"n": 1})
        session.add(job)
        session.flush()
        return job.id


def get_job(db, job_id: int) -> Job:
    with db() as session:
        return session.get(Job, job_id)


def test_no_job(db):
    assert run_next_job() is False


def test_job_done(db, monkeypatch):
    seen = []
    monkeypatch.setitem(HANDLERS, "demo", lambda session, payload: seen.append(payload))
    job_id = add_job(db, "demo")

    assert run_next_job() is True
    assert seen == [{"n": 1}]
    assert get_job(db, job_id).status == "done"
    assert run_next_job() is False


def test_failed_job_discards_handler_changes(db, monkeypatch):
    def broken(session, payload):
        session.add(Job(type="leftover", payload={}))
        session.flush()
        raise ValueError("boom")

    monkeypatch.setitem(HANDLERS, "demo", broken)
    job_id = add_job(db, "demo")

    assert run_next_job() is True
    job = get_job(db, job_id)
    assert (job.status, job.error) == ("failed", "ValueError: boom")
    with db() as session:
        assert session.scalar(select(Job).where(Job.type == "leftover")) is None


def test_unknown_type_fails(db):
    job_id = add_job(db, "unknown")
    assert run_next_job() is True
    assert get_job(db, job_id).status == "failed"


def test_locked_job_is_skipped(db):
    job_id = add_job(db, "demo")
    with db.begin() as session:
        session.scalar(select(Job).where(Job.id == job_id).with_for_update())
        assert run_next_job() is False


def test_migrations_match_models(db):
    command.check(Config("alembic.ini"))
