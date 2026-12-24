"""Store the confirmed subscription provider for display.

Revision ID: 0067_subscription_provider
Revises: 0066_marketing_email_consent
"""

import sqlalchemy as sa

from alembic import op

revision = "0067_subscription_provider"
down_revision = "0066_marketing_email_consent"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.add_column("users", sa.Column("subscription_provider", sa.String(20), nullable=True))


def downgrade() -> None:
    op.drop_column("users", "subscription_provider")
