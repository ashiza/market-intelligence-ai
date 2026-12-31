---
name: trade-setup-review
description: Integrate market context, verified catalysts, technical evidence and risk review into a conditional intraday setup assessment.
---

# Trade setup review

## Objective
Synthesize available research into a disciplined, conditional assessment. The result is not an instruction to buy or sell.

## Required evidence
- Global or regional market context with timestamp.
- Instrument identity, exchange, currency and live/delayed data status.
- Technical analysis on a stated timeframe.
- Verified catalyst or an explicit statement that no catalyst is identified.
- Liquidity and execution considerations.
- Completed risk review with explicit assumptions.

## Workflow
1. Confirm all evidence refers to the same instrument and relevant time window.
2. Summarise market regime and session context.
3. State the catalyst and its verification status.
4. Assess technical alignment, including conflicting signals.
5. Check liquidity, spread, volatility, scheduled events and likely execution constraints.
6. Review risk assessment and whether the invalidation logic is coherent.
7. Identify confirmation conditions, invalidation conditions and what would make the thesis stale.
8. Assign one status:
   - **watch** — evidence is developing; no actionable setup is established.
   - **conditional** — evidence is aligned but specified confirmation is still required.
   - **not supported** — material evidence conflicts with the thesis or risk is unacceptable.
   - **insufficient evidence** — key data or risk inputs are missing.
9. State confidence and the most important uncertainty.

## Output
- Status and timestamp.
- Instrument / exchange / timeframe.
- Market context and catalyst.
- Technical evidence and counter-evidence.
- Conditional thesis and confirmation criteria.
- Invalidation and stale-thesis conditions.
- Risk-review result.
- Confidence, data gaps and next review trigger.

## Guardrails
Do not use certainty language, promise returns or issue unconditional entry/exit commands. A favourable technical pattern cannot override missing risk inputs. Never place or imply placement of an order.
