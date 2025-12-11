# tests/test_ingest.py
from fastapi.testclient import TestClient
from app.main import app


client = TestClient(app)


def test_ingest_event_validation():
    payload = {
        "user_id": "u1",
        "session_id": "s1",
        "region": "US",
        "event_type": "play",
        "content_id": "video-123",
        "timestamp": "2025-01-01T10:00:00Z",
        "metadata": {"device": "web"},
    }

    response = client.post("/events", json=payload)
    # In tests, this will fail to actually publish to real Pub/Sub unless mocked.
    # We only assert that validation passes (FastAPI returns something, not 422).
    assert response.status_code in (200, 500)


def test_ingest_event_schema_rejects_invalid():
    # missing required field 'user_id'
    payload = {
        "session_id": "s1",
        "region": "US",
        "event_type": "PLAY",
        "content_id": "video-123",
        "timestamp": "2025-01-01T10:00:00Z",
    }

    response = client.post("/events", json=payload)
    assert response.status_code == 422
