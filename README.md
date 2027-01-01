# Market Intelligence AI

A modular, evidence-led research framework for global equity-market monitoring and intraday trade-setup assessment.

## Project status

The deployed service monitors configured symbols through Twelve Data, stores quotes in SQLite, sends threshold alerts through Telegram when configured, and exposes a read-only decision board. The decision engine is deliberately fail-closed: quote-only data produces **NO TRADE — INSUFFICIENT DATA**. It cannot produce a TRADE outcome until the missing evidence and risk gates are implemented and validated.

**Not implemented:** autonomous trading, broker connectivity, order placement, portfolio execution, strategy backtesting, or multi-provider failover. The dashboard is decision-support infrastructure, not an execution platform.

## Approved market and research configuration

The initial research scope is US equities listed on NYSE/NASDAQ, with a deliberately small pilot watchlist (`AAPL,MSFT,NVDA`). Strategy research compares momentum, breakout, reversal and mean-reversion approaches. Evidence combines white papers, academic studies and timestamped market data. These are research settings, not live trading permissions. Confirm Twelve Data intraday-history access, symbol entitlements and request quotas before expanding the watchlist. See the [US intraday implementation plan](docs/us-intraday-implementation-plan.md) for the staged build, validation requirements and acceptance gates.

## Research Skills

- [Global market scan](skills/global-market-scan/SKILL.md)
- [Technical analysis](skills/technical-analysis/SKILL.md)
- [Fundamental research](skills/fundamental-research/SKILL.md)
- [News and sentiment](skills/news-sentiment/SKILL.md)
- [Risk review](skills/risk-review/SKILL.md)
- [Trade setup review](skills/trade-setup-review/SKILL.md)
- [Performance review](skills/performance-review/SKILL.md)

## Current execution infrastructure

- **API:** FastAPI health, watchlist, quote, decision, dashboard and authenticated manual-scan endpoints.
- **Dashboard:** `/dashboard` displays each symbol's decision, latest quote, quote age and missing evidence checks.
- **Decision API:** `/decisions` returns structured per-symbol assessments. Current quote-only service returns NO TRADE / INSUFFICIENT DATA; this is intentional.
- **Scheduler:** APScheduler polls the configured watchlist at a configurable interval.
- **Market data:** Twelve Data quote API adapter. A valid API key and a plan that permits requested symbols and call frequency are required.
- **Storage:** SQLite. Persistent storage is recommended; a temporary writable path is supported for a first deployment without a volume.
- **Alerts:** Telegram Bot API with configurable percentage threshold and per-symbol cooldown.
- **Deployment:** Dockerfile and Docker Compose; container honours host-provided `PORT`.
- **CI:** GitHub Actions installs dependencies, compiles Python modules and runs tests.

## Decision gates

A TRADE assessment is intentionally blocked until all of the following are available and validated for the same instrument and relevant time window:

1. Fresh, timestamped intraday OHLCV history and calculated technical indicators.
2. Verified news/catalyst and market-session context.
3. Spread, liquidity and execution-cost assessment.
4. Explicit account equity, risk budget, position exposure, instrument multiplier and currency basis.
5. A defined conditional setup, confirmation and invalidation logic.

Missing, stale or contradictory evidence must result in NO TRADE. A future TRADE label will mean only that the configured decision rules passed; it will not mean an order was placed or guarantee an outcome.

## Railway deployment

1. Connect this GitHub repository to a Railway service and deploy from the `main` branch.
2. In the service's **Variables** tab, configure the variables below. Never commit real credentials.
3. If `DATABASE_PATH=/data/market_intelligence.db` is set without a Railway volume, change it to `/tmp/market_intelligence.db` or remove it.
4. In **Settings → Networking**, generate a public domain.
5. Open `https://YOUR-RAILWAY-DOMAIN/health` to confirm service health, then `https://YOUR-RAILWAY-DOMAIN/dashboard` for the decision board.

No Railway volume is required for initial deployment. The default SQLite path is temporary and quote history and alert cooldown records may be lost after restart/redeployment. For persistence, attach a volume mounted at `/data` and set `DATABASE_PATH=/data/market_intelligence.db`.

## Environment variables

| Variable | Purpose |
|---|---|
| `TWELVEDATA_API_KEY` | Twelve Data API key |
| `TELEGRAM_BOT_TOKEN` | Telegram bot token |
| `TELEGRAM_CHAT_ID` | Destination chat or channel ID |
| `API_ACCESS_TOKEN` | Protects the manual scan endpoint |
| `MARKET_SCOPE` | Research market scope; initially `US` |
| `WATCHLIST` | Comma-separated provider-supported symbols; initial pilot `AAPL,MSFT,NVDA` |
| `STRATEGY_MODES` | Strategy families to research: momentum, breakout, reversal, mean reversion |
| `RESEARCH_EVIDENCE` | Evidence classes: white papers, academic studies and market data |
| `SCAN_INTERVAL_SECONDS` | Poll interval; minimum 60 seconds |
| `ALERT_THRESHOLD_PERCENT` | Absolute percentage move that triggers an alert |
| `ALERT_COOLDOWN_MINUTES` | Per-symbol alert cooldown |
| `DATABASE_PATH` | SQLite file path |

Never put real credentials in GitHub source files, issue comments, screenshots or logs. Keep actual secrets in Railway Variables.

## API

- `GET /health` — service status and trading-disabled flag.
- `GET /watchlist` — configured symbols.
- `GET /quotes/latest` — latest stored quote per symbol.
- `GET /decisions` — structured decision assessments.
- `GET /dashboard` — browser dashboard.
- `POST /scan/now` — immediate scan with `Authorization: Bearer <API_ACCESS_TOKEN>`.

The first scheduled scan occurs after the configured interval. Manual scan requests can be used for a controlled initial check.

## Operating principles

1. Timestamp observations and preserve provider/source timestamps.
2. Confirm each symbol is valid for the configured provider.
3. Respect provider quotas, exchange entitlements and data licensing terms.
4. Treat provider data as an input, not a guaranteed executable price.
5. Never fabricate quotes, indicators, catalysts or risk inputs.
6. Keep broker integration and order execution disabled until separately designed, authorised, tested and reviewed.
7. Intraday trading can result in rapid losses. This project is not investment advice and does not guarantee accuracy or returns.
