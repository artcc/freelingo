"""Record serving model on llm_usage rows.

Revision ID: 0069_llm_usage_model
Revises: 0068_llm_settings
"""

import sqlalchemy as sa

from alembic import op

revision = "0069_llm_usage_model"
down_revision = "0068_llm_settings"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.add_column("llm_usage", sa.Column("model", sa.String(200), nullable=True))


def downgrade() -> None:
    op.drop_column("llm_usage", "model")
