"""Export retained practice records without resuming sessions or updating activity."""

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import defer

from app.models.game import GameSession
from app.models.grammar_practice import GrammarPracticeSession, GrammarPracticeTopic
from app.models.listening import ListeningAttempt, ListeningExercise
from app.models.reading import ReadingAttempt, ReadingExercise
from app.models.study_plan import StudyPlan
from app.services.data_export_archive import (
    ExportArchive,
    fields,
    owned_language_ids,
    owned_plan_ids,
)
from app.services.games import game_output
from app.services.grammar_practice import session_output


def _attempt(
    attempt: ReadingAttempt | ListeningAttempt, exercise: ReadingExercise | ListeningExercise
) -> dict:
    questions = [
        {
            "index": q["index"],
            "question": q["question"],
            "options": {
                key: value for key, value in q["options"].items() if isinstance(value, str)
            },
            "correct": q["correct"],
        }
        for q in exercise.questions
    ]
    indices = {str(q["index"]) for q in questions}
    return {
        **fields(
            attempt, "id", "study_plan_id", "exercise_id", "completed_at", "score", "xp_earned"
        ),
        "answers": {key: value for key, value in attempt.answers.items() if key in indices},
        "exercise": {
            **fields(exercise, "target_language", "level", "exercise_type", "topic", "text"),
            "questions": questions,
        },
    }


def _topic(topic: GrammarPracticeTopic) -> dict:
    return fields(topic, "id", "user_language_id", "grammar_slug", "created_at")


def _session(session: GrammarPracticeSession | GameSession) -> dict:
    return fields(
        session,
        "id",
        "study_plan_id",
        "target_language",
        "native_language",
        "status",
        "created_at",
        "completed_at",
    )


def _grammar_session(session: GrammarPracticeSession) -> dict:
    public = session_output(session)
    for index, answer in enumerate(session.answers):
        public["challenges"][index]["answered_at"] = answer.get("answered_at")
    return {
        **_session(session),
        **fields(session, "topic_id", "title", "topic_level", "learner_level", "last_answered_at"),
        "answered_count": public["answered"],
        "correct_count": public["correct"],
        "challenges": public["challenges"],
    }


def _game_session(session: GameSession) -> dict:
    public = game_output(session)
    result = {
        **_session(session),
        **fields(session, "game_type", "mode", "level", "xp_earned"),
        "challenges": public["challenges"],
    }
    if session.game_type == "vocabulary-pairs":
        result["meanings"] = public["meanings"]
        # game_output preserves arbitrary fields in the stored attempt dictionaries.
        result["attempts"] = [
            {key: item[key] for key in ("attempt", "challenge", "choice", "correct")}
            for item in public["attempts"]
        ]
    return result


async def write_practice(db: AsyncSession, user_id: int, archive: ExportArchive) -> None:
    plans = owned_plan_ids(user_id)
    # Replays can use an earlier level, but must still match the plan's exact language.
    for name, attempt, exercise in (
        ("reading", ReadingAttempt, ReadingExercise),
        ("listening", ListeningAttempt, ListeningExercise),
    ):
        await archive.collection(
            f"practice/{name}_attempts.json",
            f"{name.title()} submissions and replays with the attempted exercises.",
            db,
            select(attempt, exercise)
            .join(exercise, attempt.exercise_id == exercise.id)
            .join(StudyPlan, attempt.study_plan_id == StudyPlan.id)
            .where(
                attempt.user_id == user_id,
                attempt.study_plan_id.in_(plans),
                exercise.target_language == StudyPlan.target_language,
            )
            .order_by(attempt.completed_at, attempt.id),
            _attempt,
        )

    await archive.collection(
        "practice/grammar_topics.json",
        "Saved grammar topics by study language.",
        db,
        select(GrammarPracticeTopic)
        .where(GrammarPracticeTopic.user_language_id.in_(owned_language_ids(user_id)))
        .order_by(GrammarPracticeTopic.created_at, GrammarPracticeTopic.id),
        _topic,
    )
    await archive.collection(
        "practice/grammar_sessions.json",
        "Grammar practice sessions, submitted answers and revealed feedback.",
        db,
        select(GrammarPracticeSession)
        .options(defer(GrammarPracticeSession.topic_snapshot))
        .join(StudyPlan, GrammarPracticeSession.study_plan_id == StudyPlan.id)
        .join(GrammarPracticeTopic, GrammarPracticeSession.topic_id == GrammarPracticeTopic.id)
        .where(
            GrammarPracticeSession.user_id == user_id,
            GrammarPracticeSession.study_plan_id.in_(plans),
            GrammarPracticeSession.target_language == StudyPlan.target_language,
            GrammarPracticeTopic.user_language_id == StudyPlan.user_language_id,
        )
        .order_by(GrammarPracticeSession.created_at, GrammarPracticeSession.id),
        _grammar_session,
    )
    await archive.collection(
        "practice/game_sessions.json",
        "Game sessions, visible challenges, submissions, results and XP.",
        db,
        select(GameSession)
        .options(defer(GameSession.context))
        .join(StudyPlan, GameSession.study_plan_id == StudyPlan.id)
        .where(
            GameSession.user_id == user_id,
            GameSession.study_plan_id.in_(plans),
            GameSession.target_language == StudyPlan.target_language,
        )
        .order_by(GameSession.created_at, GameSession.id),
        _game_session,
    )
