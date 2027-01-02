"""create departments, department_roles, add users.department_id"""

import sqlalchemy as sa
from alembic import op

revision = "0004"
down_revision = "0003"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "departments",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("name", sa.Text(), nullable=False, unique=True),
    )
    op.create_table(
        "department_roles",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("department_id", sa.Integer(), sa.ForeignKey("departments.id"), nullable=False),
        sa.Column("name", sa.Text(), nullable=False),
        sa.UniqueConstraint("department_id", "name"),
    )
    op.add_column("users", sa.Column("department_id", sa.Integer()))
    op.create_foreign_key(
        "users_department_id_fkey", "users", "departments", ["department_id"], ["id"]
    )


def downgrade() -> None:
    op.drop_column("users", "department_id")
    op.drop_table("department_roles")
    op.drop_table("departments")
