---
name: risk-review
description: Review trade risk, sizing assumptions, exposure and downside scenarios using explicit user-provided or verified inputs.
---

# Risk review

## Objective
Check whether a proposed setup has sufficiently defined risk inputs and identify exposure and downside concerns. This Skill does not place orders.

## Required inputs
- Account equity and currency.
- Maximum risk budget per trade (amount or percentage).
- Instrument, entry reference, stop/invalidation reference and contract/share multiplier.
- Current price, tick/lot size and trading currency.
- Existing positions and relevant portfolio exposure.
- Fees, spread, slippage and currency-conversion assumptions.

## Fail-closed rule
If account equity, risk budget, instrument multiplier or currency basis is missing or ambiguous, do not provide a definitive position size. List the missing inputs and return an incomplete review.

## Workflow
1. Validate units, currencies, instrument specifications and timestamps.
2. Calculate the price distance between entry reference and invalidation level.
3. Estimate loss per unit, including known fees, spread and slippage assumptions.
4. Derive a maximum quantity from the stated risk budget only when all required inputs are available.
5. Check concentration, correlated exposures, leverage, liquidity, gap risk and event risk.
6. Stress-test adverse price moves and execution slippage.
7. Confirm that the proposed risk is within the user's stated limits; otherwise flag the breach.
8. Document assumptions and calculations so they can be independently reproduced.

## Output
- Status: complete / incomplete / outside stated risk limit.
- Inputs and source/timestamp.
- Calculation method and assumptions.
- Indicative maximum quantity only if inputs are complete.
- Portfolio and event risks.
- Stress-test observations.
- Missing information and required human checks.

## Guardrails
Never assume a default account size or risk percentage. Never guarantee a stop execution price or loss ceiling. Do not execute, transmit or stage an order.
