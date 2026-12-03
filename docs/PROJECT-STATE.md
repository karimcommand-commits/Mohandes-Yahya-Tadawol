# Project State — مهندس يحيى للتداول

Last reconciled: 2026-12-04  
Repository: `karimcommand-commits/mohandes-yahya-trading`  
Default branch: `main`  
Governance baseline: `foundation/governance-baseline-20261204`  
Current research branch: `research/video-ma14-expertoption-20261204`

## Purpose and scope
Yahya AI Trading Lab (YATL) is a research, backtesting, risk-control, paper-validation, and monitoring project. Its documented initial market scope is Crypto Spot, BTCUSDT and ETHUSDT. The project is not authorized for live trading.

## Non-negotiable safety state
- PAPER ONLY.
- `LIVE_MASTER_LOCK=OFF`.
- P11 remains LOCKED.
- No Futures, Margin, leverage, shorting, withdrawals, or AI-direct order execution.
- AI analysis is advisory/research-only; risk controls remain independent and fail-closed.
- Never commit credentials, tokens, API keys, account identifiers, or secrets.

## Repository facts verified on 2026-12-04
- The repository is owned by `karimcommand-commits`; the connected account successfully created branches and documentation commits.
- `main` pointed to `026489f5ae1790d6661ab302c77aa8308422e34b` when checked.
- Governance branch: `foundation/governance-baseline-20261204`, created from `main`.
- Research branch: `research/video-ma14-expertoption-20261204`, created from the governance branch.
- Existing canonical documents include `docs/MASTER-PLAN.md`, `docs/STATUS.md`, `docs/P10-OPERATIONS.md`, and `docs/P10-MONITORING.md`.
- The video hypothesis note is `docs/research/VIDEO-EXPERTOPTION-MA14-HYPOTHESIS.md`.
- This research update changed documentation only; no application source, strategy implementation, runtime configuration, credentials, or deployment files were changed.

## New research intake — 2026-12-04
- Source: user-provided transcript of the YouTube video https://youtu.be/nM1b4qv0Wcw.
- Extracted idea: moving-average period 14 (yellow line); above-line UP bias, below-line DOWN bias; wait for a fresh move near the line; examples of 30-second/one-minute expiry.
- Source does not specify enough to reproduce the method: SMA/EMA, timeframe, applied price, exact trigger, and settlement details remain unresolved.
- The creator's claim of growing approximately $9 to $118 is unverified and is not accepted as performance evidence.
- **Classification: UNVALIDATED HYPOTHESIS — RESEARCH ONLY.**
- **Compatibility warning:** video concerns short-duration ExpertOption Up/Down contracts, not YATL's documented Crypto Spot BTCUSDT/ETHUSDT scope. Do not merge this idea into the production Spot strategy or map DOWN to shorting.
- No ExpertOption access, funding, deposits, withdrawals, platform integration, backtest, paper run, or trade was performed or authorized.

## Historical project claims — not revalidated in this session
The README and master plan describe P0–P10 engineering/operations acceptance, forward evidence collection, and P11 locked. They include historical test totals, CI runs, and VPS observations dated in 2026-09/10. These claims were read as repository documentation only; this session did not rerun tests, inspect current CI runs, connect to the VPS, inspect current collector data, or verify Telegram delivery.
The README and `docs/STATUS.md` contain historical sections with different dates and phase positions. Treat the latest dated, evidence-backed record as historical context, not as proof of present runtime health. Reconcile contradictions before changing phase status.

## Current verification matrix
| Area | State on 2026-12-04 |
|---|---|
| GitHub documentation write access | LOCALLY/REMOTE VERIFIED by successful branch and file commits |
| Current main SHA | `026489f5ae1790d6661ab302c77aa8308422e34b` at time of baseline check |
| Full test suite | NOT CHECKED in this session |
| Current CI status | NOT CHECKED in this session |
| VPS / systemd services | NOT CHECKED in this session |
| Forward-data freshness and quality | NOT CHECKED in this session |
| Dashboard / Telegram live delivery | NOT CHECKED in this session |
| MA(14) video hypothesis profitability | NOT TESTED; NOT ESTABLISHED |
| Strategy profitability / economic acceptance | NOT ESTABLISHED by this session |
| P11 / live trading | LOCKED; no authorization |

## Working rules
Follow `/AGENTS.md`. Keep existing phase plans and operational runbooks as the detailed references. Update this file only when the verified current state changes; append material events to `WORK-LOG.md`.

## Next safe actions
1. Review the MA(14) source-derived hypothesis and resolve missing specifications without guessing.
2. Determine whether the source product/data can be researched independently; do not assume Binance Spot data reproduces ExpertOption contracts.
3. Keep the idea isolated from production Spot strategy, P10, and P11 unless a separately reviewed compatibility decision is made.
4. Keep P11 locked unless its documented gates are met and a separate explicit authorization is given.

## Handoff
Current branch: `research/video-ma14-expertoption-20261204`. Added one source-derived research note and updated this state index and work log. No tests, backtests, paper executions, deployments, runtime jobs, merges, or live actions were performed. Next safe step: independent source/specification review only.
