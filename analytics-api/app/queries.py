# app/queries.py
from typing import List, Dict, Any, Optional
from .db import get_conn, put_conn
from .utils.logger import logger


def _fetch_one(query: str, params: tuple | None = None) -> Optional[tuple]:
    conn = get_conn()
    try:
        cur = conn.cursor()
        cur.execute(query, params or ())
        row = cur.fetchone()
        conn.commit()
        return row
    finally:
        put_conn(conn)


def _fetch_all(query: str, params: tuple | None = None) -> List[tuple]:
    conn = get_conn()
    try:
        cur = conn.cursor()
        cur.execute(query, params or ())
        rows = cur.fetchall()
        conn.commit()
        return rows
    finally:
        put_conn(conn)


def get_video_metrics(content_id: str) -> Optional[Dict[str, Any]]:
    row = _fetch_one(
        """
        SELECT content_id, views, unique_viewers, likes
        FROM video_metrics
        WHERE content_id = %s;
        """,
        (content_id,),
    )

    if not row:
        return None

    return {
        "content_id": row[0],
        "views": row[1],
        "unique_viewers": row[2],
        "likes": row[3],
    }


def get_top_videos(limit: int = 20) -> List[Dict[str, Any]]:
    rows = _fetch_all(
        """
        SELECT content_id, views, likes
        FROM mv_top_videos
        ORDER BY views DESC
        LIMIT %s;
        """,
        (limit,),
    )

    return [
        {"content_id": r[0], "views": r[1], "likes": r[2]}
        for r in rows
    ]


def get_user_metrics(user_id: str) -> Optional[Dict[str, Any]]:
    row = _fetch_one(
        """
        SELECT user_id, sessions, videos_watched
        FROM user_metrics
        WHERE user_id = %s;
        """,
        (user_id,),
    )

    if not row:
        return None

    return {
        "user_id": row[0],
        "sessions": row[1],
        "videos_watched": row[2],
    }


def get_region_metrics() -> List[Dict[str, Any]]:
    rows = _fetch_all(
        """
        SELECT region, views
        FROM region_metrics
        ORDER BY views DESC;
        """
    )

    return [{"region": r[0], "views": r[1]} for r in rows]


def get_basic_funnel(content_id: str) -> Dict[str, Any]:
    """
    Example funnel using events_raw:

    - PLAY
    - PROGRESS_25
    - PROGRESS_50
    - PROGRESS_75
    - COMPLETE

    This assumes event_type values exist with these names.
    If not present in DB yet, this function will just report zeros.
    """
    conn = get_conn()
    try:
        cur = conn.cursor()
        cur.execute(
            """
            SELECT event_type, COUNT(*) AS cnt
            FROM events_raw
            WHERE content_id = %s
              AND event_type IN (
                  'PLAY',
                  'PROGRESS_25',
                  'PROGRESS_50',
                  'PROGRESS_75',
                  'COMPLETE'
              )
            GROUP BY event_type;
            """,
            (content_id,),
        )
        rows = cur.fetchall()
        conn.commit()
    finally:
        put_conn(conn)

    counts = {
        "PLAY": 0,
        "PROGRESS_25": 0,
        "PROGRESS_50": 0,
        "PROGRESS_75": 0,
        "COMPLETE": 0,
    }

    for etype, cnt in rows:
        if etype in counts:
            counts[etype] = cnt

    logger.debug(f"Funnel for content_id={content_id}: {counts}")
    return {
        "content_id": content_id,
        "steps": [
            {"step": "PLAY", "count": counts["PLAY"]},
            {"step": "PROGRESS_25", "count": counts["PROGRESS_25"]},
            {"step": "PROGRESS_50", "count": counts["PROGRESS_50"]},
            {"step": "PROGRESS_75", "count": counts["PROGRESS_75"]},
            {"step": "COMPLETE", "count": counts["COMPLETE"]},
        ],
    }
