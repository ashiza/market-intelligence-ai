from datetime import datetime, timezone
import httpx

BASE_URL = "https://api.twelvedata.com"

class MarketDataError(RuntimeError):
    pass

class TwelveDataClient:
    def __init__(self, api_key: str):
        self.api_key = api_key

    async def quote(self, symbol: str) -> dict:
        if not self.api_key:
            raise MarketDataError("TWELVEDATA_API_KEY is not configured")
        try:
            async with httpx.AsyncClient(timeout=15) as client:
                response = await client.get(
                    f"{BASE_URL}/quote",
                    params={"symbol": symbol, "apikey": self.api_key},
                )
                response.raise_for_status()
                payload = response.json()
        except (httpx.HTTPError, ValueError) as exc:
            raise MarketDataError(f"Market-data request failed for {symbol}: {exc}") from exc

        if payload.get("status") == "error" or "code" in payload:
            raise MarketDataError(f"Twelve Data rejected {symbol}: {payload.get('message', 'unknown error')}")
        try:
            price = float(payload["close"])
            change = float(payload["change"])
            change_percent = float(payload["percent_change"])
        except (KeyError, TypeError, ValueError) as exc:
            raise MarketDataError(f"Incomplete quote returned for {symbol}") from exc

        return {
            "symbol": symbol,
            "price": price,
            "change": change,
            "change_percent": change_percent,
            "currency": payload.get("currency", "UNKNOWN"),
            "exchange": payload.get("exchange", "UNKNOWN"),
            "source": "Twelve Data",
            "source_timestamp": payload.get("datetime"),
            "observed_at": datetime.now(timezone.utc).isoformat(),
        }
