"""indexes and ON DELETE CASCADE for alerts.file_id

Revision ID: 8a1f4c7e2b3d
Revises: 0d6439d2e79f
Create Date: 2026-05-06 00:00:00.000000

"""
from typing import Sequence, Union

from alembic import op


revision: str = "8a1f4c7e2b3d"
down_revision: Union[str, Sequence[str], None] = "0d6439d2e79f"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


_ALERTS_FK_NAME = "alerts_file_id_fkey"


def upgrade() -> None:
    op.create_index("ix_files_created_at", "files", ["created_at"])
    op.create_index("ix_alerts_file_id", "alerts", ["file_id"])
    op.create_index("ix_alerts_created_at", "alerts", ["created_at"])

    op.drop_constraint(_ALERTS_FK_NAME, "alerts", type_="foreignkey")
    op.create_foreign_key(
        _ALERTS_FK_NAME,
        source_table="alerts",
        referent_table="files",
        local_cols=["file_id"],
        remote_cols=["id"],
        ondelete="CASCADE",
    )


def downgrade() -> None:
    op.drop_constraint(_ALERTS_FK_NAME, "alerts", type_="foreignkey")
    op.create_foreign_key(
        _ALERTS_FK_NAME,
        source_table="alerts",
        referent_table="files",
        local_cols=["file_id"],
        remote_cols=["id"],
    )

    op.drop_index("ix_alerts_created_at", table_name="alerts")
    op.drop_index("ix_alerts_file_id", table_name="alerts")
    op.drop_index("ix_files_created_at", table_name="files")
