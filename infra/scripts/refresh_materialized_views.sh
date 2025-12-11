#!/usr/bin/env bash
set -euo pipefail

# Simple script to refresh materialized views.
# Can be run via cron or a Kubernetes CronJob.

DB_HOST="${PG_HOST:-localhost}"
DB_PORT="${PG_PORT:-5432}"
DB_USER="${PG_USER:-telemetry}"
DB_NAME="${PG_DB:-telemetry}"

echo "Refreshing materialized views on ${DB_HOST}:${DB_PORT}/${DB_NAME} as ${DB_USER}"

psql "host=${DB_HOST} port=${DB_PORT} dbname=${DB_NAME} user=${DB_USER}" <<EOF
REFRESH MATERIALIZED VIEW CONCURRENTLY mv_top_videos;
EOF

echo "Materialized views refreshed."
