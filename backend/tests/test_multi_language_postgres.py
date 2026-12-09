import asyncio

import pytest
from fastapi import HTTPException, Request
from sqlalchemy import text

from app.models.study_plan import StudyPlan
from app.models.user_language import UserLanguage
from app.routers.languages import delete_language
from app.services.user_language_service import add_language, switch_language
from tests import test_progress_rewards_postgres as postgres_helpers

postgres_sessions = postgres_helpers.postgres_sessions


async def test_delete_waits_for_switch_and_preserves_newly_active_plan(postgres_sessions):
    user, plan = await postgres_helpers.seed(postgres_sessions)
    async with postgres_sessions() as db:
        await add_language(db, user.id, "fr-FR")

    async with postgres_sessions() as writer, postgres_sessions() as deleter:
        # Keep a strong reference to the pre-switch membership in the deleter's identity map.
        cached = await deleter.get(UserLanguage, plan.user_language_id)
        assert not cached.is_active
        deleter_pid = await deleter.scalar(text("SELECT pg_backend_pid()"))
        writer_pid = await writer.scalar(text("SELECT pg_backend_pid()"))
        await writer.get(UserLanguage, cached.id, with_for_update=True)

        async def remove():
            with pytest.raises(HTTPException) as error:
                await delete_language.__wrapped__(
                    request=Request({"type": "http", "method": "DELETE", "headers": []}),
                    target_language=plan.target_language,
                    current_user=user,
                    db=deleter,
                )
            assert error.value.status_code == 400
            assert error.value.detail == "Cannot delete the active language"

        async with asyncio.timeout(10), asyncio.TaskGroup() as tasks:
            tasks.create_task(remove())
            while writer_pid not in await writer.scalar(
                text("SELECT pg_blocking_pids(:pid)"), {"pid": deleter_pid}
            ):
                await asyncio.sleep(0.01)
            await switch_language(writer, user.id, plan.target_language)

    async with postgres_sessions() as db:
        membership = await db.get(UserLanguage, plan.user_language_id)
        assert membership.is_active
        saved = await db.get(StudyPlan, plan.id)
        assert saved.is_active and saved.user_language_id == membership.id
