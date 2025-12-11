"""
Locust load test for the ingestion-service.

Usage:
    locust -f load_test_locustfile.py --host=http://localhost:8000
"""

import random
from datetime import datetime, timezone

from locust import HttpUser, task, between


def iso_now() -> str:
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def random_event() -> dict:
    users = ["lt-user-001", "lt-user-002", "lt-user-003", "lt-user-004"]
    regions = ["US", "IN", "EU"]
    videos = ["video-001", "video-002", "video-003"]
    event_types = ["PLAY", "PAUSE", "LIKE"]

    return {
        "user_id": random.choice(users),
        "session_id": f"lt-sess-{random.randint(1, 1000):05d}",
        "region": random.choice(regions),
        "event_type": random.choice(event_types),
        "content_id": random.choice(videos),
        "timestamp": iso_now(),
        "metadata": {"device": "web"},
    }


class TelemetryUser(HttpUser):
    wait_time = between(0.1, 1.0)

    @task
    def send_event(self):
        ev = random_event()
        self.client.post("/events", json=ev)
