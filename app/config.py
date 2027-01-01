import os

def _float(name: str, default: float) -> float:
    try:
        return float(os.getenv(name, str(default)))
    except ValueError:
        return default

def _int(name: str, default: int) -> int:
    try:
        return int(os.getenv(name, str(default)))
    except ValueError:
        return default

def watchlist() -> list[str]:
    raw = os.getenv("WATCHLIST", "AAPL,MSFT,NVDA")
    return [item.strip().upper() for item in raw.split(",") if item.strip()]

TWELVEDATA_API_KEY = os.getenv("TWELVEDATA_API_KEY", "")
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID", "")
# Use the container's writable temporary filesystem by default. Hosts with
# persistent storage can override this, for example with /data/market_intelligence.db.
DATABASE_PATH = os.getenv("DATABASE_PATH", "/tmp/market_intelligence.db")
SCAN_INTERVAL_SECONDS = max(60, _int("SCAN_INTERVAL_SECONDS", 300))
ALERT_THRESHOLD_PERCENT = abs(_float("ALERT_THRESHOLD_PERCENT", 2.0))
ALERT_COOLDOWN_MINUTES = max(1, _int("ALERT_COOLDOWN_MINUTES", 60))
API_ACCESS_TOKEN = os.getenv("API_ACCESS_TOKEN", "")
APP_ENV = os.getenv("APP_ENV", "production")
