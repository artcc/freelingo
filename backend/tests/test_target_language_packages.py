"""Shared contracts for target languages with seven guided units and a review per level."""

import json
import unicodedata
from collections import Counter
from dataclasses import dataclass
from importlib import import_module
from pathlib import Path
from typing import get_args

import pytest
from pydantic import ValidationError

from app.core.config import Settings
from app.data._types import LessonType, PartOfSpeech, Register, Skill
from app.data.assessment_bank import get_assessment_bank
from app.data.curriculum import CEFR_LEVELS, distribute_units, get_curriculum
from app.data.grammar import get_grammar_topics
from app.data.phrasebook import get_phrasebook_categories
from app.data.vocabulary import get_vocabulary_sets
from app.schemas.auth import SUPPORTED_TARGET_LANGUAGES, RegisterRequest
from app.services.language_helpers import (
    get_comprehension_length_guidance,
    get_iso639,
    get_language_flag,
    get_language_name,
    get_language_romanization,
    get_language_script,
    get_language_self_name,
    get_reading_length_unit,
    uses_word_spacing,
)
from app.services.prompts.common import get_language_prompt_overlay


@pytest.mark.parametrize("filename", [".env.dev", ".env.example"])
def test_documented_curriculum_languages_match_supported_codes(filename):
    lines = (Path(__file__).resolve().parents[2] / filename).read_text().splitlines()
    prefix = "# Supported curriculum languages: "
    [listing] = [line.removeprefix(prefix) for line in lines if line.startswith(prefix)]
    expected = sorted(SUPPORTED_TARGET_LANGUAGES)
    assert json.loads(f"[{listing.removesuffix('.')}]") == expected

    # Developers can enable a subset locally. The distributed example lists every language.
    if filename == ".env.example":
        [setting] = [line for line in lines if line.startswith("AVAILABLE_TARGET_LANGUAGES=")]
        assert json.loads(setting.partition("=")[2]) == expected
        assert Settings.model_fields["AVAILABLE_TARGET_LANGUAGES"].default == expected


@dataclass(frozen=True)
class LanguagePackage:
    code: str
    iso: str
    name: str
    self_name: str
    flag: str
    script: str
    invalid_codes: tuple[str, ...]
    overlay_markers: tuple[str, ...]
    lesson_title: str
    test_title: str
    first_objective_prefix: str


@pytest.fixture(
    params=[
        LanguagePackage(
            code="sk-SK",
            iso="sk",
            name="Slovak (Slovakia)",
            self_name="Slovenčina",
            flag="🇸🇰",
            script="latin",
            invalid_codes=("sk-CZ", "sl-SK"),
            overlay_markers=("standard Slovak from Slovakia", "ä, ô, ľ, ĺ, ŕ", "rhythmic law"),
            lesson_title="{title} – Lekcia {n}",
            test_title="Záverečný test úrovne {level}",
            first_objective_prefix="Zopakuj si ",
        ),
        LanguagePackage(
            code="sl-SI",
            iso="sl",
            name="Slovenian (Slovenia)",
            self_name="Slovenščina",
            flag="🇸🇮",
            script="latin",
            invalid_codes=("sl-SK", "sk-SI"),
            overlay_markers=("standard Slovenian from Slovenia", "č, š and ž", "dual"),
            lesson_title="{title} – Lekcija {n}",
            test_title="Zaključni preizkus za raven {level}",
            first_objective_prefix="Ponovi ",
        ),
        LanguagePackage(
            code="bg-BG",
            iso="bg",
            name="Bulgarian (Bulgaria)",
            self_name="Български",
            flag="🇧🇬",
            script="cyrillic",
            invalid_codes=("bg-RU", "ru-BG"),
            overlay_markers=(
                "standard Bulgarian from Bulgaria",
                "ъ, ь, й, щ, ю and я",
                "postposed",
            ),
            lesson_title="{title} – Урок {n}",
            test_title="Заключителен тест за ниво {level}",
            first_objective_prefix="Преговори ",
        ),
        LanguagePackage(
            code="et-EE",
            iso="et",
            name="Estonian (Estonia)",
            self_name="Eesti",
            flag="🇪🇪",
            script="latin",
            invalid_codes=("et-FI", "fi-EE"),
            overlay_markers=("standard Estonian from Estonia", "õ, ä, ö and ü", "quantity"),
            lesson_title="{title} – Tund {n}",
            test_title="Taseme {level} lõputest",
            first_objective_prefix="Korda ",
        ),
    ],
    ids=lambda language: language.code,
)
def language(request) -> LanguagePackage:
    return request.param


@pytest.mark.parametrize(
    ("loader", "module", "export"),
    [
        (get_curriculum, "curriculum", "CURRICULUM"),
        (get_grammar_topics, "grammar", "GRAMMAR_TOPICS"),
        (get_vocabulary_sets, "vocabulary", "VOCABULARY_SETS"),
        (get_phrasebook_categories, "phrasebook", "PHRASEBOOK_CATEGORIES"),
        (get_assessment_bank, "assessment_bank", "ASSESSMENT_BANK"),
    ],
)
def test_dispatch_resolves_authored_resources(language, loader, module, export):
    authored = getattr(import_module(f"app.data.{language.iso}.{module}"), export)
    assert loader(language.code) is authored
    assert loader(language.iso) is authored
    assert authored is not loader("en-GB")


def test_capabilities_and_prompt_alias(language):
    for code in (language.code, language.iso):
        assert get_iso639(code) == language.iso
        assert get_language_script(code) == language.script
        assert uses_word_spacing(code)
        assert get_language_romanization(code) == ""
        assert get_reading_length_unit(code) == "words"
        assert get_comprehension_length_guidance(code, 180) == "180 words"
        overlay = get_language_prompt_overlay(code)
        assert overlay == get_language_prompt_overlay(language.code)
        for marker in language.overlay_markers:
            assert marker in overlay


def test_account_code_and_display_metadata(language):
    assert get_language_name(language.code) == language.name
    assert get_language_self_name(language.code) == language.self_name
    assert get_language_flag(language.code) == language.flag
    payload = dict(
        username="learner",
        email="learner@example.com",
        password="Password123!",
        native_language="es",
    )
    assert (
        RegisterRequest(**payload, target_language=language.code).target_language == language.code
    )
    assert RegisterRequest(**payload).target_language == "en-GB"
    for invalid in (language.iso, language.code.lower(), *language.invalid_codes):
        with pytest.raises(ValidationError):
            RegisterRequest(**payload, target_language=invalid)
    for native_code in (language.iso, language.code):
        with pytest.raises(ValidationError, match="Unsupported language code"):
            RegisterRequest(**{**payload, "native_language": native_code})


@pytest.mark.parametrize("level", CEFR_LEVELS)
def test_guided_resources_and_review(language, level):
    curriculum = get_curriculum(language.code)
    assert list(curriculum) == CEFR_LEVELS
    units = curriculum[level]
    topics = {t.slug: t for t in get_grammar_topics(language.code) if t.level == level}
    vocabulary = {s.id: s for s in get_vocabulary_sets(language.code) if s.level == level}
    assert len(units) == 8
    assert "review" in units[-1].lesson_types
    taught = set()
    for index, unit in enumerate(units):
        assert unit.id == f"{level.lower()}-unit-{index + 1}"
        assert unit.level == level and unit.unit_number == index + 1
        assert unit.prerequisite_unit == (units[index - 1].id if index else None)
        assert unit.title and unit.default_weeks > 0 and len(unit.competency_checklist) >= 2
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
        assert topic.title and topic.summary and topic.explanation and topic.category
        assert all(m.wrong != m.correct and m.note for m in topic.common_mistakes)
    for category in get_phrasebook_categories(language.code):
        if category.level == level:
            assert category.situation and category.icon and category.phrases
            for phrase in category.phrases:
                assert phrase.unit_ref in by_id and phrase.register in get_args(Register)
                assert phrase.text and phrase.context
    questions = [q for q in get_assessment_bank(language.code) if q.difficulty == level]
    assert Counter(q.skill for q in questions) == {skill: 8 for skill in get_args(Skill)}
    for question in questions:
        if question.grammar_slug:
            assert question.grammar_slug in topics


@pytest.mark.parametrize(
    ("code", "sequences"),
    [
        (
            "sk-SK",
            [
                ("sk-alphabet-a1", "sk-sounds-a1", "sk-length-a1"),
                ("sk-gender-a1", "sk-nominative-a1", "sk-accusative-a1"),
                ("sk-pronouns-byt-a1", "sk-past-a2", "sk-conditional-b1"),
                ("sk-past-a2", "sk-aspect-a2", "sk-future-a2", "sk-narrative-aspect-b1"),
                ("sk-dative-a2", "sk-dative-pronouns-a2", "sk-clitic-clusters-b1"),
                ("sk-conditional-b1", "sk-polite-requests-b1", "sk-ak-keby-b1"),
                ("sk-clitic-position-b1", "sk-reflexive-clitics-b1", "sk-clitic-clusters-b1"),
                ("sk-motion-prefixes-b1", "sk-prefixed-aspect-b1", "sk-narrative-aspect-b1"),
                ("sk-relative-ktory-b1", "sk-relative-prepositions-b1"),
                ("sk-reported-speech-b1", "sk-indirect-questions-b1", "sk-reported-requests-b1"),
                ("sk-ak-keby-b1", "sk-past-counterfactual-b2", "sk-mixed-conditions-b2"),
                ("sk-passive-participle-b2", "sk-passive-agent-b2", "sk-agent-recovery-c2"),
                ("sk-modal-inference-b2", "sk-inference-c1", "sk-modal-scope-c1"),
                ("sk-narrative-perspective-c1", "sk-free-indirect-voice-c2"),
                ("sk-necessary-condition-c1", "sk-conditional-commitment-c2"),
            ],
        ),
        (
            "sl-SI",
            [
                ("sl-alphabet-a1", "sl-sounds-a1", "sl-pronouns-biti-a1"),
                ("sl-gender-a1", "sl-nominative-a1", "sl-accusative-a1"),
                ("sl-accusative-a1", "sl-genitive-a2", "sl-negative-genitive-a2"),
                ("sl-past-a2", "sl-irregular-past-a2", "sl-future-a2"),
                ("sl-reflexive-se-a2", "sl-reflexive-si-a2", "sl-reflexive-clitics-b1"),
                ("sl-aspect-a2", "sl-prefixed-aspect-b1", "sl-narrative-aspect-b1"),
                ("sl-dual-a1", "sl-dual-agreement-b1", "sl-dual-cases-b1", "sl-dual-address-c2"),
                ("sl-clitic-position-b1", "sl-clitic-clusters-b1"),
                ("sl-relative-ki-b1", "sl-relative-prepositions-b1"),
                ("sl-conditional-b1", "sl-past-counterfactual-b2", "sl-mixed-conditions-b2"),
                ("sl-passive-participle-b2", "sl-passive-agent-b2", "sl-participle-recasting-c2"),
                ("sl-modal-inference-b2", "sl-inference-c1", "sl-modal-scope-c1"),
                ("sl-narrative-perspective-c1", "sl-free-indirect-voice-c2"),
            ],
        ),
        (
            "bg-BG",
            [
                ("bg-alphabet-a1", "bg-sounds-a1", "bg-pronouns-sam-a1"),
                ("bg-gender-a1", "bg-plural-a1", "bg-count-form-a1"),
                ("bg-definite-article-a1", "bg-full-article-a2", "bg-short-article-a2"),
                ("bg-da-a1", "bg-modals-a1", "bg-negative-future-a2"),
                ("bg-aspect-a2", "bg-aorist-a2", "bg-imperfect-a2", "bg-narrative-aspect-b1"),
                ("bg-clitic-order-a2", "bg-clitic-clusters-b1", "bg-perfect-clitics-b1"),
                ("bg-perfect-b1", "bg-pluperfect-b1", "bg-past-counterfactual-b2"),
                ("bg-conditional-b1", "bg-mixed-conditions-b2", "bg-conditional-offer-c1"),
                ("bg-passive-participle-b2", "bg-passive-agent-b2", "bg-nominalisation-roles-c1"),
                ("bg-renarrative-b2", "bg-renarrative-sequence-c1", "bg-dubitative-c1"),
                ("bg-narrative-perspective-c1", "bg-free-indirect-voice-c2"),
                ("bg-dubitative-c1", "bg-reported-echo-c2"),
            ],
        ),
        (
            "et-EE",
            [
                ("et-alphabet-a1", "et-sounds-a1", "et-length-a1", "et-gradation-a2"),
                ("et-nominative-a1", "et-genitive-a1", "et-partitive-a1", "et-quantities-a1"),
                ("et-genitive-a1", "et-gradation-a2", "et-illative-a2", "et-allative-a2"),
                ("et-wishes-a1", "et-modals-a1", "et-da-infinitive-a2", "et-ma-infinitive-a2"),
                ("et-partitive-a1", "et-partial-object-a2", "et-total-object-a2"),
                ("et-negative-object-a2", "et-imperative-object-a2", "et-impersonal-object-b2"),
                ("et-past-a2", "et-negative-past-a2", "et-nud-participle-b1", "et-perfect-b1"),
                ("et-perfect-b1", "et-pluperfect-b1", "et-negative-pluperfect-b1"),
                ("et-essive-b1", "et-terminative-b1", "et-abessive-b1", "et-case-modifiers-b1"),
                ("et-conditional-b1", "et-past-counterfactual-b2", "et-mixed-conditions-b2"),
                ("et-impersonal-b2", "et-state-passive-b2", "et-impersonal-recasting-c2"),
                ("et-des-clause-b2", "et-des-agent-c2"),
                ("et-reported-speech-b1", "et-quotative-b2", "et-negative-quotative-b2"),
                ("et-quotative-b2", "et-quotative-past-c1", "et-impersonal-quotative-c1"),
                ("et-modal-inference-b2", "et-inference-c1", "et-modal-scope-c1"),
                ("et-emphatic-clitics-c1", "et-focus-liide-c2"),
                ("et-narrative-perspective-c1", "et-free-indirect-voice-c2"),
            ],
        ),
    ],
)
def test_prerequisites_precede_guided_use(code, sequences):
    order = [
        slug
        for units in get_curriculum(code).values()
        for unit in units[:-1]
        for slug in unit.grammar_points
    ]
    for sequence in sequences:
        positions = [order.index(slug) for slug in sequence]
        assert positions == sorted(positions), sequence


@pytest.mark.parametrize("level", CEFR_LEVELS)
def test_localized_schedule(language, level):
    units = get_curriculum(language.code)[level]
    slots = distribute_units(units, 8, 4, language.code)
    titles = {unit.id: unit.title for unit in units}
    numbers = Counter()
    for slot in slots[:-1]:
        unit_id = slot["unit_id"]
        numbers[unit_id] += 1
        assert slot["unit_title"] == titles[unit_id]
        assert slot["title"] == language.lesson_title.format(
            title=titles[unit_id], n=numbers[unit_id]
        )
    expected = language.test_title.format(level=level)
    assert slots[-1]["unit_title"] == slots[-1]["title"] == expected
    assert slots[-1]["objectives"][0].startswith(language.first_objective_prefix)


def test_entries_remain_distinct_across_levels(language):
    words = [entry for item in get_vocabulary_sets(language.code) for entry in item.words]
    assert len({entry.word.strip().casefold() for entry in words}) == len(words)
    for entry in words:
        assert entry.pos in get_args(PartOfSpeech)
        assert entry.example and entry.definition and entry.word
        assert unicodedata.is_normalized("NFC", entry.word)
    categories = get_phrasebook_categories(language.code)
    assert len({c.id for c in categories}) == len(categories)
    phrases = [phrase.text for c in categories for phrase in c.phrases]
    assert len(set(phrases)) == len(phrases)
    bank = get_assessment_bank(language.code)
    assert len({q.question for q in bank}) == len(bank) == 24 * len(CEFR_LEVELS)
