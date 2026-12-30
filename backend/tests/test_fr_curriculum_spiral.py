"""French curriculum spiralling: tenses are interleaved, not blocked."""

from __future__ import annotations


def _slots(level="A2", weeks=12, days=4):
    from app.data.curriculum import distribute_units, get_curriculum_units

    return distribute_units(get_curriculum_units(level, "fr-FR"), weeks, days, target_language="fr-FR")


class TestFrenchSpiralDistribution:
    def test_week_one_mixes_units(self):
        slots = _slots()
        week1 = [s for s in slots if s["week"] == 1]
        unit_ids = {s["unit_id"] for s in week1}
        assert len(unit_ids) >= 2

    def test_imparfait_unit_appears_in_week_one(self):
        slots = _slots()
        week1_unit_ids = {s["unit_id"] for s in slots if s["week"] == 1}
        assert "a2-unit-2" in week1_unit_ids  # L'imparfait et les récits au passé

    def test_no_tense_blocked_for_weeks(self):
        # The imparfait unit must not be deferred until after a passé composé block.
        slots = _slots()
        first_imparfait_week = min(s["week"] for s in slots if s["unit_id"] == "a2-unit-2")
        assert first_imparfait_week == 1

    def test_all_units_represented_and_lessons_counted(self):
        slots = _slots()
        lesson_slots = [s for s in slots if s["unit_id"] != "completion-test"]
        assert len(lesson_slots) == 12 * 4 - 1
        assert slots[-1]["unit_id"] == "completion-test"
        units_seen = {s["unit_id"] for s in lesson_slots}
        assert len(units_seen) == 8

    def test_introductions_follow_curriculum_order(self):
        # A later unit may only appear after earlier units have appeared.
        slots = _slots()
        first_seen_order: list[str] = []
        for s in slots:
            if s["unit_id"] not in first_seen_order and s["unit_id"] != "completion-test":
                first_seen_order.append(s["unit_id"])
        assert first_seen_order == sorted(first_seen_order, key=lambda u: int(u.rsplit("-", 1)[1]))

    def test_futur_unit_reaches_plan_by_week_7(self):
        # Tense-biased window pulls the futur/conditionnel unit (A2 unit 6)
        # well before its sequential position (week 9).
        slots = _slots()
        first_futur_week = min(s["week"] for s in slots if s["unit_id"] == "a2-unit-6")
        assert first_futur_week <= 7

    def test_passe_simple_exposure_via_temps_narratifs(self):
        # Passé simple is recognition-only early: it enters via the
        # temps-narratifs topic in A2 narration and B1 plus-que-parfait units.
        from app.data.curriculum import get_curriculum_units

        a2u7 = next(u for u in get_curriculum_units("A2", "fr-FR") if u.id == "a2-unit-7")
        b1u3 = next(u for u in get_curriculum_units("B1", "fr-FR") if u.id == "b1-unit-3")
        assert "temps-narratifs" in a2u7.grammar_points
        assert "temps-narratifs" in b1u3.grammar_points

    def test_a2_plan_includes_advanced_tenses(self):
        # User decision (ADR 0001 follow-up): plus-que-parfait, conditionnel
        # passé, futur antérieur, subjonctif passé and passé simple
        # production (via temps-narratifs) are in the A2 plan, not deferred.
        from app.data.curriculum import get_curriculum_units

        a2 = {u.id: u for u in get_curriculum_units("A2", "fr-FR")}
        for slug in ("plus-que-parfait", "conditionnel-passe", "futur-anterieur"):
            assert slug in a2["a2-unit-6"].grammar_points
        assert "subjonctif-passe" in a2["a2-unit-7"].grammar_points
        assert "temps-narratifs" in a2["a2-unit-7"].grammar_points
        assert any("passé simple" in c for c in a2["a2-unit-7"].competency_checklist)

    def test_a1_spiral_includes_passe_compose_early(self):
        slots = _slots(level="A1", weeks=8, days=4)
        a1_w4 = [s for s in slots if s["unit_id"] == "a1-unit-4"]
        assert a1_w4 and "passe-compose-avoir" in a1_w4[0]["grammar_points"][:2] or any(
            "passe-compose-avoir" in s["grammar_points"] for s in a1_w4
        )
