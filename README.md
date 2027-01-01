# Market Intelligence AI

A modular, evidence-led research framework for global equity-market monitoring and intraday trade-setup assessment.

## Project status

The repository contains research Skills and a deployable monitoring service. The service can poll configured symbols through Twelve Data, store quotes in SQLite, and send threshold alerts through Telegram when credentials are configured.

**Not implemented:** autonomous trading, broker connectivity, order placement, portfolio execution, strategy backtesting, or multi-provider failover. The service is a monitoring and research foundation and must be validated before relying on it.

## Research Skills

- [Global market scan](skills/global-market-scan/SKILL.md)
- [Technical analysis](skills/technical-analysis/SKILL.md)
- [Fundamental research](skills/fundamental-research/SKILL.md)
- [News and sentiment](skills/news-sentiment/SKILL.md)
- [Risk review](skills/risk-review/SKILL.md)
- [Trade setup review](skills/trade-setup-review/SKILL.md)
- [Performance review](skills/performance-review/SKILL.md)

## Execution infrastructure

- **API:** FastAPI service with health, watchlist, latest-quote and manual-scan endpoints.
- **Scheduler:** APScheduler polls the configured watchlist at a configurable interval.
- **Market data:** Twelve Data quote API adapter. A valid API key and a plan that permits the requested symbols and call frequency are required.
- **Storage:** SQLite. Persistent storage is recommended; a temporary writable path is supported for a first deployment without a volume.
- **Alerts:** Telegram Bot API with configurable percentage threshold and per-symbol cooldown.
- **Deployment:** Dockerfile and Docker Compose. The container honours the host-provided `PORT` variable and defaults to port 8000 locally.
- **CI:** GitHub Actions installs dependencies, compiles the Python modules and runs tests.

## Railway deployment

1. Connect this GitHub repository to a Railway service and deploy from the `main` branch.
2. In the service's **Variables** tab, configure the variables in the table below. Do not commit real credentials to GitHub.
3. If you previously set `DATABASE_PATH=/data/market_intelligence.db` but have not attached a Railway volume, change it to `/tmp/market_intelligence.db` or remove the variable so the application default is used.
4. In **Settings → Networking**, generate a public domain if you need to call the API from outside Railway.
5. Check the public `/health` endpoint after the new deployment becomes active.

**No Railway volume is required for this initial deployment.** The default SQLite path is `/tmp/market_intelligence.db`, which is writable without adding a volume. This is temporary storage: quote history and alert-cooldown records can be lost when the container is restarted or redeployed. Add a Railway volume mounted at `/data` later, then set `DATABASE_PATH=/data/market_intelligence.db` for persistent storage.

Railway supplies the `PORT` environment variable; the Dockerfile now uses it automatically. Do not hard-code a separate port unless the hosting provider specifically requires it.

## Environment variables

| Variable | Purpose |
|---|---|
| `TWELVEDATA_API_KEY` | Twelve Data API key |
| `TELEGRAM_BOT_TOKEN` | Telegram bot token |
| `TELEGRAM_CHAT_ID` | Destination chat or channel ID |
| `API_ACCESS_TOKEN` | Protects the manual scan endpoint |
| `WATCHLIST` | Comma-separated provider-supported symbols |
| `SCAN_INTERVAL_SECONDS` | Poll interval; minimum 60 seconds |
| `ALERT_THRESHOLD_PERCENT` | Absolute percentage move that triggers an alert |
| `ALERT_COOLDOWN_MINUTES` | Per-symbol alert cooldown |
| `DATABASE_PATH` | SQLite file path; use `/data/market_intelligence.db` when a persistent volume is mounted |

Never put real credentials in GitHub source files, issue comments, screenshots or logs. Keep the actual `.env` file untracked. Do not paste API keys or bot tokens into chat.

## Local Docker run

1. Copy `.env.example` to `.env`.
2. Add valid Twelve Data and Telegram credentials to `.env`.
3. Set a long random `API_ACCESS_TOKEN`.
4. Run `docker compose up --build -d`.
5. Check `http://localhost:8000/health`.

Docker Compose mounts a persistent volume at `/data` and sets the database path accordingly. Back up that volume.

## API

- `GET /health` — service status and trading-disabled flag.
- `GET /watchlist` — configured symbols.
- `GET /quotes/latest` — latest stored quote per symbol.
- `POST /scan/now` — request an immediate scan using `Authorization: Bearer <API_ACCESS_TOKEN>`.

The first scheduled scan occurs after the configured interval. Manual scan requests can be used for a controlled initial check.

## Operating principles and limitations

1. Time-stamp observations and preserve provider/source timestamps.
2. Confirm each symbol is valid for the configured market-data provider.
3. Respect provider quotas, exchange entitlements and data licensing terms.
4. Treat provider data as an input, not a guaranteed executable price.
5. Alert messages are informational and are not trade recommendations.
6. If credentials or data are missing, report an error; never fabricate a quote.
7. Keep broker integration and all order execution disabled until separately designed, authorised, tested and reviewed.
8. Add monitoring, backups, secret rotation, rate-limit handling and provider failover before production-critical use.

This project is not investment advice and does not guarantee accuracy or returns. Intraday trading can result in rapid losses.
