import logging
import secrets
from contextlib import asynccontextmanager
from fastapi import FastAPI, Header, HTTPException
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from . import storage
from .config import SCAN_INTERVAL_SECONDS, API_ACCESS_TOKEN, watchlist
from .monitor import run_scan

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s %(message)s")
scheduler = AsyncIOScheduler(timezone="UTC")

@asynccontextmanager
async def lifespan(app: FastAPI):
    storage.initialise()
    scheduler.add_job(run_scan, "interval", seconds=SCAN_INTERVAL_SECONDS,
                      id="market_scan", replace_existing=True, max_instances=1,
                      coalesce=True)
    scheduler.start()
    logging.info("Scheduler started; interval=%s seconds", SCAN_INTERVAL_SECONDS)
    yield
    scheduler.shutdown(wait=False)

app = FastAPI(title="Market Intelligence AI", version="0.1.0", lifespan=lifespan)

def _authorise(authorization: str | None):
    if not API_ACCESS_TOKEN:
        raise HTTPException(status_code=503, detail="Manual scan is disabled until API_ACCESS_TOKEN is configured")
    supplied = (authorization or "").removeprefix("Bearer ").strip()
    if not secrets.compare_digest(supplied, API_ACCESS_TOKEN):
        raise HTTPException(status_code=401, detail="Invalid API token")

@app.get("/health")
async def health():
    return {"status": "ok", "service": "market-intelligence-ai",
            "trading_enabled": False, "scheduler_interval_seconds": SCAN_INTERVAL_SECONDS}

@app.get("/watchlist")
async def get_watchlist():
    return {"symbols": watchlist()}

@app.get("/quotes/latest")
async def get_latest_quotes():
    return {"quotes": storage.latest_quotes()}

@app.post("/scan/now")
async def scan_now(authorization: str | None = Header(default=None)):
    _authorise(authorization)
    return await run_scan()
