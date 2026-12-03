# Project State — مهندس يحيى للتداول

Last reconciled: 2026-12-04  
Repository: `karimcommand-commits/mohandes-yahya-trading`  
Default branch: `main`  
Governance branch: `foundation/governance-baseline-20261204`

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
- A dedicated governance branch was created from `main`: `foundation/governance-baseline-20261204`.
- The root contains existing project material including `README.md`, `docs/`, `ops/`, `research/`, `tests/`, and `yatl/`.
- Existing canonical documents include `docs/MASTER-PLAN.md`, `docs/STATUS.md`, `docs/P10-OPERATIONS.md`, and `docs/P10-MONITORING.md`.
- No application source code, strategy, runtime configuration, credentials, or deployment files were changed as part of this governance baseline.

## Historical project claims — not revalidated in this session
The README and master plan describe P0–P10 engineering/operations acceptance, forward evidence collection, and P11 locked. They include historical test totals, CI runs, and VPS observations dated in 2026-09/10. These claims were read as repository documentation only; this session did not rerun tests, inspect current CI runs, connect to the VPS, inspect current collector data, or verify Telegram delivery.
The README and `docs/STATUS.md` contain historical sections with different dates and phase positions. Treat the latest dated, evidence-backed record as historical context, not as proof of present runtime health. Reconcile contradictions before changing phase status.

## Current verification matrix
| Area | State on 2026-12-04 |
|---|---|
| GitHub repository access | Push access confirmed by repository metadata; branch creation succeeded |
| Current main SHA | `026489f5ae1790d6661ab302c77aa8308422e34b` |
| Full test suite | NOT CHECKED in this session |
| Current CI status | NOT CHECKED in this session |
| VPS / systemd services | NOT CHECKED in this session |
| Forward-data freshness and quality | NOT CHECKED in this session |
| Dashboard / Telegram live delivery | NOT CHECKED in this session |
| Strategy profitability / economic acceptance | NOT ESTABLISHED by this session |
| P11 / live trading | LOCKED; no authorization |

## Working rules
Follow `/AGENTS.md`. Keep existing phase plans and operational runbooks as the detailed references. Update this file only when the verified current state changes; append material events to `WORK-LOG.md`.

## Next safe actions
1. Review this governance branch diff and confirm the three governance documents are accurate.
2. Reconcile the latest status chronology across README, MASTER-PLAN, and STATUS without deleting historical evidence.
3. If operational status is needed, inspect current CI and obtain fresh VPS/forward-data evidence through authorized read-only procedures.
4. Keep P11 locked unless its documented gates are met and a separate explicit authorization is given.

## Handoff
This baseline is documentation-only. Branch created from the recorded `main` SHA. No tests, deployments, runtime jobs, merges, or destructive file operations were performed.
