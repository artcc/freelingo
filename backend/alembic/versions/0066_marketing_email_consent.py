"""Store the marketing email preference and when it was enabled.

Revision ID: 0066_marketing_email_consent
Revises: 0065_exercise_feedback_language
"""

import sqlalchemy as sa

from alembic import op

revision = "0066_marketing_email_consent"
down_revision = "0065_exercise_feedback_language"
branch_labels = None
depends_on = None


def upgrade() -> None:
    # These initial defaults apply to existing accounts; their timestamp records the migration.
    op.add_column(
        "users",
        sa.Column("marketing_email_opt_in", sa.Boolean(), nullable=False, server_default=sa.true()),
    )
    op.add_column(
        "users",
        sa.Column(
            "marketing_email_enabled_at",
            sa.DateTime(),
            nullable=True,
            server_default=sa.text("statement_timestamp() AT TIME ZONE 'UTC'"),
        ),
    )
    op.alter_column("users", "marketing_email_opt_in", server_default=sa.false())
    op.alter_column("users", "marketing_email_enabled_at", server_default=None)


def downgrade() -> None:
    op.drop_column("users", "marketing_email_opt_in")
    op.drop_column("users", "marketing_email_enabled_at")
