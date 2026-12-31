# Market Intelligence AI

A modular, evidence-led research framework for global equity-market monitoring and intraday trade-setup assessment.

## Purpose

The project organises market research into reusable Skills. It is designed to help an analyst move from a broad market scan to instrument-level research, news verification, risk review and post-trade learning.

**Current scope:** research and decision support. These files do not themselves connect to live market feeds, run continuously, send Telegram alerts, connect to a broker, backtest strategies or place trades. Those capabilities require separately implemented and tested services.

## Skills

- [Global market scan](skills/global-market-scan/SKILL.md) — session context, macro drivers and watchlists.
- [Technical analysis](skills/technical-analysis/SKILL.md) — price structure, trend, momentum and scenarios.
- [Fundamental research](skills/fundamental-research/SKILL.md) — company filings, financial quality and valuation context.
- [News and sentiment](skills/news-sentiment/SKILL.md) — catalyst verification and source-quality assessment.
- [Risk review](skills/risk-review/SKILL.md) — position-sizing inputs, exposure and downside scenarios.
- [Trade setup review](skills/trade-setup-review/SKILL.md) — conditional synthesis of evidence into a setup assessment.
- [Performance review](skills/performance-review/SKILL.md) — trade-log analysis and process improvement.

## Operating principles

1. Time-stamp every market observation and state the relevant exchange session and time zone.
2. Identify the instrument, ticker, exchange, currency and data interval.
3. Prefer primary sources: exchange notices, regulatory filings, company disclosures and official economic releases.
4. Separate verified facts, estimates, interpretations and unverified reports.
5. State data freshness, missing inputs and material uncertainty.
6. Do not fabricate prices, volume, indicators, news, filings or backtest results.
7. Treat risk review as a gate, not a formality. If required inputs are missing, return an incomplete assessment.
8. Do not execute orders or imply that a trade has been placed.

## Suggested research flow

1. Run a global market scan.
2. Identify instruments and catalysts for further research.
3. Verify relevant news and company information.
4. Assess technical structure on the intended timeframe.
5. Complete the risk review with explicit account and instrument inputs.
6. Produce a conditional trade-setup review.
7. Record outcomes and conduct periodic performance reviews.

## Implementation roadmap

The Skills are the research layer only. A production deployment still needs licensed or otherwise authorised market-data providers, ingestion and normalisation, persistent storage, scheduling/orchestration, monitoring, alert delivery, security and secrets management, testing, and (only if separately approved) broker integration. Validate each component independently before enabling live use.

## Safety and limitations

This project is not investment advice and does not guarantee accuracy or returns. Intraday trading can result in rapid losses. Use current, independently verified data and human oversight. Never expose API keys, broker credentials, account identifiers or other secrets in repository files or logs.
