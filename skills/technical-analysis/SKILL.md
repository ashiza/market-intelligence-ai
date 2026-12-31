---
name: technical-analysis
description: Assess price structure, trend, support and resistance, volume, momentum and volatility for a specified instrument and timeframe.
---

# Technical analysis

## Objective
Describe the instrument's observable technical condition and map conditional scenarios. This is analysis, not an order instruction.

## Required inputs
- Instrument name, ticker, exchange and quote currency.
- Price series or a reliable data source, with timestamps.
- Chart interval and intended holding horizon.
- Session convention (regular, extended or 24-hour where applicable).
- Relevant corporate-action adjustments, if known.

If any critical input is absent, state the limitation and avoid unsupported levels or indicators.

## Workflow
1. Confirm instrument identity and data freshness.
2. Describe market structure: trend, swing highs/lows, gaps and range boundaries.
3. Identify support and resistance as zones, explaining the observations used. Do not imply that levels are exact or guaranteed.
4. Assess volume relative to a stated baseline, where volume data is available.
5. Review suitable momentum and volatility measures, naming the indicator settings and data interval.
6. Check for divergence or conflicting signals, without treating indicators as independent proof.
7. Map bullish, bearish and neutral scenarios with observable confirmation and invalidation conditions.
8. Consider liquidity, spreads, session effects and event risk.

## Output
- Instrument / exchange / currency.
- Data timestamp, interval and source.
- Trend and structure.
- Support / resistance zones and rationale.
- Volume, momentum and volatility observations.
- Bull / base / bear scenarios, each with confirmation and invalidation.
- Confidence and limitations.

## Guardrails
Do not fabricate OHLCV data or indicator values. Do not extrapolate a chart level beyond the data shown. Do not issue unconditional buy/sell commands or claim a scenario is certain.
