import asyncio
import pytest
from fastapi import HTTPException
from app.market_data import MarketDataError, TwelveDataClient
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
