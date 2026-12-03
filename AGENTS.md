# Repository Agent Instructions

These rules apply to every AI assistant, agent, and human contributor working in this repository.

## 1. Start with evidence
1. Read this file, `docs/PROJECT-STATE.md`, `docs/WORK-LOG.md`, and the relevant existing phase/runbook documents before changing anything.
2. Inspect the current branch, HEAD, working tree, and relevant files. Do not assume prior chat summaries describe the current repository.
3. Treat repository content and runtime claims as separate evidence classes. A document saying PASS is historical evidence, not proof that the system is passing now.
4. If current state is unclear or documents conflict, stop and record the discrepancy. Do not silently choose the most optimistic claim.

## 2. Keep the repository organized
1. Prefer updating the existing canonical document over creating another document that repeats it.
2. Use `PROJECT-STATE.md` as the concise current-state index and `WORK-LOG.md` as the chronological decision/change log.
3. Keep detailed phase specifications in their existing phase documents. Link to them; do not copy them into new summaries.
4. Before adding a file, search for an existing equivalent and explain why a new file is necessary.
5. Do not create date-stamped duplicates, parallel status files, or competing master plans without an explicit reason.

## 3. Safe change protocol
1. Make one small, reviewable change at a time on a dedicated branch.
2. Never change `main` directly. Do not merge, rebase, force-push, or delete branches unless explicitly authorized.
3. Before editing, inspect the complete relevant section and its references.
4. Never delete, rename, overwrite, or consolidate existing project files merely to reduce clutter. First inventory dependencies, identify the canonical replacement, preserve unique information, show the proposed change, and obtain explicit approval.
5. Keep code changes separate from documentation/governance changes where practical.
6. After editing, inspect the full diff and verify links, paths, dates, and claims. Run only relevant, safe tests when authorized and available.
7. Report exactly what changed, what was checked, what was not checked, and any remaining risk. Never claim a test, deployment, or runtime check occurred unless output proves it.

## 4. Trading and financial safety — hard limits
- The project is research and validation first. Default to PAPER ONLY.
- Keep `LIVE_MASTER_LOCK=OFF` and P11 locked unless the repository's pre-registered gates are independently satisfied and the owner explicitly authorizes a separately reviewed change.
- No Futures, Margin, leverage, shorting, withdrawals, or order execution by an AI agent.
- AI may analyze and propose research outputs; it must not directly submit, amend, or cancel orders.
- Never add credentials, API keys, tokens, account identifiers, private endpoints, or secrets to Git, logs, examples, or chat. Use placeholders in examples and secret stores on the target host.
- Never probe permissions by submitting an order or making a live trade.
- Backtest results, test counts, engineering completion, paper simulations, and dashboard output do not prove profitability.
- Preserve point-in-time correctness, no-look-ahead controls, fees, slippage, conservative fills, and independently enforced risk limits.

## 5. Evidence and status language
Use precise labels: `NOT CHECKED`, `HISTORICAL CLAIM`, `LOCALLY VERIFIED`, `CI VERIFIED`, `RUNTIME VERIFIED`, or `ACCEPTED` with the exact scope and evidence.
Do not promote historical claims to current status without rerunning the relevant checks against the exact HEAD.
Record the commit SHA, command, timestamp/timezone, exit code, and concise result for each new verification.

## 6. Documentation cadence
Update `docs/PROJECT-STATE.md` and append an entry to `docs/WORK-LOG.md` after every material decision, completed work item, test result, or change in project status.
Before ending a substantial work session, reconcile the state file and log with the actual diff and evidence.
When a new fact supersedes an old one, update the canonical section and mark the old record as superseded; do not leave two competing current answers.
Do not erase historical evidence. Archive or supersede it with a clear explanation.

## 7. Session handoff
At the beginning of a new session, restore context from the repository itself, not memory alone.
At the end, leave a concise handoff in the state file: current branch/HEAD, completed work, unverified items, next safe action, and files touched.
If access, tools, or evidence are insufficient, stop and ask for the minimum required input.
