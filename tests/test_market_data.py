from datetime import datetime, timezone, timedelta
import asyncio
import pytest
from fastapi import HTTPException
from app.market_data import MarketDataError, TwelveDataClient
from app.decision import assess_quote
from app import main

def test_missing_api_key_fails_closed():
    client = TwelveDataClient("")
    with pytest.raises(MarketDataError, match="not configured"):
        asyncio.run(client.quote("AAPL"))

def test_manual_scan_requires_configured_token(monkeypatch):
    monkeypatch.setattr(main, "API_ACCESS_TOKEN", "")
    with pytest.raises(HTTPException) as exc:
        main._authorise(None)
    assert exc.value.status_code == 503

def test_manual_scan_rejects_wrong_token(monkeypatch):
    monkeypatch.setattr(main, "API_ACCESS_TOKEN", "secret-token")
    with pytest.raises(HTTPException) as exc:
        main._authorise("Bearer wrong")
    assert exc.value.status_code == 401

def test_manual_scan_accepts_valid_token(monkeypatch):
    monkeypatch.setattr(main, "API_ACCESS_TOKEN", "secret-token")
    assert main._authorise("Bearer secret-token") is None

def test_quote_only_never_returns_trade():
    now = datetime.now(timezone.utc)
    result = assess_quote({
        "symbol": "AAPL", "price": 250.0, "currency": "USD",
        "exchange": "NASDAQ", "change_percent": 1.2,
        "observed_at": now.isoformat()
    }, now=now)
    assert result["decision"] == "NO TRADE"
    assert result["assessment"] == "INSUFFICIENT DATA"
    assert result["trading_enabled"] is False
    assert len(result["missing_requirements"]) >= 4

def test_stale_quote_is_flagged():
    now = datetime.now(timezone.utc)
    result = assess_quote({
        "symbol": "MSFT", "price": 400.0, "currency": "USD",
        "exchange": "NASDAQ", "change_percent": 0.5,
        "observed_at": (now - timedelta(minutes=20)).isoformat()
    }, now=now)
    assert result["decision"] == "NO TRADE"
    assert any("fresh" in item for item in result["missing_requirements"])
