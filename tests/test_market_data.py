from app.market_data import MarketDataError, TwelveDataClient

def test_missing_api_key_fails_closed():
    client = TwelveDataClient("")
    import asyncio
    try:
        asyncio.run(client.quote("AAPL"))
        assert False, "Expected missing API key to fail"
    except MarketDataError as exc:
        assert "not configured" in str(exc)
