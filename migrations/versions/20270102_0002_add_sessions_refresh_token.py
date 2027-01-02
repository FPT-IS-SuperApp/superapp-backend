"""add sessions.refresh_token"""

import sqlalchemy as sa
from alembic import op

revision = "0003"
down_revision = "0002"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.add_column("sessions", sa.Column("refresh_token", sa.Text()))


def downgrade() -> None:
    op.drop_column("sessions", "refresh_token")
