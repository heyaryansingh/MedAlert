"""The FastAPI app module must import (i.e. the server must be able to start)."""

import importlib
import os

import pytest

pytest.importorskip("motor")
pytest.importorskip("google.generativeai")


def test_backend_main_imports():
    os.environ.setdefault("GEMINI_API_KEY", "test-key")
    main = importlib.import_module("backend.main")
    assert any(getattr(r, "path", "") == "/api/auth/patient/login" for r in main.app.routes)
