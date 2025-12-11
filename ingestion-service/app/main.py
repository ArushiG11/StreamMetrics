# app/main.py
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from .config import settings
from .schemas import Event
from .pubsub_client import publisher
from .utils.logger import logger

app = FastAPI(
    title="Telemetry Ingestion API",
    version="1.0.0",
    description="Receives telemetry events and publishes them to Pub/Sub.",
)

# Allow clients or internal tools to send events easily
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # tighten for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def on_startup():
    logger.info("Starting ingestion-service")


@app.on_event("shutdown")
def on_shutdown():
    logger.info("Shutting down ingestion-service")


@app.get("/health", tags=["health"])
def health():
    return {"status": "ok", "service": settings.service_name}


@app.post("/events", tags=["events"])
def ingest_event(event: Event):
    """
    Ingest a single telemetry event.

    1. Validate payload with Pydantic.
    2. Publish to Pub/Sub topic.
    3. Immediately return success (asynchronous processing).
    """
    try:
        event_dict = event.model_dump(mode="json")
        publisher.publish_event(event_dict)
        return {"status": "queued"}
    except Exception as e:
        logger.exception(f"Failed to publish event: {e}")
        raise HTTPException(status_code=500, detail="Failed to enqueue event")


@app.post("/events/batch", tags=["events"])
def ingest_events_batch(events: list[Event]):
    """
    Optional: batch ingestion endpoint for efficiency.

    Publishes each event individually. For very high volume,
    you could optimize with a more advanced batching strategy.
    """
    try:
        for ev in events:
            publisher.publish_event(ev.model_dump(mode="json"))
        return {"status": "queued", "count": len(events)}
    except Exception as e:
        logger.exception(f"Failed to publish batch events: {e}")
        raise HTTPException(status_code=500, detail="Failed to enqueue batch events")
