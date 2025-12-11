#!/usr/bin/env python
"""
Simulate multiple clients sending telemetry events continuously.

Usage:
    python simulate_clients.py --rate 5

This is useful to watch the whole pipeline in action:
clients -> ingestion-service -> Pub/Sub -> aggregator -> Postgres -> analytics-api.
"""

import argparse
import random
import time
from datetime import datetime, timezone

import requests

INGESTION_URL = "http://localhost:8000/events"


def iso_now() -> str:
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def generate_random_event() -> dict:
    users = ["user-001", "user-002", "user-003", "user-004", "user-005"]
    regions = ["US", "IN", "EU", "BR", "JP"]
    videos = ["video-001", "video-002", "video-003", "video-004", "video-005"]
    event_types = ["PLAY", "PAUSE", "LIKE", "PROGRESS_25", "PROGRESS_50", "PROGRESS_75", "COMPLETE"]

    user_id = random.choice(users)
    session_id = f"sess-{random.randint(1, 20):03d}"
    content_id = random.choice(videos)
    region = random.choice(regions)
    event_type = random.choice(event_types)

    return {
        "user_id": user_id,
        "session_id": session_id,
        "region": region,
        "event_type": event_type,
        "content_id": content_id,
        "timestamp": iso_now(),
        "metadata": {
            "device": random.choice(["web", "ios", "android", "tv"]),
            "network": random.choice(["wifi", "4g", "5g"]),
            "app_version": random.choice(["1.0.0", "1.1.0", "1.2.0"]),
        },
    }


def main(rate: float):
    """
    :param rate: events per second
    """
    interval = 1.0 / rate if rate > 0 else 0

    print(f"Starting client simulation at ~{rate} events/sec -> {INGESTION_URL}")
    while True:
        event = generate_random_event()
        try:
            resp = requests.post(INGESTION_URL, json=event, timeout=3)
            print(f"{resp.status_code} {resp.text}")
        except Exception as e:
            print(f"Error sending event: {e}")
        time.sleep(interval)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--rate", type=float, default=2.0, help="events per second")
    args = parser.parse_args()
    main(rate=args.rate)
