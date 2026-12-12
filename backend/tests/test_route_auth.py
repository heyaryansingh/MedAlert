"""Route auth dependencies verify Bearer JWTs instead of returning a fixed ID."""

import asyncio
import os

import pytest
from fastapi import HTTPException

pytest.importorskip("motor")
pytest.importorskip("google.generativeai")
os.environ.setdefault("GEMINI_API_KEY", "test-key")  # chatbot_logic refuses to import without one

from backend.routes import doctor, patient  # noqa: E402
from backend.utils.auth_security import create_access_token  # noqa: E402

PATIENT = "650d7f3e7b1f8c9d0e1f2a99"


def _bearer(sub, role):
    return "Bearer " + create_access_token({"sub": sub, "role": role})


def test_patient_token_resolves_its_own_id():
    pid = asyncio.run(patient.get_current_patient_id(_bearer(PATIENT, "patient")))
    assert str(pid) == PATIENT


def test_patient_token_cannot_unlock_doctor_routes():
    with pytest.raises(HTTPException) as exc:
        asyncio.run(doctor.get_current_doctor_id(_bearer(PATIENT, "patient")))
    assert exc.value.status_code == 401


@pytest.mark.parametrize("header", ["Bearer forged.token.value", "Basic abc", "Bearer "])
def test_bad_tokens_rejected(header):
    with pytest.raises(HTTPException) as exc:
        asyncio.run(patient.get_current_patient_id(header))
    assert exc.value.status_code == 401


def test_missing_token_uses_demo_unless_auth_required(monkeypatch):
    assert str(asyncio.run(patient.get_current_patient_id(None))) == patient.DEMO_PATIENT_ID
    monkeypatch.setenv("MEDALERT_REQUIRE_AUTH", "1")
    with pytest.raises(HTTPException) as exc:
        asyncio.run(patient.get_current_patient_id(None))
    assert exc.value.status_code == 401


def test_generate_notes_rejects_other_patients():
    req = patient.ChatbotMessageRequest(patient_id=PATIENT, message="done")
    other = _bearer("650d7f3e7b1f8c9d0e1f2a00", "patient")
    with pytest.raises(HTTPException) as exc:
        asyncio.run(patient.generate_doctor_notes(req, db=None, authorization=other))
    assert exc.value.status_code == 403
