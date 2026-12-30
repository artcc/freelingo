"""Modern Greek resource, progression and metadata contracts."""

import unicodedata
from collections import Counter
from typing import get_args

import pytest
from pydantic import ValidationError

from app.data._types import LessonType, PartOfSpeech, Register, Skill
from app.data.assessment_bank import get_assessment_bank
from app.data.curriculum import CEFR_LEVELS, distribute_units, get_curriculum
from app.data.el.assessment_bank import ASSESSMENT_BANK
from app.data.el.curriculum import CURRICULUM
from app.data.el.grammar import GRAMMAR_TOPICS
from app.data.el.phrasebook import PHRASEBOOK_CATEGORIES
from app.data.el.vocabulary import VOCABULARY_SETS
from app.data.grammar import get_grammar_topics
from app.data.phrasebook import get_phrasebook_categories
from app.data.vocabulary import get_vocabulary_sets
from app.schemas.auth import RegisterRequest
from app.services.language_helpers import (
    get_comprehension_length_guidance,
    get_iso639,
    get_language_flag,
    get_language_name,
    get_language_romanization,
    get_language_script,
    get_language_self_name,
    uses_word_spacing,
)
from app.services.prompts.common import get_language_prompt_overlay


@pytest.mark.parametrize("code", ["el-GR", "el"])
def test_greek_dispatch_and_capabilities(code):
    assert get_curriculum(code) is CURRICULUM
    assert get_grammar_topics(code) is GRAMMAR_TOPICS
    assert get_vocabulary_sets(code) is VOCABULARY_SETS
    assert get_phrasebook_categories(code) is PHRASEBOOK_CATEGORIES
    assert get_assessment_bank(code) is ASSESSMENT_BANK
    assert get_iso639(code) == "el"
    assert get_language_script(code) == "greek"
    assert uses_word_spacing(code)
    assert not get_language_romanization(code)
    assert get_comprehension_length_guidance(code, 180) == "180 words"
    overlay = get_language_prompt_overlay(code)
    assert overlay == get_language_prompt_overlay("el-GR")
    assert "τόνος" in overlay and "διαλυτικά" in overlay and "final ς" in overlay


def test_greek_account_code_and_display_metadata():
    assert get_language_name("el-GR") == "Modern Greek (Greece)"
    assert get_language_self_name("el-GR") == "Ελληνικά"
    assert get_language_flag("el-GR") == "🇬🇷"
    payload = dict(
        username="ellearner", email="el@example.com", password="Password123!", native_language="es"
    )
    assert RegisterRequest(**payload, target_language="el-GR").target_language == "el-GR"
    assert RegisterRequest(**payload).target_language == "en-GB"
    for invalid in ("el", "el-gr", "el-CY", "gr-GR"):
        with pytest.raises(ValidationError):
            RegisterRequest(**payload, target_language=invalid)


@pytest.mark.parametrize("level", CEFR_LEVELS)
def test_greek_guided_resources_and_schedule(level):
    units = CURRICULUM[level]
    topics = {topic.slug: topic for topic in GRAMMAR_TOPICS if topic.level == level}
    vocabulary = {item.id: item for item in VOCABULARY_SETS if item.level == level}
    assert len(units) == 8
    taught = set()
    for index, unit in enumerate(units):
        assert unit.id == f"{level.lower()}-unit-{index + 1}"
        assert unit.level == level and unit.unit_number == index + 1
        assert unit.prerequisite_unit == (units[index - 1].id if index else None)
        assert unit.default_weeks > 0 and len(unit.competency_checklist) >= 2
        assert unit.lesson_types and set(unit.lesson_types) <= set(get_args(LessonType))
        assert unit.vocabulary_set_ids and set(unit.vocabulary_set_ids) <= vocabulary.keys()
        assert unit.grammar_points and set(unit.grammar_points) <= topics.keys()
        if unit is units[-1]:
            assert taught == topics.keys()
        taught.update(unit.grammar_points)

    by_id = {unit.id: unit for unit in units}
    for item in vocabulary.values():
        assert item.id in by_id[item.unit_ref].vocabulary_set_ids
    for topic in topics.values():
        assert topic.rules and len(topic.examples) >= 2
        assert topic.summary and topic.explanation and topic.category
        assert all(m.wrong != m.correct and m.note for m in topic.common_mistakes)
    for category in PHRASEBOOK_CATEGORIES:
        if category.level == level:
            assert category.situation and category.icon and category.phrases
            for phrase in category.phrases:
                assert phrase.unit_ref in by_id and phrase.register in get_args(Register)
                assert phrase.text and phrase.context
    questions = [q for q in ASSESSMENT_BANK if q.difficulty == level]
    assert Counter(q.skill for q in questions) == {skill: 8 for skill in get_args(Skill)}
    for question in questions:
        if question.grammar_slug:
            assert question.grammar_slug in topics
    slots = distribute_units(units, 8, 4, "el-GR")
    assert all(" – Μάθημα " in slot["title"] for slot in slots[:-1])
    assert slots[-1]["unit_title"] == slots[-1]["title"] == f"Τελικό τεστ επιπέδου {level}"
    assert slots[-1]["objectives"][0].startswith("Κάνε επανάληψη")


def test_greek_prerequisites_precede_guided_use():
    assert list(CURRICULUM) == CEFR_LEVELS
    order = [
        slug for units in CURRICULUM.values() for unit in units for slug in unit.grammar_points
    ]
    for foundation, dependent in [
        ("el-alphabet-a1", "el-stress-a1"),
        ("el-stress-a1", "el-pronouns-eimai-a1"),
        ("el-gender-articles-a1", "el-adjective-agreement-a1"),
        ("el-accusative-a1", "el-accusative-clitics-a2"),
        ("el-aorist-a2", "el-past-aspect-a2"),
        ("el-imperfect-a2", "el-past-aspect-a2"),
        ("el-na-aspect-a2", "el-future-a2"),
        ("el-present-perfect-b1", "el-pluperfect-b1"),
        ("el-passive-aorist-b1", "el-passive-agent-b2"),
        ("el-real-conditions-b1", "el-past-counterfactual-b2"),
        ("el-past-counterfactual-b2", "el-mixed-conditions-b2"),
        ("el-inferential-tha-b2", "el-modal-scope-c1"),
        ("el-narrative-perspective-c1", "el-free-indirect-voice-c2"),
        ("el-necessary-condition-c1", "el-conditional-commitment-c2"),
    ]:
        assert order.index(foundation) < order.index(dependent)


def test_greek_entries_remain_distinct_when_imported_into_one_deck():
    words = [entry for item in VOCABULARY_SETS for entry in item.words]
    assert len({entry.word.strip().casefold() for entry in words}) == len(words)
    for entry in words:
        assert entry.pos in get_args(PartOfSpeech)
        assert entry.example and entry.definition and entry.word
        assert unicodedata.is_normalized("NFC", entry.word)
    assert len({c.id for c in PHRASEBOOK_CATEGORIES}) == len(PHRASEBOOK_CATEGORIES)
    phrases = [phrase.text for c in PHRASEBOOK_CATEGORIES for phrase in c.phrases]
    assert len(set(phrases)) == len(phrases)
    assert len({q.question for q in ASSESSMENT_BANK}) == len(ASSESSMENT_BANK)
