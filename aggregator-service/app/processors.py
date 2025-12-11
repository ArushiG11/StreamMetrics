# app/processors.py
import hashlib
import json
from datetime import datetime
from typing import Dict, Any

from .db import get_conn, put_conn
from .utils.logger import logger


def event_hash(event: Dict[str, Any]) -> str:
    """
    Create a deterministic hash of an event based on key fields.

    This is used to enforce idempotency in the DB via a UNIQUE constraint
    on events_raw(event_hash).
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
    return hashlib.sha256(key_fields.encode("utf-8")).hexdigest()


def _parse_timestamp(ts: str | datetime) -> datetime:
    if isinstance(ts, datetime):
        return ts
    # Assume ISO8601 string
    return datetime.fromisoformat(ts.replace("Z", "+00:00"))


def process_event(event: Dict[str, Any]) -> None:
    """
    Main entry point to process one event.

    1. Insert into events_raw using event_hash to avoid duplicates.
    2. If inserted, update aggregated metric tables depending on event_type.
    """
    conn = get_conn()
    try:
        cur = conn.cursor()
        h = event_hash(event)

        # 1) Insert raw event idempotently
        cur.execute(
            """
            INSERT INTO events_raw (
                user_id,
                session_id,
                region,
                event_type,
                content_id,
                event_ts,
                metadata,
                event_hash
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            ON CONFLICT (event_hash) DO NOTHING;
            """,
            (
                event.get("user_id"),
                event.get("session_id"),
                event.get("region"),
                event.get("event_type"),
                event.get("content_id"),
                _parse_timestamp(event.get("timestamp")),
                json.dumps(event.get("metadata") or {}),
                h,
            ),
        )

        # If no row inserted, it's a duplicate; skip metric updates.
        if cur.rowcount == 0:
            logger.debug("Duplicate event detected, skipping metrics update")
            conn.commit()
            return

        event_type = (event.get("event_type") or "").upper()
        if event_type == "PLAY":
            _update_on_play(cur, event)
        elif event_type == "LIKE":
            _update_on_like(cur, event)
        elif event_type == "PAUSE":
            _update_on_pause(cur, event)
        # Add more event types (STOP, PROGRESS_25, etc.) as needed

        conn.commit()
    except Exception as e:
        conn.rollback()
        logger.exception(f"Error processing event: {e}")
        raise
    finally:
        put_conn(conn)


def _update_on_play(cur, event: Dict[str, Any]) -> None:
    user_id = event.get("user_id")
    content_id = event.get("content_id")
    region = event.get("region")

    # video_metrics: increment views
    cur.execute(
        """
        INSERT INTO video_metrics (content_id, views, unique_viewers, likes)
        VALUES (%s, 1, 1, 0)
        ON CONFLICT (content_id) DO UPDATE
        SET views = video_metrics.views + 1;
        """,
        (content_id,),
    )

    # Recompute unique_viewers for this content_id
    cur.execute(
        """
        UPDATE video_metrics AS vm
        SET unique_viewers = sub.cnt
        FROM (
            SELECT content_id, COUNT(DISTINCT user_id) AS cnt
            FROM events_raw
            WHERE content_id = %s
            GROUP BY content_id
        ) AS sub
        WHERE vm.content_id = sub.content_id;
        """,
        (content_id,),
    )

    # user_metrics: track videos_watched
    cur.execute(
        """
        INSERT INTO user_metrics (user_id, sessions, videos_watched)
        VALUES (%s, 1, 1)
        ON CONFLICT (user_id) DO UPDATE
        SET videos_watched = user_metrics.videos_watched + 1;
        """,
        (user_id,),
    )

    # region_metrics: track views per region
    if region:
        cur.execute(
            """
            INSERT INTO region_metrics (region, views)
            VALUES (%s, 1)
            ON CONFLICT (region) DO UPDATE
            SET views = region_metrics.views + 1;
            """,
            (region,),
        )

    logger.debug(f"Updated metrics for PLAY event on content_id={content_id}")


def _update_on_like(cur, event: Dict[str, Any]) -> None:
    content_id = event.get("content_id")

    cur.execute(
        """
        INSERT INTO video_metrics (content_id, views, unique_viewers, likes)
        VALUES (%s, 0, 0, 1)
        ON CONFLICT (content_id) DO UPDATE
        SET likes = video_metrics.likes + 1;
        """,
        (content_id,),
    )

    logger.debug(f"Updated metrics for LIKE event on content_id={content_id}")


def _update_on_pause(cur, event: Dict[str, Any]) -> None:
    """
    Placeholder for PAUSE events.

    You might use this later to compute engagement time, drop-offs, etc.
    For now, it does nothing but is included to show the extensible structure.
    """
    logger.debug(
        f"Received PAUSE event for content_id={event.get('content_id')}, no metrics updated"
    )
