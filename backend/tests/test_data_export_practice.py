import json
from datetime import datetime
from io import BytesIO
from zipfile import ZipFile

import pytest
from sqlalchemy import select

from app.models.game import GameSession
from app.models.grammar_practice import GrammarPracticeSession, GrammarPracticeTopic
from app.models.listening import ListeningAttempt, ListeningExercise
from app.models.reading import ReadingAttempt, ReadingExercise
from app.models.study_plan import StudyPlan
from app.models.user_language import UserLanguage
from app.services.data_export_archive import ExportArchive
from app.services.data_export_practice import write_practice
from tests.conftest import make_study_plan
from tests.test_games import ready_game
from tests.test_grammar_practice import content
from tests.test_sentence_order import ready_order_game
from tests.test_vocabulary_pairs import ready_pairs

NOW = datetime(2026, 1, 1)


async def _export(db, user_id):
    await db.commit()
    db.expunge_all()
    buffer = BytesIO()
    with ZipFile(buffer, "w") as output:
        archive = ExportArchive(output, NOW)
        await write_practice(db, user_id, archive)
    with ZipFile(buffer) as result:
        return {
            path.removeprefix(f"{archive.root}/"): json.loads(result.read(path))
            for path in result.namelist()
        }


async def test_empty_practice_collections_without_plan(db_session, test_user):
    assert await _export(db_session, test_user[0].id) == {
        "practice/reading_attempts.json": [],
        "practice/listening_attempts.json": [],
        "practice/grammar_topics.json": [],
        "practice/grammar_sessions.json": [],
        "practice/game_sessions.json": [],
    }


async def test_export_does_not_expire_pending_games(db_session, test_user_with_plan):
    user = test_user_with_plan[0]
    plan = await db_session.scalar(select(StudyPlan).where(StudyPlan.user_id == user.id))
    game = GameSession(
        id="pending",
        user_id=user.id,
        study_plan_id=plan.id,
        mode="review",
        target_language=plan.target_language,
        native_language=user.native_language,
        level=plan.cefr_level,
        status="generating",
        created_at=datetime(2025, 1, 1),
        deadline=datetime(2025, 1, 1, 0, 5),
    )
    db_session.add(game)
    files = await _export(db_session, user.id)
    (row,) = files["practice/game_sessions.json"]
    assert row["status"] == "generating" and row["challenges"] == []
    assert row["completed_at"] is None and "remaining_seconds" not in row
    assert (await db_session.get(GameSession, game.id)).status == "generating"


@pytest.mark.parametrize(
    ("name", "exercise_model", "attempt_model"),
    [
        ("reading", ReadingExercise, ReadingAttempt),
        ("listening", ListeningExercise, ListeningAttempt),
    ],
)
async def test_only_owned_attempts_reveal_exercise_content(
    db_session, test_user, admin_user, name, exercise_model, attempt_model
):
    user, other = test_user[0], admin_user[0]
    plan = await make_study_plan(
        db_session, user_id=user.id, target_language="en-GB", cefr_level="B1", is_active=False
    )
    foreign = await make_study_plan(
        db_session, user_id=other.id, target_language="en-GB", cefr_level="A1"
    )
    question = {
        "index": 0,
        "question": "Where?",
        "options": {"A": "Bath", "b": "York"},
        "correct": "b",
    }

    def exercise(language, text):
        return exercise_model(
            target_language=language,
            level="A1",
            exercise_type="story" if name == "listening" else "article",
            topic="Rail travel",
            text=text,
            questions=[{**question, "prompt": "private"}],
            **({"audio_path": "private.mp3"} if name == "listening" else {}),
        )

    shared = exercise("en-GB", "A café in York.")
    unseen = exercise("en-GB", "private")
    different_region = exercise("en-US", "private")
    db_session.add_all([shared, unseen, different_region])
    await db_session.flush()

    def attempt(owner, source_plan, source, xp=0):
        return attempt_model(
            user_id=owner.id,
            study_plan_id=source_plan.id,
            exercise_id=source.id,
            answers={"0": "b", "internal": "private"},
            score=1,
            xp_earned=xp,
            completed_at=NOW,
        )

    first = attempt(user, plan, shared, 5)
    replay = attempt(user, plan, shared)
    db_session.add_all(
        [
            first,
            replay,
            attempt(other, foreign, shared),
            attempt(other, foreign, unseen),
            attempt(other, plan, shared),
            attempt(user, foreign, shared),
            attempt(user, plan, different_region),
        ]
    )
    files = await _export(db_session, user.id)
    rows = files[f"practice/{name}_attempts.json"]
    assert [(row["id"], row["xp_earned"]) for row in rows] == [(first.id, 5), (replay.id, 0)]
    for row in rows:
        assert row["study_plan_id"] == plan.id
        assert row["exercise_id"] == shared.id
        assert row["completed_at"] == "2026-01-01T00:00:00Z"
        assert row["answers"] == {"0": "b"}
        assert row["exercise"] == {
            "target_language": "en-GB",
            "exercise_type": shared.exercise_type,
            "level": "A1",
            "topic": "Rail travel",
            "text": "A café in York.",
            "questions": [question],
        }


async def test_grammar_links_topics_to_exact_track_and_only_reveals_answered_items(
    db_session, test_user, admin_user
):
    user, other = test_user[0], admin_user[0]
    plan = await make_study_plan(
        db_session, user_id=user.id, target_language="en-GB", cefr_level="B1", is_active=False
    )
    no_plan = await db_session.scalar(
        select(UserLanguage.id).where(
            UserLanguage.user_id == user.id, UserLanguage.target_language == "en-US"
        )
    )
    foreign = await db_session.scalar(
        select(UserLanguage.id).where(UserLanguage.user_id == other.id)
    )
    topics = [
        GrammarPracticeTopic(user_language_id=language, grammar_slug="present", created_at=NOW)
        for language in (plan.user_language_id, no_plan, foreign)
    ]
    db_session.add_all(topics)
    await db_session.flush()
    for index, topic in enumerate(topics):
        db_session.add(
            GrammarPracticeSession(
                id=f"practice-{index}",
                topic_id=topic.id,
                user_id=user.id,
                study_plan_id=plan.id,
                target_language=plan.target_language,
                native_language="es",
                topic_level="A1",
                learner_level=plan.cefr_level,
                title="Present simple",
                topic_snapshot={"prompt": "private"},
                status="abandoned",
                challenges=content().model_dump()["challenges"],
                answers=[
                    {
                        "index": 0,
                        "value": 1,
                        "correct": False,
                        "answered_at": "2026-01-01T00:00:00Z",
                    }
                ],
                answered_count=1,
                last_answered_at=NOW,
                created_at=NOW,
                deadline=NOW,
            )
        )

    files = await _export(db_session, user.id)
    assert [topic["id"] for topic in files["practice/grammar_topics.json"]] == [
        topics[0].id,
        topics[1].id,
    ]
    (session,) = files["practice/grammar_sessions.json"]
    assert session["topic_id"] == topics[0].id
    assert session["status"] == "abandoned"
    assert (session["topic_level"], session["learner_level"]) == ("A1", "B1")
    assert "topic_snapshot" not in session
    answered, *pending = session["challenges"]
    assert answered["answer"] == 1 and answered["correct"] is False
    assert answered["correct_answer"] == "goes" and answered["explanation"]
    assert answered["answered_at"] == session["last_answered_at"] == "2026-01-01T00:00:00Z"
    for item in pending:
        assert set(item) <= {"index", "type", "question", "options"}


async def test_games_preserve_public_steps_and_hide_unmatched_pairs(
    db_session, test_user_with_plan, admin_user
):
    user = test_user_with_plan[0]
    plan = await db_session.scalar(select(StudyPlan).where(StudyPlan.user_id == user.id))
    detective = await ready_game(db_session, user, plan)
    detective.answers = [{"detection": 1, "correction": 0}, {"detection": 0}, {}, {}, {}]
    ordering = await ready_order_game(db_session, user, plan)
    ordering.answers = [{"order": [0, 1, 2, 3], "correct": False}, {}, {}, {}, {}]
    pairs = await ready_pairs(db_session, user, plan)
    pairs.status = "abandoned"
    pairs.answers = [
        {"matched": True, "attempts": [{"attempt": 1, "choice": 2, "correct": True}]},
        {
            "assisted": True,
            "attempts": [{"attempt": 0, "choice": 1, "correct": False, "private": 1}],
        },
        {"assisted": True},
        {},
        {},
    ]
    foreign_plan = await make_study_plan(db_session, user_id=admin_user[0].id, cefr_level="A1")
    await ready_game(db_session, user, foreign_plan)

    files = await _export(db_session, user.id)
    games = {row["id"]: row for row in files["practice/game_sessions.json"]}
    assert set(games) == {detective.id, ordering.id, pairs.id}
    for game in games.values():
        assert "context" not in game and "source_id" not in json.dumps(game)
        assert "remaining_seconds" not in game and "deadline" not in game

    solved, detected, future, *_ = games[detective.id]["challenges"]
    assert solved["correct_index"] == 0 and solved["corrected_sentence"]
    assert detected["error_index"] == 1 and detected["options"]
    assert "correct_index" not in detected and "explanation" not in detected
    assert "options" not in future and "error_index" not in future

    submitted, future, *_ = games[ordering.id]["challenges"]
    assert submitted["order"] == [0, 1, 2, 3] and submitted["correct"] is False
    assert submitted["corrected_sentence"] == ordering.challenges[0]["sentence"]
    assert "accepted_orders" not in submitted
    assert set(future) == {"index", "clue", "fragments", "separator", "order"}

    game = games[pairs.id]
    assert game["attempts"] == [
        {"attempt": 0, "challenge": 1, "choice": 1, "correct": False},
        {"attempt": 1, "challenge": 0, "choice": 2, "correct": True},
    ]
    assert game["meanings"][2] == {"index": 2, "text": "gato"}
    matched, *pending = game["challenges"]
    assert matched["choice"] == 2 and "sentence" not in matched
    for pair in pending:
        assert set(pair) == {"index", "term", "matched"}
