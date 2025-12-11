# app/config.py
import os
from pydantic import BaseModel


class Settings(BaseModel):
    # GCP Pub/Sub
    gcp_project_id: str = os.getenv("GCP_PROJECT_ID", "local-project")
    pubsub_topic: str = os.getenv("PUBSUB_TOPIC", "telemetry-events")

    # API
    api_host: str = os.getenv("API_HOST", "0.0.0.0")
    api_port: int = int(os.getenv("API_PORT", "8000"))

    # Logging
    log_level: str = os.getenv("LOG_LEVEL", "INFO")
    service_name: str = os.getenv("SERVICE_NAME", "ingestion-service")


settings = Settings()
