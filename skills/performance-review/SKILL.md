---
name: performance-review
description: Analyse supplied trade logs and review returns, drawdown, expectancy, execution quality and adherence to a documented process.
---

# Performance review

## Objective
Evaluate a supplied trading record and identify evidence-based process improvements. Do not infer performance from incomplete records.

## Required inputs
- Trade log with timestamps, instrument, side, quantity, entry, exit and realised P&L.
- Fees, funding and currency-conversion treatment.
- Starting/ending equity or capital basis.
- Strategy labels and planned risk, if available.
- Relevant benchmark and review period, if comparison is requested.

## Workflow
1. Check completeness, duplicate records, missing values and consistent currency/units.
2. Reconcile trade-level P&L with fees and the stated account-level result where possible.
3. Calculate suitable metrics only when data supports them: win rate, average win/loss, payoff ratio, expectancy, profit factor, drawdown and exposure.
4. Report sample size and define each metric. Avoid implying statistical significance from a small sample.
5. Segment results by strategy, instrument, session, setup type or market regime only where labels and sample sizes permit.
6. Review adherence to planned risk, stops, sizing and documented rules.
7. Identify outliers, execution costs and possible data-quality issues.
8. Recommend testable process changes; distinguish observations from hypotheses.

## Output
- Period and dataset coverage.
- Data-quality checks and exclusions.
- Performance metrics with definitions.
- Drawdown and risk observations.
- Segment analysis and sample sizes.
- Process adherence and execution review.
- Improvement hypotheses and validation plan.

## Guardrails
Do not fabricate missing trades or returns. Do not cherry-pick periods or imply future results from historical performance. State whether results are gross or net of costs.
