from alembic import context

from app import models  # noqa: F401  (đăng ký các bảng vào Base.metadata)
from app.db import Base, engine

if context.is_offline_mode():
    raise SystemExit("Offline mode is not supported")

with engine.connect() as connection:
    context.configure(connection=connection, target_metadata=Base.metadata)
    with context.begin_transaction():
        context.run_migrations()
