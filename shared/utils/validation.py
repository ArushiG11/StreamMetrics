"""
JSON Schema-based validation for telemetry events.

This is not wired into FastAPI by default (FastAPI already validates using Pydantic),
but you can use it in standalone scripts or other services.
"""

import json
import os
from typing import Any, Dict

from jsonschema import Draft7Validator, ValidationError

# Resolve schema path relative to this file
_SCHEMA_PATH = os.path.join(os.path.dirname(__file__), "..", "schemas", "event_schema.json")


with open(_SCHEMA_PATH, "r", encoding="utf-8") as f:
    _SCHEMA = json.load(f)

_VALIDATOR = Draft7Validator(_SCHEMA)


def validate_event(event: Dict[str, Any]) -> None:
    """
    Validate event dict against the shared JSON schema.

    Raises jsonschema.ValidationError if invalid.
    """
    errors = sorted(_VALIDATOR.iter_errors(event), key=lambda e: e.path)
    if errors:
        raise ValidationError("; ".join(err.message for err in errors))
