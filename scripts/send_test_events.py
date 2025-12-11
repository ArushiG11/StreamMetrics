#!/usr/bin/env python
"""
Send a small batch of test events to the ingestion-service.

Usage:
    python send_test_events.py
"""

import json
import random
import time
from datetime import datetime, timezone

import requests

INGESTION_URL = "http://localhost:8000/events"


def iso_now() -> str:
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def make_event(user_id: str, session_id: str, region: str, event_type: str, content_id: str):
    return {
        "user_id": user_id,
        "session_id": session_id,
        "region": region,
        "event_type": event_type,
        "content_id": content_id,
        "timestamp": iso_now(),
        "metadata": {
            "device": random.choice(["web", "ios", "android"]),
            "app_version": "1.0.0",
        },
    }


def main():
    users = ["user-001", "user-002", "user-003"]
    regions = ["US", "IN", "EU"]
    videos = ["video-001", "video-002", "video-003"]

    events = []

    # A few PLAY events
    for _ in range(10):
        events.append(
            make_event(
                user_id=random.choice(users),
                session_id=f"sess-{random.randint(1, 5):03d}",
                region=random.choice(regions),
                event_type="PLAY",
                content_id=random.choice(videos),
            )
        )

    # A few LIKE events
    for _ in range(5):
        events.append(
            make_event(
                user_id=random.choice(users),
                session_id=f"sess-{random.randint(1, 5):03d}",
                region=random.choice(regions),
                event_type="LIKE",
                content_id=random.choice(videos),
            )
        )

    print(f"Sending {len(events)} events to {INGESTION_URL}")

    for ev in events:
        resp = requests.post(INGESTION_URL, json=ev, timeout=5)
        print(resp.status_code, resp.text)
        time.sleep(0.1)


if __name__ == "__main__":
    main()
