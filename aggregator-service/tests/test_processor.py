# tests/test_processor.py
import json
from datetime import datetime

import psycopg2
import psycopg2.extras

from app.processors import event_hash


def test_event_hash_stable():
    event = {
        "user_id": "u1",
        "session_id": "s1",
        "event_type": "PLAY",
        "content_id": "video-123",
        "timestamp": "2025-01-01T10:00:00Z",
    }
    h1 = event_hash(event)
    h2 = event_hash(event)
    assert h1 == h2
    assert isinstance(h1, str)
    assert len(h1) == 64  # sha256 hex length
