"""Store the language used to evaluate a lesson exercise.

Revision ID: 0065_exercise_feedback_language
Revises: 0064_banner_source_locale
"""

import sqlalchemy as sa

from alembic import op

revision = "0065_exercise_feedback_language"
down_revision = "0064_banner_source_locale"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.add_column("exercises", sa.Column("feedback_language", sa.String(10), nullable=True))


def downgrade() -> None:
    op.drop_column("exercises", "feedback_language")
