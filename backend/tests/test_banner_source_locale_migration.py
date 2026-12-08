"""Verify banner locale widening and lossless downgrade on opt-in PostgreSQL."""

import pytest
from alembic.migration import MigrationContext
from alembic.operations import Operations
from alembic.script import ScriptDirectory
from sqlalchemy import text
from sqlalchemy.exc import DBAPIError

from tests import test_progress_rewards_postgres as postgres_helpers
from tests.test_sentence_order_migration import config

postgres_sessions = postgres_helpers.postgres_sessions


async def test_banner_locale_migration_preserves_data_and_refuses_incompatible_downgrade(
    postgres_sessions, monkeypatch
):
    revision = ScriptDirectory.from_config(config()).get_revision("0064_banner_source_locale")
    assert revision.down_revision == "0063_weekly_voice_default"

    def exercise_revision(connection):
        monkeypatch.setattr(
            revision.module, "op", Operations(MigrationContext.configure(connection))
        )
        connection.execute(
            text(
                "CREATE TEMP TABLE dashboard_banners (source_locale VARCHAR(2), translations JSONB)"
            )
        )
        connection.execute(text("""INSERT INTO dashboard_banners VALUES ('en', '{"en": {}}')"""))

        def source_length():
            return connection.scalar(
                text(
                    "SELECT character_maximum_length FROM information_schema.columns "
                    "WHERE table_schema = pg_my_temp_schema()::regnamespace::text "
                    "AND table_name = 'dashboard_banners' AND column_name = 'source_locale'"
                )
            )

        revision.module.upgrade()
        assert source_length() == 10
        row = connection.execute(text("SELECT * FROM dashboard_banners")).one()
        assert (row.source_locale, row.translations) == ("en", {"en": {}})

        for update in (
            "UPDATE dashboard_banners SET source_locale = 'zh-Hans'",
            "UPDATE dashboard_banners SET source_locale = 'ja'",
            "UPDATE dashboard_banners SET source_locale = 'ko'",
            "UPDATE dashboard_banners SET source_locale = 'cs'",
            """UPDATE dashboard_banners SET translations = '{"en": {}, "zh-Hans": {}}'""",
            """UPDATE dashboard_banners SET translations = '{"en": {}, "zh-Hant": {}}'""",
            """UPDATE dashboard_banners SET translations = '{"en": {}, "ja": {}}'""",
            """UPDATE dashboard_banners SET translations = '{"en": {}, "ko": {}}'""",
            """UPDATE dashboard_banners SET translations = '{"en": {}, "cs": {}}'""",
        ):
            with pytest.raises(DBAPIError, match="legacy-compatible dashboard banner"):
                with connection.begin_nested():
                    connection.execute(text(update))
                    revision.module.downgrade()

        revision.module.downgrade()
        assert source_length() == 2
        row = connection.execute(text("SELECT * FROM dashboard_banners")).one()
        assert (row.source_locale, row.translations) == ("en", {"en": {}})

    async with postgres_sessions() as db, db.begin():
        connection = await db.connection()
        await connection.run_sync(exercise_revision)
