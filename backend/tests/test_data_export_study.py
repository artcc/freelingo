from datetime import date, datetime, timedelta
from types import SimpleNamespace

from app.models.competency import UserCompetency
from app.models.flashcard import Flashcard, FlashcardReviewReceipt
from app.models.lesson import Exercise, Lesson
from app.models.progress import Progress
from app.models.progress_reward import ProgressReward
from app.services.data_export_study import write_study
from tests.conftest import make_study_plan


async def _export(db_session, user_id):
    """Exercise the real selection and projection without ZIP encoding."""
    files = {}

    async def collection(path, description, db, stmt, project):
        assert path not in files
        assert description
        rows = await db.execute(stmt)
        files[path] = [project(*row) for row in rows]

    await db_session.flush()
    await write_study(db_session, user_id, SimpleNamespace(collection=collection))
    return files


async def test_study_export_includes_planless_language_and_all_empty_collections(
    db_session, test_user
):
    user, _ = test_user
    files = await _export(db_session, user.id)
    language = files.pop("study/languages.json")
    assert len(language) == 1
    assert language[0]["target_language"] == "en-US"
    assert language[0]["is_active"] is True
    assert set(language[0]) == {"id", "target_language", "is_active", "created_at"}
    assert files == {
        "study/study_plans.json": [],
        "study/lessons.json": [],
        "study/exercises.json": [],
        "study/progress.json": [],
        "study/competencies.json": [],
        "study/rewards.json": [],
        "flashcards/flashcards.json": [],
        "flashcards/flashcard_reviews.json": [],
    }


async def test_historical_plan_and_full_progress_preserve_scores_without_double_counting(
    db_session, test_user
):
    user, _ = test_user
    day = {
        "day": 1,
        "title": "At the café",
        "unit_id": "u1",
        "objectives": ["Order tea"],
        "grammar_points": ["countable"],
        "vocabulary_set_ids": ["drinks"],
    }
    plan = await make_study_plan(
        db_session,
        user_id=user.id,
        target_language="en-GB",
        cefr_level="A2",
        goals=["speaking", {"private": "hidden"}],
        is_active=False,
        progress_day=20,
        completion_test_taken=True,
        completion_test_score=0.8,
        completion_test_recommendation="advance",
        generated_plan={
            "prompt": "hidden",
            "weekly_plan": [
                {"week": 1, "private": "hidden", "days": [{**day, "correct": "hidden"}]}
            ],
        },
    )
    owner = {"user_id": user.id, "study_plan_id": plan.id}
    start = date(2025, 1, 1)
    dates = [start + timedelta(days=i) for i in range(100)]
    db_session.add_all(
        Progress(
            **owner,
            date=day_date,
            xp_earned=35,
            exercises_total=1,
            exercises_correct=1,
            skills={"grammar": 0.7, "private": 1.0},
            skill_updates={"grammar": [0.1, 1.0], "private": [0.5]} if day_date != start else None,
        )
        for day_date in reversed(dates)
    )
    db_session.add(ProgressReward(**owner, kind="unit", source_key="hidden", date=start, xp=30))
    db_session.add(
        UserCompetency(**owner, unit_id="u1", competency_text="Order tea", score=0.9, mastered=True)
    )

    files = await _export(db_session, user.id)
    assert "hidden" not in repr(files)
    languages = files["study/languages.json"]
    assert [item["target_language"] for item in languages] == ["en-US", "en-GB"]
    assert languages[1]["is_active"] is False
    (saved,) = files["study/study_plans.json"]
    assert saved["id"] == plan.id
    assert saved["user_language_id"] == languages[1]["id"]
    assert saved["target_language"] == "en-GB"
    assert saved["is_active"] is False
    assert saved["progress_day"] == 20
    assert saved["completion_test_score"] == 0.8
    assert saved["completion_test_recommendation"] == "advance"
    assert saved["generated_plan"] == {"weekly_plan": [{"week": 1, "days": [day]}]}
    progress = files["study/progress.json"]
    assert [item["date"] for item in progress] == dates
    assert all(item["study_plan_id"] == plan.id for item in progress)
    assert progress[0]["xp_earned"] == 35
    assert progress[0]["skill_updates"] is None
    assert progress[1]["skills"] == {"grammar": 0.7}
    assert progress[1]["skill_updates"] == {"grammar": [0.1, 1.0]}
    assert files["study/rewards.json"] == [
        {"study_plan_id": plan.id, "kind": "unit", "date": start, "xp": 30}
    ]
    (competency,) = files["study/competencies.json"]
    assert competency["mastered"] is True
    assert competency["competency_text"] == "Order tea"


async def test_lesson_material_and_answered_explanations_exclude_private_json(
    db_session, test_user
):
    user, _ = test_user
    plan = await make_study_plan(db_session, user_id=user.id, cefr_level="A1")
    lesson = Lesson(
        study_plan_id=plan.id,
        title="On the train",
        lesson_type="listening",
        cefr_level="A1",
        week_number=1,
        day_number=1,
        content={
            "prompt": "hidden",
            "explanation": {
                "text": "Travel",
                "examples": [{"sentence": "I'm here.", "prompt": "hidden"}],
            },
            "native_explanation": {"mini_glossary": [{"term": "Train", "meaning": "Tren"}]},
            "vocabulary": [{"word": "train", "note": {"answer": "hidden"}}],
            "exercises": [
                {"native_explanation": "hidden", "correct": "hidden", "listening_text": "hidden"},
                {
                    "type": "listening",
                    "question": "When?",
                    "options": ["Now", "Later"],
                    "correct": "Now",
                    "listening_text": "It's time.",
                    "native_explanation": "Es la hora.",
                    "prompt": "hidden",
                },
                {"native_explanation": "Texto antiguo"},
            ],
        },
    )
    db_session.add(lesson)
    await db_session.flush()
    pending = Exercise(
        lesson_id=lesson.id,
        exercise_type="fill_blank",
        question="hidden legacy explanation",
        explanation="I ___ ready.",
        correct_answer="hidden",
        options=[{"correct": "hidden"}],
        feedback="hidden",
    )
    answered = Exercise(
        lesson_id=lesson.id,
        exercise_type="listening",
        question="When?",
        options=["Now", "Later"],
        correct_answer="Now",
        user_answer="Later",
        answered_at=datetime(2026, 2, 1),
        score=0.0,
        feedback="Inténtalo de nuevo.",
        feedback_language="es",
        explanation="The train is leaving.",
    )
    writing = Exercise(
        lesson_id=lesson.id,
        exercise_type="free_write",
        question="Describe your trip.",
        correct_answer="hidden model answer",
        user_answer="I goes.",
        answered_at=datetime(2026, 2, 2),
        score=0.5,
        corrections=[{"original": "goes", "corrected": "go", "private": "hidden"}],
    )
    pronunciation = Exercise(
        lesson_id=lesson.id,
        exercise_type="pronunciation",
        question="Listen and repeat:",
        correct_answer="Ready to go",
        score=0.8,
        explanation="Link the first two words.",
    )
    db_session.add_all([pending, answered, writing, pronunciation])
    files = await _export(db_session, user.id)
    assert "hidden" not in repr(files)
    (saved,) = files["study/lessons.json"]
    assert saved["study_plan_id"] == plan.id
    material = saved["content"]
    assert "exercises" not in material
    assert material["explanation"]["examples"] == [{"sentence": "I'm here."}]
    assert material["native_explanation"]["mini_glossary"][0]["meaning"] == "Tren"
    assert material["vocabulary"][0]["word"] == "train"
    audio, text, blank, spoken = files["study/exercises.json"]
    assert audio["lesson_id"] == saved["id"]
    assert "correct_answer" not in audio
    assert audio["options"] == ["Now", "Later"]
    assert audio["user_answer"] == "Later"
    assert audio["score"] == 0.0
    assert audio["feedback_language"] == "es"
    assert audio["native_explanation"] == "Es la hora."
    assert audio["listening_text"] == "It's time."
    assert text["corrections"] == [{"original": "goes", "corrected": "go"}]
    assert text["native_explanation"] == "Texto antiguo"
    assert spoken["target_phrase"] == "Ready to go"
    assert spoken["score"] == 0.8
    assert spoken["explanation"] == "Link the first two words."
    assert blank["question"] == "I ___ ready."
    assert blank["explanation"] is None
    assert blank["answered_at"] is None


async def test_skipped_listening_material_is_revealed_only_in_completed_lesson_review(
    db_session, test_user
):
    user, _ = test_user
    plan = await make_study_plan(db_session, user_id=user.id, cefr_level="A1")
    entry = {
        "type": "listening",
        "question": "When does the train leave?",
        "options": ["Now", "Later"],
        "correct": "Now",
        "listening_text": "The train is leaving now.",
        "native_explanation": "El tren sale ahora.",
    }
    lesson = Lesson(
        study_plan_id=plan.id,
        title="Travel",
        lesson_type="listening",
        cefr_level="A1",
        week_number=1,
        day_number=1,
        content={"exercises": [entry]},
    )
    db_session.add(lesson)
    await db_session.flush()
    exercise = Exercise(
        lesson_id=lesson.id,
        exercise_type=entry["type"],
        question=entry["question"],
        options=entry["options"],
        correct_answer=entry["correct"],
        explanation="Listen for the time.",
    )
    db_session.add(exercise)
    (pending,) = (await _export(db_session, user.id))["study/exercises.json"]
    assert (
        pending["explanation"] is pending["native_explanation"] is pending["listening_text"] is None
    )

    lesson.is_completed = True
    lesson.completed_at = datetime(2026, 1, 1)
    (review,) = (await _export(db_session, user.id))["study/exercises.json"]
    assert review["explanation"] == exercise.explanation
    assert review["native_explanation"] == entry["native_explanation"]
    assert review["listening_text"] == entry["listening_text"]
    assert review["score"] is review["user_answer"] is review["answered_at"] is None
    assert "correct_answer" not in review


async def test_export_checks_card_owner_plan_and_track_before_following_receipts(
    db_session, test_user, admin_user
):
    user, _ = test_user
    other, _ = admin_user
    plan = await make_study_plan(
        db_session, user_id=user.id, target_language="pt-PT", cefr_level="B1", is_active=False
    )
    foreign = await make_study_plan(db_session, user_id=other.id, cefr_level="A2")
    wrong_track = await make_study_plan(
        db_session, user_id=other.id, target_language="fr", cefr_level="A1"
    )
    wrong_track.user_id = user.id
    schedule = {
        "ease_factor": 2.3,
        "interval": 12,
        "repetitions": 4,
        "next_review": date(2099, 1, 1),
    }
    cards = [
        Flashcard(
            user_id=owner,
            study_plan_id=plan_id,
            word=word,
            definition="A morning meal",
            example_sentence="O pequeno-almoço está pronto.",
            translation="Desayuno",
            source="manual",
            is_suspended=True,
            **schedule,
        )
        for owner, plan_id, word in [
            (user.id, plan.id, "pequeno-almoço"),
            (other.id, plan.id, "hidden owner"),
            (user.id, foreign.id, "hidden plan"),
            (user.id, wrong_track.id, "hidden track"),
        ]
    ]
    db_session.add_all(cards)
    await db_session.flush()
    previous = {
        "ease_factor": 2.5,
        "interval": 6,
        "repetitions": 2,
        "next_review": "2025-03-01",
        "xp_earned": 2,
    }
    for card in cards:
        db_session.add(
            FlashcardReviewReceipt(
                flashcard_id=card.id,
                review_id="hidden",
                quality=5,
                response={**previous, "word": "hidden previous content", "user_id": other.id},
            )
        )
    files = await _export(db_session, user.id)
    assert "hidden" not in repr(files)
    assert [item["id"] for item in files["study/study_plans.json"]] == [plan.id]
    (card,) = files["flashcards/flashcards.json"]
    assert card["id"] == cards[0].id
    assert card["word"] == "pequeno-almoço"
    assert card["study_plan_id"] == plan.id
    assert card["is_suspended"] is True
    assert {key: card[key] for key in schedule} == schedule
    assert files["flashcards/flashcard_reviews.json"] == [
        {"flashcard_id": card["id"], "quality": 5, **previous}
    ]
