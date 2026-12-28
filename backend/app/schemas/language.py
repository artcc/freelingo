from pydantic import BaseModel

from app.schemas.auth import AvailableTargetLanguageCode


class LanguageAddRequest(BaseModel):
    target_language: AvailableTargetLanguageCode


class LanguageSwitchRequest(BaseModel):
    target_language: AvailableTargetLanguageCode


class LanguagePlanInfo(BaseModel):
    id: int
    cefr_level: str | None
    progress_day: int
    total_days: int
    completion_pct: float


class LanguageProgressInfo(BaseModel):
    total_xp: int
    current_streak: int
    lessons_completed: int


class UserLanguageOut(BaseModel):
    target_language: str
    is_active: bool
    plan: LanguagePlanInfo | None
    progress: LanguageProgressInfo | None


class UserLanguageListResponse(BaseModel):
    languages: list[UserLanguageOut]
    all_supported_languages: list[str]
