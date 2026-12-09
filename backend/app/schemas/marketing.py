from typing import Annotated

from pydantic import AfterValidator, BaseModel, ConfigDict, Field, field_validator

from app.schemas.auth import SUPPORTED_LANGUAGES


def _validate_locale(value: str) -> str:
    if value not in SUPPORTED_LANGUAGES:
        raise ValueError("Unsupported account language")
    return value


MarketingLocale = Annotated[str, AfterValidator(_validate_locale)]


class MarketingContent(BaseModel):
    model_config = ConfigDict(extra="forbid")

    subject: str = Field(min_length=1, max_length=160)
    body: str = Field(min_length=1, max_length=5000)

    @field_validator("subject")
    @classmethod
    def single_line(cls, value: str) -> str:
        if "\r" in value or "\n" in value:
            raise ValueError("Subject must be a single line")
        return value

    @field_validator("subject", "body")
    @classmethod
    def nonblank(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("Content must not be blank")
        return value


class MarketingTranslateRequest(MarketingContent):
    source_locale: MarketingLocale


class MarketingPreviewRequest(MarketingContent):
    locale: MarketingLocale


class MarketingPreviewResponse(BaseModel):
    subject: str
    html: str


class MarketingTranslationBatch(BaseModel):
    model_config = ConfigDict(extra="forbid")

    translations: dict[str, MarketingContent]


class MarketingTranslationResponse(MarketingTranslationBatch):
    @field_validator("translations")
    @classmethod
    def complete(cls, value: dict[str, MarketingContent]) -> dict[str, MarketingContent]:
        if value.keys() != SUPPORTED_LANGUAGES:
            raise ValueError("Translations must cover exactly the supported account languages")
        return value


class MarketingCampaignCreate(MarketingTranslationResponse):
    source_locale: MarketingLocale
