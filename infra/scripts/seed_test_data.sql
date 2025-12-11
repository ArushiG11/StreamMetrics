-- Seed some basic test data for local development.

INSERT INTO video_metrics (content_id, views, unique_viewers, likes)
VALUES
    ('video-001', 120, 80, 30),
    ('video-002', 90,  60, 25),
    ('video-003', 45,  30, 10)
ON CONFLICT (content_id) DO NOTHING;

INSERT INTO user_metrics (user_id, sessions, videos_watched)
VALUES
    ('user-001', 5, 10),
    ('user-002', 3, 7),
    ('user-003', 1, 2)
ON CONFLICT (user_id) DO NOTHING;

INSERT INTO region_metrics (region, views)
VALUES
    ('US', 200),
    ('IN', 150),
    ('EU', 75)
ON CONFLICT (region) DO NOTHING;

-- Seed a few raw events as examples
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
VALUES
    ('user-001', 'sess-001', 'US', 'PLAY', 'video-001', NOW() - INTERVAL '10 minutes', '{"device": "web"}', 'seed-ev-1'),
    ('user-001', 'sess-001', 'US', 'LIKE', 'video-001', NOW() - INTERVAL '9 minutes',  '{"device": "web"}', 'seed-ev-2'),
    ('user-002', 'sess-002', 'IN', 'PLAY', 'video-002', NOW() - INTERVAL '8 minutes',  '{"device": "mobile"}', 'seed-ev-3')
ON CONFLICT (event_hash) DO NOTHING;
