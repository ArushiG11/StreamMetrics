-- Future schema migrations go here.
-- This file is intended for incremental changes once the system is running.
-- For now, it's a small extension over postgres-init.sql.

-- Example: additional indexes for funnels and event-type queries

CREATE INDEX IF NOT EXISTS idx_events_raw_event_type
    ON events_raw (event_type);

CREATE INDEX IF NOT EXISTS idx_events_raw_content_event_type
    ON events_raw (content_id, event_type);

-- Example: you might later add a table for cohort-level metrics or retention.
-- CREATE TABLE IF NOT EXISTS retention_metrics (...);
