# Market Intelligence AI

A modular, evidence-led research framework for global equity-market monitoring and intraday trade-setup assessment.

## Project status

The repository now contains the research Skills and an initial deployable monitoring service. The service can poll configured symbols through Twelve Data, persist quotes in SQLite, and send threshold alerts through Telegram when credentials are configured.

**Not implemented:** autonomous trading, broker connectivity, order placement, portfolio execution, strategy backtesting, multi-provider failover, or a managed cloud deployment. The service is a monitoring foundation and must be validated before relying on it.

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
- **Market data:** Twelve Data quote API adapter. A valid API key and a plan that permits the requested symbols/call frequency are required.
- **Storage:** SQLite database persisted in a Docker volume.
- **Alerts:** Telegram Bot API with configurable percentage threshold and per-symbol cooldown.
- **Deployment:** Dockerfile and Docker Compose.
- **CI:** GitHub Actions installs dependencies, compiles the Python modules and runs tests.

## Deploy on a managed host

This repository does not provision cloud infrastructure by itself. Choose a managed container host that supports Docker, persistent volumes, environment secrets and outbound HTTPS. Configure the following values in the host's secret/environment settings:

| Variable | Purpose |
|---|---|
| `TWELVEDATA_API_KEY` | Twelve Data API key |
| `TELEGRAM_BOT_TOKEN` | Telegram bot token |
| `TELEGRAM_CHAT_ID` | Destination chat or channel ID |
| `API_ACCESS_TOKEN` | Protects manual scan endpoint |
| `WATCHLIST` | Comma-separated provider-supported symbols |
| `SCAN_INTERVAL_SECONDS` | Poll interval; minimum 60 seconds |
| `ALERT_THRESHOLD_PERCENT` | Absolute percentage move that triggers an alert |
| `ALERT_COOLDOWN_MINUTES` | Per-symbol alert cooldown |
| `DATABASE_PATH` | SQLite file path; use persistent storage |

Never put real credentials in GitHub source files, issue comments, screenshots or logs. Start with `.env.example` for local configuration, but keep the actual `.env` file untracked.

### Local Docker run

1. Copy `.env.example` to `.env`.
2. Add valid Twelve Data and Telegram credentials to `.env`.
3. Set a long random `API_ACCESS_TOKEN`.
4. Run `docker compose up --build -d`.
5. Check `http://localhost:8000/health`.

The container uses a persistent Docker volume for SQLite data. Back up that volume. For production, configure the host's persistent disk at `/data`.

## API

- `GET /health` — service status and trading-disabled flag.
- `GET /watchlist` — configured symbols.
- `GET /quotes/latest` — latest stored quote per symbol.
- `POST /scan/now` — request an immediate scan. If `API_ACCESS_TOKEN` is configured, send `Authorization: Bearer <token>`.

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
