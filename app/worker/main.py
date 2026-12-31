import logging
import signal
import threading
from datetime import UTC, datetime

from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError

from app.config import get_settings
from app.db import SessionLocal
from app.models import Job
from app.worker.handlers import HANDLERS

logger = logging.getLogger(__name__)


def run_next_job() -> bool:
    """Xử lý một job đang chờ. Trả về False nếu không có job nào.

    Row lock được giữ đến lúc commit: nhiều worker không lấy trùng job, và nếu worker
    chết giữa chừng thì job tự quay lại trạng thái pending.
    """
    with SessionLocal.begin() as session:
        job = session.scalar(
            select(Job)
            .where(Job.status == "pending")
            .order_by(Job.id)
            .limit(1)
            .with_for_update(skip_locked=True)
        )
        if job is None:
            return False
        job_id = job.id
        try:
            # Savepoint: handler lỗi thì bỏ thay đổi của nó, vẫn ghi được trạng thái failed.
            with session.begin_nested():
                handler = HANDLERS.get(job.type)
                if handler is None:
                    raise LookupError(f"No handler for job type {job.type!r}")
                handler(session, job.payload)
        except Exception as exc:
            logger.exception("Job %s failed", job_id)
            job.status = "failed"
            job.error = f"{type(exc).__name__}: {exc}"
        else:
            job.status = "done"
        job.finished_at = datetime.now(UTC)
        return True


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    stop = threading.Event()
    for sig in (signal.SIGTERM, signal.SIGINT):
        signal.signal(sig, lambda *_: stop.set())

    poll_seconds = get_settings().worker_poll_seconds
    logger.info("Worker started")
    while not stop.is_set():
        try:
            found = run_next_job()
        except SQLAlchemyError:
            # Database tạm mất kết nối hoặc chưa migrate xong: thử lại.
            logger.exception("Database error, retrying")
            found = False
        if not found:
            stop.wait(poll_seconds)
    logger.info("Worker stopped")


if __name__ == "__main__":
    main()
