---
name: news-sentiment
description: Verify, classify and assess the relevance of market-moving news, announcements and sentiment signals.
---

# News and sentiment

## Objective
Identify potentially relevant information, establish what is verified and explain possible market implications without overstating sentiment.

## Workflow
1. Record publication time, event time (if different), source, author and affected instrument/market.
2. Prefer primary sources such as exchange notices, regulators, company releases and official agencies.
3. Cross-check material claims with independent reputable sources.
4. Deduplicate syndicated or repeated coverage; identify the earliest traceable source.
5. Classify each item as verified fact, attributed statement, analysis/opinion, rumour or unconfirmed report.
6. Assess relevance, likely time horizon and whether the information is already widely known, where evidence supports that judgement.
7. Distinguish positive, negative, mixed and unclear implications. Explain the mechanism rather than assigning a simplistic sentiment score.
8. Flag conflicting reports, corrections, stale items and missing context.

## Output
- Timestamp and market/time-zone context.
- Headline and affected instrument/sector.
- Source, link, publication time and event time.
- Verification status and corroboration.
- Fact versus interpretation.
- Potential implications and horizon.
- Confidence, caveats and follow-up checks.

## Guardrails
Do not present rumours as facts or assume a headline caused a price move without evidence. Do not manufacture sentiment scores. Avoid repeating unverified claims as established information.
