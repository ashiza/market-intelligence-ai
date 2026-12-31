import logging
from .config import (TWELVEDATA_API_KEY, ALERT_THRESHOLD_PERCENT,
                     ALERT_COOLDOWN_MINUTES, watchlist)
from .market_data import TwelveDataClient
from . import storage
from .alerts import send_telegram

log = logging.getLogger(__name__)
client = TwelveDataClient(TWELVEDATA_API_KEY)

async def run_scan() -> dict:
    symbols = watchlist()
    results, errors, alerts_sent = [], [], 0
    for symbol in symbols:
        try:
            quote = await client.quote(symbol)
            storage.save_quote(quote)
            results.append(quote)
            if abs(quote["change_percent"]) >= ALERT_THRESHOLD_PERCENT and not storage.recent_alert(
                symbol, ALERT_COOLDOWN_MINUTES
            ):
                direction = "up" if quote["change_percent"] > 0 else "down"
                message = (
                    f"Market movement alert: {symbol} is {direction} "
                    f"{quote['change_percent']:.2f}%\n"
                    f"Last price: {quote['price']} {quote['currency']}\n"
                    f"Exchange: {quote['exchange']}\n"
                    f"Source: {quote['source']} | Source time: {quote['source_timestamp']}\n"
                    "Research alert only — not a trading instruction."
                )
                if await send_telegram(message):
                    storage.save_alert(symbol, quote["change_percent"], message)
                    alerts_sent += 1
                else:
                    log.warning("Telegram is not configured; alert for %s was not sent", symbol)
        except Exception as exc:
            log.exception("Scan failed for %s", symbol)
            errors.append({"symbol": symbol, "error": str(exc)})
    return {"symbols_checked": len(symbols), "quotes": results, "errors": errors,
            "telegram_alerts_sent": alerts_sent}
