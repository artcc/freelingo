"""Study history and flashcards for the account export."""

from typing import Any, get_args

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.data._types import LessonType
from app.models.competency import UserCompetency
from app.models.flashcard import Flashcard, FlashcardReviewReceipt
from app.models.lesson import Exercise, Lesson
from app.models.progress import Progress
from app.models.progress_reward import ProgressReward
from app.models.study_plan import StudyPlan
from app.models.user_language import UserLanguage
from app.services.data_export_archive import (
    ExportArchive,
    fields,
    owned_language_ids,
    owned_plan_ids,
)
from app.utils.lesson_exercises import exercise_listening_text, normalized_exercise_text

_DAY = {
    "day": int,
    "lesson_type": str,
    "title": str,
    "objectives": [str],
    "estimated_minutes": int,
    "unit_id": str,
    "grammar_points": [str],
    "vocabulary_set_ids": [str],
}
_CURRICULUM = {
    "title": str,
    "cefr_level": str,
    "duration_weeks": int,
    "days_per_week": int,
    "ends_with_test": bool,
    "weekly_plan": [{"week": int, "theme": str, "days": [_DAY]}],
}
_EXPLANATION = {
    "text": str,
    "key_points": [str],
    "examples": [{"sentence": str, "note": str}],
    "common_traps": [{"mistake": str, "fix": str}],
    "mini_glossary": [{"term": str, "meaning": str, "note": str}],
}
# The generated exercises contain answer keys. Export exercises from their own rows instead.
_MATERIAL = {
    "explanation": _EXPLANATION,
    "native_explanation": _EXPLANATION,
    "grammar_refs": [str],
    "vocabulary": [
        {
            "word": str,
            "definition": str,
            "example": str,
            "translation": str,
            "example_translation": str,
            "note": str,
            "reading": str,
        }
    ],
}
_CORRECTIONS = [{"original": str, "corrected": str, "explanation": str}]
_SKILLS = {skill: (int, float) for skill in get_args(LessonType)}
_SKILL_UPDATES = {skill: [(int, float)] for skill in get_args(LessonType)}
_REVIEW = {
    "ease_factor": (int, float),
    "interval": int,
    "repetitions": int,
    "next_review": str,
    "xp_earned": int,
}


def _project_json(value: Any, schema: Any) -> Any:
    """Keep only declared keys and leaf types, preserving nulls and list positions."""
    if isinstance(schema, dict):
        if not isinstance(value, dict):
            return None
        return {k: _project_json(value[k], v) for k, v in schema.items() if k in value}
    if isinstance(schema, list):
        if not isinstance(value, list):
            return None
        return [_project_json(item, schema[0]) for item in value]
    allowed = schema if isinstance(schema, tuple) else (schema,)
    return value if type(value) in allowed else None


def _plan(plan: StudyPlan) -> dict:
    return {
        **fields(
            plan,
            "id",
            "user_language_id",
            "target_language",
            "cefr_level",
            "duration_weeks",
            "days_per_week",
            "current_unit",
            "progress_day",
            "is_active",
            "created_at",
            "completion_test_taken",
            "completion_test_score",
            "completion_test_recommendation",
        ),
        "goals": _project_json(plan.goals, [str]),
        "generated_plan": _project_json(plan.generated_plan, _CURRICULUM),
    }


def _lesson(lesson: Lesson) -> dict:
    return {
        **fields(
            lesson,
            "id",
            "study_plan_id",
            "week_number",
            "day_number",
            "unit_id",
            "cefr_level",
            "title",
            "lesson_type",
            "is_completed",
            "completed_at",
        ),
        "content": _project_json(lesson.content, _MATERIAL),
    }


def _exercise(exercise: Exercise, lesson: Lesson, position: int) -> dict:
    question, explanation = normalized_exercise_text(exercise)
    evaluated = exercise.answered_at is not None or exercise.score is not None
    # Review reveals explanations and transcripts even for exercises the learner skipped.
    revealed = evaluated or lesson.is_completed
    result = {
        **fields(exercise, "id", "lesson_id", "exercise_type", "user_answer", "answered_at"),
        "question": question,
        "options": _project_json(exercise.options, [str]),
        "score": exercise.score,
        "feedback": exercise.feedback if evaluated else None,
        "feedback_language": exercise.feedback_language if evaluated else None,
        "corrections": _project_json(exercise.corrections, _CORRECTIONS) if evaluated else None,
        "explanation": explanation if revealed else None,
        "native_explanation": None,
        "listening_text": None,
    }
    if exercise.exercise_type == "pronunciation":
        result["target_phrase"] = exercise.correct_answer
    if not revealed or not isinstance(lesson.content, dict):
        return result

    entries = lesson.content.get("exercises")
    if not isinstance(entries, list) or position > len(entries):
        return result
    entry = entries[position - 1]
    if not isinstance(entry, dict):
        return result
    # Legacy on-demand explanations can have only the positional association.
    identity = {
        "type": exercise.exercise_type,
        "question": exercise.question,
        "correct": exercise.correct_answer,
        "options": exercise.options,
    }
    if all(key not in entry or entry[key] == expected for key, expected in identity.items()):
        result["native_explanation"] = _project_json(entry.get("native_explanation"), str)
    result["listening_text"] = exercise_listening_text(exercise, entry)
    return result


def _progress(progress: Progress) -> dict:
    return {
        **fields(
            progress,
            "study_plan_id",
            "date",
            "xp_earned",
            "streak_day",
            "lessons_completed",
            "exercises_correct",
            "exercises_total",
        ),
        "skills": _project_json(progress.skills, _SKILLS),
        "skill_updates": _project_json(progress.skill_updates, _SKILL_UPDATES),
    }


def _review(review: FlashcardReviewReceipt) -> dict:
    return {
        **fields(review, "flashcard_id", "quality"),
        **(_project_json(review.response, _REVIEW) or {}),
    }


async def write_study(db: AsyncSession, user_id: int, archive: ExportArchive) -> None:
    plan_ids = owned_plan_ids(user_id)
    await archive.collection(
        "study/languages.json",
        "All study languages, including languages without a plan.",
        db,
        select(UserLanguage)
        .where(UserLanguage.id.in_(owned_language_ids(user_id)))
        .order_by(UserLanguage.created_at, UserLanguage.id),
        lambda language: fields(language, "id", "target_language", "is_active", "created_at"),
    )
    await archive.collection(
        "study/study_plans.json",
        "Current and historical study plans, schedules and completion test results.",
        db,
        select(StudyPlan)
        .where(StudyPlan.id.in_(plan_ids))
        .order_by(StudyPlan.created_at, StudyPlan.id),
        _plan,
    )
    await archive.collection(
        "study/lessons.json",
        "Lesson material, schedule and completion status by study plan.",
        db,
        select(Lesson)
        .where(Lesson.study_plan_id.in_(plan_ids))
        .order_by(Lesson.completed_at.nulls_last(), Lesson.id),
        _lesson,
    )
    # Generated support follows exercise ID order within each lesson, not answer time.
    position = func.row_number().over(partition_by=Exercise.lesson_id, order_by=Exercise.id)
    await archive.collection(
        "study/exercises.json",
        "Lesson exercises, submitted answers, scores, feedback and revealed explanations.",
        db,
        select(Exercise, Lesson, position)
        .join(Lesson, Exercise.lesson_id == Lesson.id)
        .where(Lesson.study_plan_id.in_(plan_ids))
        .order_by(Exercise.answered_at.nulls_last(), Exercise.id),
        _exercise,
    )
    await archive.collection(
        "study/progress.json",
        "Daily XP, streaks, lesson and exercise counts, and skill scores by study plan.",
        db,
        select(Progress)
        .where(Progress.user_id == user_id, Progress.study_plan_id.in_(plan_ids))
        .order_by(Progress.date, Progress.id),
        _progress,
    )
    await archive.collection(
        "study/competencies.json",
        "Unit competency scores and mastery by study plan.",
        db,
        select(UserCompetency)
        .where(UserCompetency.user_id == user_id, UserCompetency.study_plan_id.in_(plan_ids))
        .order_by(UserCompetency.updated_at, UserCompetency.id),
        lambda competency: fields(
            competency,
            "study_plan_id",
            "unit_id",
            "competency_text",
            "score",
            "mastered",
            "updated_at",
        ),
    )
    await archive.collection(
        "study/rewards.json",
        "Additional XP awards already included in daily progress totals.",
        db,
        select(ProgressReward)
        .where(ProgressReward.user_id == user_id, ProgressReward.study_plan_id.in_(plan_ids))
        .order_by(ProgressReward.date, ProgressReward.id),
        lambda reward: fields(reward, "study_plan_id", "kind", "date", "xp"),
    )
    card_filter = (Flashcard.user_id == user_id, Flashcard.study_plan_id.in_(plan_ids))
    await archive.collection(
        "flashcards/flashcards.json",
        "Flashcards and SM-2 schedules, including suspended cards. Intervals are in days.",
        db,
        select(Flashcard).where(*card_filter).order_by(Flashcard.created_at, Flashcard.id),
        lambda card: fields(
            card,
            "id",
            "study_plan_id",
            "word",
            "definition",
            "example_sentence",
            "translation",
            "source",
            "is_suspended",
            "ease_factor",
            "interval",
            "repetitions",
            "next_review",
            "created_at",
        ),
    )
    await archive.collection(
        "flashcards/flashcard_reviews.json",
        "Retained review quality, resulting schedules and XP. Review times are unavailable.",
        db,
        select(FlashcardReviewReceipt)
        .join(Flashcard, FlashcardReviewReceipt.flashcard_id == Flashcard.id)
        .where(*card_filter)
        .order_by(FlashcardReviewReceipt.flashcard_id, FlashcardReviewReceipt.review_id),
        _review,
    )
