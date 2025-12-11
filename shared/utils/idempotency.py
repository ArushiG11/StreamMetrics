"""
Helper functions for idempotent processing and duplicate detection.

These are primarily conceptual helpers; the aggregator-service currently
implements its own event_hash logic, but you can refactor to call this module.
"""

from typing import Any, Dict

from .hashing import event_hash


def compute_idempotency_key(event: Dict[str, Any]) -> str:
    """
    Compute an idempotency key for an event.

    This can be stored in a DB column with a UNIQUE constraint (event_hash),
    ensuring that duplicate deliveries of the same event won't be processed twice.
    """
    return event_hash(event)


def is_duplicate(event: Dict[str, Any], seen_keys: set[str]) -> bool:
    """
    Simple in-memory duplicate detection, useful for testing or
    in-memory workers (not for production scale).

    :param event: event dict
    :param seen_keys: a set of previously seen idempotency keys
    """
    key = compute_idempotency_key(event)
    return key in seen_keys
