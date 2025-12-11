# app/schemas.py
from datetime import datetime
from typing import Dict, Optional

from pydantic import BaseModel, Field, field_validator


class Event(BaseModel):
    """
    Canonical telemetry event schema.

    This should stay consistent with what the aggregator expects:
    - user_id
    - session_id
    - region
    - event_type
    - content_id
    - timestamp (ISO8601)
    - metadata (arbitrary JSON)
    """

    user_id: str = Field(..., description="Unique identifier of the user")
    session_id: str = Field(..., description="Unique identifier of the session")
    region: str = Field(..., description="Region code, e.g., US, IN")
    event_type: str = Field(..., description="Type of event, e.g., PLAY, PAUSE, LIKE")
    content_id: str = Field(..., description="Content/video identifier")
    timestamp: datetime = Field(..., description="Event timestamp in ISO8601")
    metadata: Optional[Dict] = Field(default_factory=dict)

    @field_validator("event_type")
    @classmethod
    def normalize_event_type(cls, v: str) -> str:
        return v.strip().upper()
