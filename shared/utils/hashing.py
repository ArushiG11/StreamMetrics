"""
Shared hashing utilities.

You can import event_hash from here in both ingestion and aggregator
if you decide to centralize the logic.
"""

import hashlib
from typing import Any, Dict


def deterministic_event_key(event: Dict[str, Any]) -> str:
    """
    Build a canonical string key from an event.

    This should match the logic in aggregator-service's event_hash
    so that the same event always produces the same hash.
    """
    key_fields = "|".join(
        [
            str(event.get("user_id", "")),
            str(event.get("session_id", "")),
            str(event.get("event_type", "")),
            str(event.get("content_id", "")),
            str(event.get("timestamp", "")),
        ]
    )
    return key_fields


def event_hash(event: Dict[str, Any]) -> str:
    """
    Compute a SHA-256 hex digest for an event based on deterministic_event_key.
    """
    key = deterministic_event_key(event)
    return hashlib.sha256(key.encode("utf-8")).hexdigest()
