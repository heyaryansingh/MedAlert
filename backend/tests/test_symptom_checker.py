"""Tests for symptom checker red flag escalation."""

from utils.symptom_checker import SymptomChecker, UrgencyLevel, check_emergency


def test_urgent_red_flag_escalates():
    result = SymptomChecker().assess_symptoms(["shortness of breath"])
    assert result.urgency_level == UrgencyLevel.URGENT


def test_urgent_partial_match_escalates():
    result = SymptomChecker().assess_symptoms(["fainting spells"])
    assert result.urgency_level == UrgencyLevel.URGENT


def test_emergency_not_downgraded_by_urgent():
    is_emergency, _ = check_emergency(["chest pain", "fainting"])
    assert is_emergency
    is_emergency, _ = check_emergency(["fainting", "chest pain"])
    assert is_emergency


def test_red_flag_listed_once_and_infant_age_zero_adjusted():
    from utils.symptom_checker import Symptom
    r = SymptomChecker().assess([Symptom(name="Chest Pain", severity=5)])
    assert r.red_flags == ["Chest Pain"]
    base = SymptomChecker().assess_symptoms(["cough"], patient_age=30).urgency_score
    assert SymptomChecker().assess_symptoms(["cough"], patient_age=0).urgency_score > base
