# Market Intelligence AI — US Intraday Implementation Plan

## Approved research configuration

- **Market scope:** United States.
- **Initial venues:** NYSE and NASDAQ-listed instruments, subject to provider symbol and entitlement checks.
- **Initial pilot watchlist:** AAPL, MSFT and NVDA. Keep this deliberately small until Twelve Data plan limits, intraday history access and data quality are confirmed. Add liquid benchmark ETFs such as SPY and QQQ only after those checks.
- **Horizon:** Intraday; use explicit regular-session and pre/post-market labels.
- **Strategy families:** momentum, breakout, reversal and mean reversion. Do not assume one family is always preferred.
- **Research evidence:** white papers, peer-reviewed/academic studies, and timestamped market observations. Treat published claims as hypotheses, record their methodology and limitations, and independently test them.
- **Decision states:** TRADE, NO TRADE and INSUFFICIENT DATA. Missing, stale, contradictory or unlicensed data must fail closed.
- **Execution:** no broker connection or live order placement. Validate with historical tests and paper trading first.

## Architecture and work stages

### Stage 1 — Market universe and data entitlement
1. Maintain a US-only instrument registry with ticker, exchange, currency, asset type, provider symbol and active status.
2. Validate symbols against the data provider; do not infer exchange listing from ticker alone.
3. Check whether the Twelve Data account supports US intraday OHLCV, required intervals, volume, exchange coverage and request frequency.
4. Record source timestamp, retrieval timestamp, interval, session, currency and adjustment status.
5. Keep the initial three-symbol watchlist until quota and coverage are verified.

### Stage 2 — Intraday data and market context
1. Add timestamped OHLCV candles at selected intraday intervals.
2. Handle regular, pre-market and after-hours sessions separately.
3. Detect missing candles, stale observations, market holidays and daylight-saving changes.
4. Add benchmark context using a small set of US market ETFs/indices where data entitlements permit.
5. Do not use a quote endpoint as a substitute for historical candles or volume.

### Stage 3 — Strategy research and implementation
Implement each family as a separately versioned strategy module:
- Momentum: trend persistence and relative strength.
- Breakout: range/level break with volume and confirmation filters.
- Reversal: exhaustion or failed-extension evidence with confirmation.
- Mean reversion: statistically defined deviation from a reference, with regime filters.

For every strategy, document source hypotheses, exact parameters, timeframe, entry confirmation, invalidation, exit logic, costs and failure conditions. Avoid parameter tuning on the test set.

### Stage 4 — Research evidence register
For each white paper or academic study record:
- title, authors, publication date, source URL and access date;
- instruments, market, sample period and timeframe;
- strategy hypothesis, indicators and parameter definitions;
- transaction-cost, spread, slippage and survivorship-bias treatment;
- sample size, out-of-sample design and limitations;
- claims reproduced in our own tests and claims not reproduced.

A paper is not a trading signal. Require independent replication on appropriately adjusted historical data, out-of-sample testing and paper-trading observation before a strategy can qualify.

### Stage 5 — Validation and risk gates
1. Use chronological train/validation/test splits or walk-forward testing.
2. Include realistic commissions, spread, slippage, market impact and trading-session constraints.
3. Track expectancy, win/loss distribution, drawdown, profit factor, exposure and trade frequency.
4. Check robustness across symbols and market regimes; guard against look-ahead, survivorship and overfitting.
5. Require explicit account equity, risk budget, position exposure, instrument multiplier and currency conversion basis before sizing.
6. Reject setups when any mandatory data or risk input is missing or inconsistent.

### Stage 6 — Decision board
Display per instrument:
- decision and strategy family;
- current price, source timestamp and data freshness;
- timeframe, market session and regime;
- evidence for and against the setup;
- confirmation and invalidation conditions;
- estimated spread/cost assumptions and risk checks;
- strategy version, confidence calibration and missing inputs.

TRADE means the configured research and risk gates passed; it is not an order instruction or assurance of profit. Otherwise show NO TRADE or INSUFFICIENT DATA with reasons.

### Stage 7 — Paper trading and controlled expansion
Run paper trading without broker orders, compare expected and observed fills, review results and monitor data outages. Expand to additional US instruments only after data coverage, quota, robustness and operational monitoring pass documented acceptance checks. Consider other geographies only as a separate later phase.

## Immediate next engineering tasks
1. Confirm Twelve Data US intraday candle endpoint availability, plan quotas and symbol entitlements.
2. Implement the US instrument registry and configurable strategy/research metadata.
3. Add intraday OHLCV retrieval and quality checks.
4. Implement indicator calculations and separate strategy evaluators.
5. Add evidence register and risk inputs before enabling any TRADE status.
6. Add tests for session boundaries, stale/missing candles, contradictory evidence and risk-gate failures.

## Current limitations
The running service currently polls quote data and sends threshold alerts. Its quote-only decision assessment must remain NO TRADE / INSUFFICIENT DATA. Strategy modules, research ingestion, candle history, backtesting, paper-trading reconciliation and broker execution are not yet implemented.