"""Tests CI runs on every PR. Point at a throwaway SQLite, then drive the app."""

import os
import tempfile

# Set before importing the app — db.py reads DATABASE_URL at import.
os.environ["DATABASE_URL"] = f"sqlite:///{tempfile.mktemp(suffix='.db')}"
os.environ["ALLOWED_ORIGINS"] = "http://localhost:5173"

from fastapi.testclient import TestClient  # noqa: E402

from app.main import app  # noqa: E402


def test_health():
    with TestClient(app) as client:
        assert client.get("/health").json()["status"] == "ok"


def test_secret_check_never_leaks_the_key():
    with TestClient(app) as client:
        body = client.get("/secret-check").json()
    assert set(body) == {"infrared_key_configured", "note"}  # no raw key in the response
    assert body["infrared_key_configured"] is False


def test_save_then_load_persists():
    with TestClient(app) as client:
        created = client.post("/items", json={"text": "hello Vienna"})
        assert created.status_code == 200
        assert client.get("/items").json()[0]["text"] == "hello Vienna"
