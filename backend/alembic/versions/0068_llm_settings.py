"""Admin-managed LLM settings (singleton row).

Revision ID: 0068_llm_settings
Revises: 0067_subscription_provider
"""

import sqlalchemy as sa

from alembic import op

revision = "0068_llm_settings"
down_revision = "0067_subscription_provider"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "llm_settings",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("provider", sa.String(20), nullable=False, server_default="ollama"),
        sa.Column("base_url", sa.String(500), nullable=False, server_default=""),
        sa.Column("model", sa.String(200), nullable=False, server_default=""),
        sa.Column("api_key", sa.Text, nullable=False, server_default=""),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("updated_by", sa.Integer, nullable=True),
    )


def downgrade() -> None:
    op.drop_table("llm_settings")
