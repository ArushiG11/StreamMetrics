# app/config.py
import os
from pydantic import BaseModel


class Settings(BaseModel):
    # GCP Pub/Sub
    gcp_project_id: str = os.getenv("GCP_PROJECT_ID", "local-project")
    pubsub_subscription: str = os.getenv("PUBSUB_SUBSCRIPTION", "telemetry-events-sub")

    # Postgres
    pg_db: str = os.getenv("PG_DB", "telemetry")
    pg_user: str = os.getenv("PG_USER", "telemetry")
    pg_password: str = os.getenv("PG_PASSWORD", "telemetry")
    pg_host: str = os.getenv("PG_HOST", "localhost")
    pg_port: int = int(os.getenv("PG_PORT", "5432"))

    # Logging
    log_level: str = os.getenv("LOG_LEVEL", "INFO")
    service_name: str = os.getenv("SERVICE_NAME", "aggregator-service")


settings = Settings()
