"""Account data export. Only explicitly selected fields enter the archive."""

import base64
import json
from collections.abc import Awaitable, Callable
from datetime import datetime
from typing import BinaryIO
from zipfile import ZIP_DEFLATED, ZipFile

from sqlalchemy import case, or_, select, text
from sqlalchemy.ext.asyncio import AsyncSession
from starlette.concurrency import run_in_threadpool

from app.models.chat_history import ChatHistory
from app.models.conversation import Conversation
from app.models.feedback import FeedbackComment, FeedbackEntry, FeedbackReadState, FeedbackVote
from app.models.llm_usage import LLMUsage
from app.models.memory import Memory
from app.models.review import Review
from app.models.user import User
from app.services.data_export_archive import ExportArchive, fields, owned_plan_ids
from app.services.data_export_practice import write_practice
from app.services.data_export_study import write_study


async def start_snapshot(db: AsyncSession) -> None:
    # This must precede get_current_user's first SELECT on the shared session.
    if db.get_bind().dialect.name == "postgresql":
        await db.execute(text("SET TRANSACTION ISOLATION LEVEL REPEATABLE READ, READ ONLY"))


async def try_export_lock(db: AsyncSession, user_id: int) -> bool:
    if db.get_bind().dialect.name != "postgresql":
        return True  # SQLite test sessions do not support advisory locks.
    # The first key namespaces the lock. Ending the snapshot also releases it on worker failure.
    return bool(
        await db.scalar(text("SELECT pg_try_advisory_xact_lock(481, :uid)"), {"uid": user_id})
    )


def _write_account(archive: ExportArchive, user: User, avatar: tuple[str, bytes] | None) -> None:
    profile = fields(
        user,
        "id",
        "username",
        "email",
        "is_verified",
        "display_name",
        "role",
        "bio",
        "created_at",
        "last_login",
        "native_language",
        "ui_locale",
        "flashcard_back_content",
        "conversation_max_duration",
        "conversation_inactivity_timeout",
        "conversation_speech_pause",
        "conversation_weekly_sessions",
        "conversation_daily_minutes",
        "conversation_weekly_minutes",
        "monthly_tokens_limit",
        "marketing_email_opt_in",
        "marketing_email_enabled_at",
        "dismissed_dashboard_banner_revision",
        "subscription_status",
        "subscription_provider",
        "subscription_ends_at",
        "cancel_at_period_end",
        "trial_used",
        "assessment_voice_trial_used",
        "freemium_trial_ends_at",
        "freemium_trial_used",
    )
    profile["learning_goals"] = json.loads(user.learning_goals) if user.learning_goals else None
    profile["avatar"] = None
    if avatar:
        media_type, data = avatar
        path = "account/avatar.png" if media_type == "image/png" else "account/avatar.jpg"
        archive.single(path, "Profile image", data)
        profile["avatar"] = {
            "path": path,
            "media_type": media_type,
            "data_base64": base64.b64encode(data).decode("ascii"),
        }
    elif user.avatar:
        archive.warnings.append("avatar_unavailable")
    archive.single("account/account.json", "Profile, settings and subscription", profile)


async def _write_activity(db: AsyncSession, user_id: int, archive: ExportArchive) -> None:
    # Optional links are provenance only. Keep the record even when its plan has gone away.
    def plan_ref(model):
        column = model.study_plan_id
        return case((column.in_(owned_plan_ids(user_id)), column)).label("study_plan_id")

    await archive.collection(
        "account/usage.json",
        "Recorded tutor token usage",
        db,
        select(
            LLMUsage.id,
            plan_ref(LLMUsage),
            LLMUsage.source,
            LLMUsage.prompt_tokens,
            LLMUsage.completion_tokens,
            LLMUsage.total_tokens,
            LLMUsage.created_at,
        )
        .where(LLMUsage.user_id == user_id)
        .order_by(LLMUsage.created_at, LLMUsage.id),
    )
    await archive.collection(
        "lingu/memories.json",
        "Account-wide Lingu memories",
        db,
        select(Memory.id, plan_ref(Memory), Memory.content, Memory.source, Memory.created_at)
        .where(Memory.user_id == user_id)
        .order_by(Memory.created_at, Memory.id),
    )
    await archive.collection(
        "lingu/conversations.json",
        "Text and voice conversations",
        db,
        select(
            Conversation.id,
            plan_ref(Conversation),
            Conversation.target_language,
            Conversation.title,
            Conversation.source,
            Conversation.created_at,
            Conversation.updated_at,
        )
        .where(Conversation.user_id == user_id)
        .order_by(Conversation.created_at, Conversation.id),
    )
    conversations = select(Conversation.id).where(Conversation.user_id == user_id)
    own_messages = (
        ChatHistory.user_id == user_id,
        or_(ChatHistory.conversation_id.is_(None), ChatHistory.conversation_id.in_(conversations)),
    )
    reply = ChatHistory.reply_to_id
    await archive.collection(
        "lingu/messages.json",
        "Messages and voice transcripts",
        db,
        select(
            ChatHistory.id,
            ChatHistory.conversation_id,
            plan_ref(ChatHistory),
            ChatHistory.target_language,
            ChatHistory.role,
            ChatHistory.content,
            ChatHistory.modality,
            ChatHistory.created_at,
            case((reply.in_(select(ChatHistory.id).where(*own_messages)), reply)).label(
                "reply_to_id"
            ),
        )
        .where(*own_messages)
        .order_by(ChatHistory.created_at, ChatHistory.id),
    )


async def _write_community(db: AsyncSession, user_id: int, archive: ExportArchive) -> None:
    await archive.collection(
        "community/feedback_entries.json",
        "Submitted suggestions and bug reports",
        db,
        select(
            FeedbackEntry.id,
            FeedbackEntry.type,
            FeedbackEntry.title,
            FeedbackEntry.description,
            FeedbackEntry.status,
            FeedbackEntry.created_at,
        )
        .where(FeedbackEntry.author_id == user_id)
        .order_by(FeedbackEntry.created_at, FeedbackEntry.id),
    )
    await archive.collection(
        "community/feedback_comments.json",
        "Comments on feedback threads",
        db,
        select(
            FeedbackComment.id,
            FeedbackComment.entry_id,
            FeedbackComment.body,
            FeedbackComment.created_at,
        )
        .where(FeedbackComment.author_id == user_id)
        .order_by(FeedbackComment.created_at, FeedbackComment.id),
    )
    await archive.collection(
        "community/feedback_votes.json",
        "Votes on suggestions",
        db,
        select(FeedbackVote.entry_id, FeedbackVote.created_at)
        .where(FeedbackVote.user_id == user_id)
        .order_by(FeedbackVote.created_at, FeedbackVote.id),
    )
    await archive.collection(
        "community/feedback_read_states.json",
        "Last read time by feedback thread",
        db,
        select(FeedbackReadState.entry_id, FeedbackReadState.last_read_at)
        .where(FeedbackReadState.user_id == user_id)
        .order_by(FeedbackReadState.last_read_at, FeedbackReadState.id),
    )
    await archive.collection(
        "community/reviews.json",
        "Product review and publication status",
        db,
        select(
            Review.id,
            Review.user_display_name,
            Review.target_language,
            Review.rating,
            Review.comment,
            Review.is_approved,
            Review.created_at,
            Review.updated_at,
        ).where(Review.user_id == user_id),
    )


async def build_export(
    db: AsyncSession,
    user: User,
    avatar: tuple[str, bytes] | None,
    output: BinaryIO,
    exported_at: datetime,
    disconnected: Callable[[], Awaitable[bool]],
) -> str:
    with ZipFile(output, "w", compression=ZIP_DEFLATED, compresslevel=3) as zip_file:
        archive = ExportArchive(zip_file, exported_at, disconnected)
        await run_in_threadpool(_write_account, archive, user, avatar)
        await _write_activity(db, user.id, archive)
        await write_study(db, user.id, archive)
        await write_practice(db, user.id, archive)
        await _write_community(db, user.id, archive)
        archive.finish()
    return f"{archive.root}.zip"
