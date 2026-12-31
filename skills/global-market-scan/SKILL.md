---
name: global-market-scan
description: Build a time-stamped overview of global equity markets, trading sessions, macro drivers and potential watchlist catalysts.
---

# Global market scan

## Objective
Produce a concise, evidence-led snapshot of global equity markets and identify areas that merit further research. Do not turn a market scan into an instruction to trade.

## Required context
- Scan timestamp and reference time zone.
- Requested coverage (global by default) and relevant exchanges.
- Intended horizon (intraday by default).
- Available data sources and their last-update times.

If live data is unavailable, label the scan as delayed or illustrative and do not present stale values as current.

## Workflow
1. Establish which major exchange sessions are open, closed or approaching, using local exchange time and the scan timestamp.
2. Review broad equity benchmarks by region. Record index level and percentage change only when a reliable timestamped source is available.
3. Review relevant cross-asset context: rates, currencies, commodities, volatility and major economic releases. Explain only plausible relationships; do not claim causation without evidence.
4. Identify scheduled catalysts: central-bank decisions, economic releases, earnings, corporate actions and exchange announcements.
5. Verify material headlines with primary sources where possible. Cross-check important claims independently.
6. Note unusual moves only when supported by comparable price/volume data and a defined reference period.
7. Build a watchlist with instrument, exchange, catalyst, evidence, timeframe and reason for monitoring.
8. State what is unknown, delayed, conflicting or unavailable.

## Output
- **As of:** timestamp, time zone and data freshness.
- **Session map:** region/exchange and session status.
- **Market snapshot:** benchmark, move, currency, source and timestamp.
- **Drivers and catalysts:** verified facts separated from interpretation.
- **Watchlist:** instrument, catalyst, evidence, timeframe and monitoring condition.
- **Risks / data gaps:** missing or conflicting inputs.
- **Next checks:** what evidence would change the assessment.

## Guardrails
Never invent live prices, session status, economic data or market headlines. Do not infer a trade from a single index move. Avoid false precision and disclose when sources use different closing times or currencies.
