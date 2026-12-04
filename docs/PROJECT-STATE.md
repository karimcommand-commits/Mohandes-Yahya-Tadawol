# Project State — مهندس يحيى للتداول

Last reconciled: 2026-12-04  
Repository: `karimcommand-commits/mohandes-yahya-trading`  
Default branch: `main`  
Governance baseline: `foundation/governance-baseline-20261204`  
Current research branch: `research/price-action-foundations-20261204`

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
- The repository is owned by `karimcommand-commits`; GitHub metadata reports push/admin permission for the connected account.
- `main` pointed to `026489f5ae1790d6661ab302c77aa8308422e34b` when checked.
- Governance baseline branch: `foundation/governance-baseline-20261204`, created from `main`.
- Current Price Action research branch: `research/price-action-foundations-20261204`, created from the governance baseline.
- Existing canonical project documents include `docs/MASTER-PLAN.md`, `docs/STATUS.md`, `docs/P10-OPERATIONS.md`, and `docs/P10-MONITORING.md`.
- No application source code, runtime configuration, credentials, or deployment files were changed in this research session.

## Research tracks
- **ExpertOption MA(14):** separate unvalidated hypothesis documented on `research/video-ma14-expertoption-20261204`; not a YATL Spot strategy.
- **Price Action foundations:** current branch `research/price-action-foundations-20261204`; the supplied course transcript's recoverable concepts on reversal evidence, market memory, support/resistance, and horizontal lines are recorded in `docs/research/PRICE-ACTION-TREND-REVERSAL-MARKET-MEMORY.md`.
- The Price Action transcript is auto-generated and materially corrupted/truncated. The source video URL/title/creator were not supplied. Ambiguous details are explicitly marked uncertain; no missing text was reconstructed.
- These tracks remain isolated research notes, not approved or profitable strategies.

## Historical project claims — not revalidated in this session
The README and master plan describe P0–P10 engineering/operations acceptance, forward evidence collection, and P11 locked. They include historical test totals, CI runs, and VPS observations dated in 2026-09/10. These claims were read as repository documentation only; this session did not rerun tests, inspect current CI runs, connect to the VPS, inspect current collector data, or verify Telegram delivery.
The README and `docs/STATUS.md` contain historical sections with different dates and phase positions. Treat the latest dated, evidence-backed record as historical context, not as proof of present runtime health. Reconcile contradictions before changing phase status.

## Current verification matrix
| Area | State on 2026-12-04 |
|---|---|
| GitHub repository access | Branch creation and documentation writes succeeded |
| Current main SHA | `026489f5ae1790d6661ab302c77aa8308422e34b` at last recorded check |
| Full test suite | NOT CHECKED in this session |
| Current CI status | NOT CHECKED in this session |
| VPS / systemd services | NOT CHECKED in this session |
| Forward-data freshness and quality | NOT CHECKED in this session |
| Dashboard / Telegram live delivery | NOT CHECKED in this session |
| Price Action rules / strategy performance | NOT TESTED; NOT ESTABLISHED |
| Strategy profitability / economic acceptance | NOT ESTABLISHED |
| P11 / live trading | LOCKED; no authorization |

## Working rules
Follow `/AGENTS.md`. Keep existing phase plans and operational runbooks as the detailed references. Update this file only when the verified current state changes; append material events to `WORK-LOG.md`.

## Next safe actions
1. Continue collecting the remaining course transcript and source metadata, if available.
2. Clarify damaged transcript passages before formalizing any ambiguous rule.
3. Keep Price Action and ExpertOption MA(14) research tracks separate.
4. Do not promote either research note into an active strategy without a separate formal specification and validation.
5. Keep P11 locked unless its documented gates are met and a separate explicit authorization is given.

## Handoff
Documentation-only research capture on `research/price-action-foundations-20261204`. Added one Price Action research note and reconciled this state/log. No tests, backtests, runtime jobs, deployments, merges, or trading actions were performed. Next safe action: receive the next transcript segment or source video details; do not infer the missing ending.
