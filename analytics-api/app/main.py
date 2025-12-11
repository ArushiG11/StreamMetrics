# app/main.py
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from .config import settings
from .db import init_pool, close_pool
from .utils.logger import logger
from . import queries

app = FastAPI(
    title="Telemetry Analytics API",
    version="1.0.0",
    description="Read-only API for telemetry metrics (videos, users, regions, funnels).",
)

# Allow dashboard-ui (and others) to call this
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # tighten later if needed
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def on_startup():
    logger.info("Starting analytics-api service")
    init_pool()


@app.on_event("shutdown")
def on_shutdown():
    logger.info("Shutting down analytics-api service")
    close_pool()


@app.get("/health", tags=["health"])
def health():
    return {"status": "ok", "service": settings.service_name}


@app.get("/metrics/video/{content_id}", tags=["video"])
def video_metrics(content_id: str):
    metrics = queries.get_video_metrics(content_id)
    if not metrics:
        raise HTTPException(status_code=404, detail="Video not found")
    return metrics


@app.get("/metrics/top-videos", tags=["video"])
def top_videos(limit: int = 20):
    if limit <= 0 or limit > 1000:
        raise HTTPException(status_code=400, detail="limit must be between 1 and 1000")
    return queries.get_top_videos(limit)


@app.get("/metrics/user/{user_id}", tags=["user"])
def user_metrics(user_id: str):
    metrics = queries.get_user_metrics(user_id)
    if not metrics:
        raise HTTPException(status_code=404, detail="User not found")
    return metrics


@app.get("/metrics/regions", tags=["region"])
def region_metrics():
    return queries.get_region_metrics()


@app.get("/metrics/funnel/{content_id}", tags=["funnel"])
def funnel(content_id: str):
    """
    Basic engagement funnel for a piece of content.
    Depends on the presence of appropriate event types in events_raw.
    """
    return queries.get_basic_funnel(content_id)
