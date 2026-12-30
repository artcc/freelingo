"""Write a private, versioned ZIP without materializing whole collections in memory."""

import json
from collections.abc import Callable
from datetime import UTC, date, datetime
from zipfile import ZipFile

from sqlalchemy import Select, select
from sqlalchemy.ext.asyncio import AsyncSession
from starlette.concurrency import run_in_threadpool

from app.models.study_plan import StudyPlan
from app.models.user_language import UserLanguage


def owned_language_ids(user_id: int) -> Select:
    return select(UserLanguage.id).where(UserLanguage.user_id == user_id)


def owned_plan_ids(user_id: int) -> Select:
    return (
        select(StudyPlan.id)
        .join(UserLanguage, UserLanguage.id == StudyPlan.user_language_id)
        .where(
            StudyPlan.user_id == user_id,
            UserLanguage.user_id == user_id,
            StudyPlan.target_language == UserLanguage.target_language,
        )
    )


def fields(obj: object, *names: str) -> dict:
    return {name: getattr(obj, name) for name in names}


def _json_value(value: object) -> object:
    if isinstance(value, datetime):
        if value.tzinfo is None:
            value = value.replace(tzinfo=UTC)
        return value.astimezone(UTC).isoformat().replace("+00:00", "Z")
    if isinstance(value, date):
        return value.isoformat()
    raise TypeError("Unsupported export field")


def _encode(value: object) -> bytes:
    return json.dumps(value, default=_json_value, ensure_ascii=False, allow_nan=False).encode()


class ExportArchive:
    def __init__(
        self,
        zip_file: ZipFile,
        exported_at: datetime,
        disconnected: Callable[[], bool] | None = None,
    ):
        self.zip = zip_file
        self.exported_at = exported_at
        self.disconnected = disconnected
        self.root = exported_at.strftime("freelingo-export-%Y%m%dT%H%M%SZ")
        self.files: list[dict] = []
        self.warnings: list[str] = []

    def _record(self, path: str, description: str, count: int) -> None:
        self.files.append({"path": path, "description": description, "record_count": count})

    def single(self, path: str, description: str, value: dict | bytes) -> None:
        self.zip.writestr(
            f"{self.root}/{path}", value if isinstance(value, bytes) else _encode(value)
        )
        self._record(path, description, 1)

    def _check_connected(self) -> None:
        if self.disconnected and self.disconnected():
            raise ConnectionAbortedError

    async def collection(
        self,
        path: str,
        description: str,
        db: AsyncSession,
        stmt: Select,
        project: Callable | None = None,
    ) -> None:
        self._check_connected()
        result = await db.stream(stmt.execution_options(yield_per=64))
        count = 0
        try:
            with self.zip.open(f"{self.root}/{path}", "w", force_zip64=True) as output:
                output.write(b"[")

                def write_batch(rows, previous: int) -> None:
                    for index, row in enumerate(rows, start=previous):
                        if index:
                            output.write(b",\n")
                        output.write(_encode(project(*row) if project else dict(row._mapping)))

                async for batch in result.partitions(64):
                    self._check_connected()
                    await run_in_threadpool(write_batch, batch, count)
                    count += len(batch)
                output.write(b"]")
        finally:
            await result.close()
        self._record(path, description, count)

    def finish(self) -> None:
        manifest = {
            "schema_version": 1,
            "exported_at": self.exported_at,
            "files": self.files,
            "warnings": self.warnings,
        }
        self.zip.writestr(f"{self.root}/manifest.json", _encode(manifest))
