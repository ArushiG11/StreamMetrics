-- Initial PostgreSQL schema for telemetry analytics

CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-----------------------------
-- Raw events table
-----------------------------
CREATE TABLE IF NOT EXISTS events_raw (
    id          BIGSERIAL PRIMARY KEY,
    user_id     TEXT        NOT NULL,
    session_id  TEXT        NOT NULL,
    region      TEXT,
    event_type  TEXT        NOT NULL,
    content_id  TEXT        NOT NULL,
    event_ts    TIMESTAMPTZ NOT NULL,
    metadata    JSONB,
    event_hash  TEXT        NOT NULL UNIQUE
);

CREATE INDEX IF NOT EXISTS idx_events_raw_content_ts
    ON events_raw (content_id, event_ts);

CREATE INDEX IF NOT EXISTS idx_events_raw_user_ts
    ON events_raw (user_id, event_ts);

CREATE INDEX IF NOT EXISTS idx_events_raw_region
    ON events_raw (region);

-----------------------------
-- Aggregated metrics tables
-----------------------------

-- Per-video metrics
CREATE TABLE IF NOT EXISTS video_metrics (
    content_id      TEXT PRIMARY KEY,
    views           BIGINT DEFAULT 0,
    unique_viewers  BIGINT DEFAULT 0,
    likes           BIGINT DEFAULT 0
);

-- Per-user metrics
CREATE TABLE IF NOT EXISTS user_metrics (
    user_id         TEXT PRIMARY KEY,
    sessions        BIGINT DEFAULT 0,
    videos_watched  BIGINT DEFAULT 0
);

-- Per-region metrics
CREATE TABLE IF NOT EXISTS region_metrics (
    region          TEXT PRIMARY KEY,
    views           BIGINT DEFAULT 0
);

-----------------------------
-- Materialized views
-----------------------------

-- Top videos by views (and likes as tie-breaker)
DO $$
BEGIN
    IF NOT EXISTS (
        SELECT 1 FROM pg_matviews WHERE matviewname = 'mv_top_videos'
    ) THEN
        CREATE MATERIALIZED VIEW mv_top_videos AS
        SELECT content_id, views, likes
        FROM video_metrics
        ORDER BY views DESC, likes DESC
        LIMIT 50;
    END IF;
END $$;

-----------------------------
-- Utility indexes
-----------------------------

CREATE INDEX IF NOT EXISTS idx_video_metrics_views
    ON video_metrics (views DESC);

CREATE INDEX IF NOT EXISTS idx_video_metrics_likes
    ON video_metrics (likes DESC);
