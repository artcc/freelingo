"""Allow script subtags in the dashboard banner source locale.

Revision ID: 0064_banner_source_locale
Revises: 0063_weekly_voice_default
"""

import sqlalchemy as sa

from alembic import op

revision = "0064_banner_source_locale"
down_revision = "0063_weekly_voice_default"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.alter_column(
        "dashboard_banners", "source_locale", existing_type=sa.String(2), type_=sa.String(10)
    )


def downgrade() -> None:
    # Pin this inventory to the reader before 0064; newer two-letter codes are incompatible too.
    op.execute("LOCK TABLE dashboard_banners IN ACCESS EXCLUSIVE MODE")
    op.execute("""
        DO $$
        DECLARE
            legacy_locales CONSTANT text[] := ARRAY[
                'en', 'es', 'fr', 'pt', 'de', 'it', 'ru', 'nl', 'pl', 'ro',
                'tr', 'sv', 'da', 'fi', 'hr'
            ];
        BEGIN
            IF EXISTS (
                SELECT 1 FROM dashboard_banners
                WHERE NOT (source_locale = ANY(legacy_locales))
                    OR (translations - legacy_locales) <> '{}'::jsonb
            ) THEN
                RAISE EXCEPTION 'Restore a legacy-compatible dashboard banner before downgrading';
            END IF;
        END;
        $$
        """)
    op.alter_column(
        "dashboard_banners", "source_locale", existing_type=sa.String(10), type_=sa.String(2)
    )
