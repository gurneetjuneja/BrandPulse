import os
import asyncio
from fastapi import FastAPI, Request, Query
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
from typing import Optional

load_dotenv()

from .sse import EventBroadcaster
from .ingest.newsapi import newsapi_poll_task
from .ingest.reddit import reddit_poll_task
from .ingest.rss import rss_poll_task
from .crud import get_recent_mentions, get_stats, get_alerts, get_clusters
from .jobs.cluster_job import run_clustering
from .jobs.spike_detector import detect_spike

app = FastAPI(
    title="BrandPulse API",
    description="Real-time brand mention and reputation tracker for Zomato",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

broadcaster = EventBroadcaster()

@app.on_event("startup")
async def startup_tasks():
    print("Starting BrandPulse API...")

    loop = asyncio.get_event_loop()

    loop.create_task(newsapi_poll_task(broadcaster, interval_seconds=120))
    loop.create_task(reddit_poll_task(broadcaster, interval_seconds=150))
    loop.create_task(rss_poll_task(broadcaster, interval_seconds=300))  # RSS every 5 minutes

    loop.create_task(periodic_clustering(600))
    loop.create_task(periodic_spike_detection(300))

    print("All background tasks started")

async def periodic_clustering(interval_seconds: int):
    await asyncio.sleep(60)

    while True:
        try:
            print("Running clustering job...")
            result = run_clustering(k=6)
            print(f"Clustering result: {result}")
        except Exception as e:
            print(f"Clustering job error: {e}")

        await asyncio.sleep(interval_seconds)

async def periodic_spike_detection(interval_seconds: int):
    await asyncio.sleep(90)

    while True:
        try:
            print("Running spike detection...")
            brand = os.getenv("BRAND_KEYWORDS", "zomato").split(",")[0]
            result = detect_spike(brand=brand)

            if result.get("status") == "spike":
                print(f"SPIKE DETECTED: {result.get('note')}")

                await broadcaster.push({
                    "type": "alert",
                    "payload": {
                        "metric": "mentions_per_hour",
                        "value": result.get("latest"),
                        "notes": result.get("note")
                    }
                })
        except Exception as e:
            print(f"Spike detection error: {e}")

        await asyncio.sleep(interval_seconds)

@app.get("/")
def root():
    return {
        "message": "BrandPulse API - Real-time Brand Mention Tracker",
        "endpoints": {
            "health": "/health",
            "stream": "/stream",
            "mentions": "/mentions",
            "stats": "/stats",
            "alerts": "/alerts",
            "clusters": "/clusters"
        }
    }

@app.get("/health")
def health():
    return {"status": "ok", "service": "BrandPulse"}

@app.get("/stream")
async def stream(request: Request):
    return await broadcaster.stream(request)

@app.get("/mentions")
def mentions(
    limit: int = Query(50, ge=1, le=200),
    source: Optional[str] = Query(None),
    sentiment: Optional[str] = Query(None)
):
    return get_recent_mentions(limit=limit, source=source, sentiment=sentiment)

@app.get("/stats")
def stats():
    return get_stats()

@app.get("/alerts")
def alerts(limit: int = Query(50, ge=1, le=100)):
    return get_alerts(limit=limit)

@app.get("/clusters")
def clusters():
    return get_clusters()

@app.post("/trigger-clustering")
def trigger_clustering(k: int = Query(6, ge=2, le=20)):
    result = run_clustering(k=k)
    return result

@app.post("/trigger-spike-detection")
def trigger_spike_detection():
    brand = os.getenv("BRAND_KEYWORDS", "zomato").split(",")[0]
    result = detect_spike(brand=brand)
    return result
