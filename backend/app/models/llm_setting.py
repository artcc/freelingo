from __future__ import annotations

from datetime import UTC, datetime

from sqlalchemy import DateTime, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class LLMSetting(Base):
    """Singleton row (id=1): admin-managed LLM provider/model/key.

    Overrides the environment configuration at startup and on save, so the
    model can be swapped (e.g. when provider pricing changes) without a
    rebuild or restart. The API key is stored server-side only and is never
    returned by the admin API (masked as set/last4).
    """

    __tablename__ = "llm_settings"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    # ollama (OpenAI-compatible) | openai | anthropic | deepseek
    provider: Mapped[str] = mapped_column(String(20), nullable=False, default="ollama")
    base_url: Mapped[str] = mapped_column(String(500), nullable=False, default="")
    model: Mapped[str] = mapped_column(String(200), nullable=False, default="")
    api_key: Mapped[str] = mapped_column(Text, nullable=False, default="")
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, default=lambda: datetime.now(UTC), onupdate=lambda: datetime.now(UTC)
    )
    updated_by: Mapped[int | None] = mapped_column(Integer, nullable=True)
