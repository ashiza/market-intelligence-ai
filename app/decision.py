from datetime import datetime, timezone
from . import storage

MAX_QUOTE_AGE_SECONDS = 900

def assess_quote(quote: dict, now: datetime | None = None) -> dict:
    """Conservative decision gate: quote-only data can never produce TRADE."""
    now = now or datetime.now(timezone.utc)
    missing = [
        "intraday OHLCV history and validated technical indicators",
        "verified news/catalyst and market-session context",
        "spread/liquidity and execution-cost assessment",
        "account equity, risk budget, position exposure and instrument specifications",
    ]
    observed = quote.get("observed_at")
    age_seconds = None
    stale = True
    try:
        stamp = datetime.fromisoformat(observed.replace("Z", "+00:00"))
        if stamp.tzinfo is None:
            stamp = stamp.replace(tzinfo=timezone.utc)
        age_seconds = max(0, int((now - stamp).total_seconds()))
        stale = age_seconds > MAX_QUOTE_AGE_SECONDS
    except (AttributeError, TypeError, ValueError):
        pass

    if stale:
        missing.insert(0, "fresh, timestamp-validated quote (maximum age 15 minutes)")
    return {
        "symbol": quote.get("symbol", "UNKNOWN"),
        "decision": "NO TRADE",
        "assessment": "INSUFFICIENT DATA" if missing else "NOT ASSESSED",
        "price": quote.get("price"),
        "currency": quote.get("currency"),
        "exchange": quote.get("exchange"),
        "change_percent": quote.get("change_percent"),
        "quote_timestamp": observed,
        "quote_age_seconds": age_seconds,
        "missing_requirements": missing,
        "reason": "The live service currently has quote data only. A trade cannot pass the technical, catalyst, liquidity and risk gates.",
        "trading_enabled": False,
    }

def latest_decisions() -> list[dict]:
    return [assess_quote(q) for q in storage.latest_quotes()]
