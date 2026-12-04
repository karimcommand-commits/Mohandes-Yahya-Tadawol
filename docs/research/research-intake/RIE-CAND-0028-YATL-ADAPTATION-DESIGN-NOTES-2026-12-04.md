# RIE-CAND-0028 — YATL Adaptation Design Notes

Date: 2026-12-04
Status: **WORKING DESIGN NOTE — NOT FROZEN — NO PERFORMANCE AUTHORIZATION**
Work mode: `CHAT_DIRECTOR`
Candidate: `RIE-CAND-0028`

## 1. Purpose

Preserve the newly identified design decisions and repository consistency issue before the next research step. This note supplements, and does not silently amend, the existing source-method assessment. It is not a preregistration and authorizes no model fitting against YATL outcomes.

## 2. Queue-priority inconsistency found during repository review

The current repository contains conflicting statements:

- `RIE-005-GEN2-REPRODUCTION-QUEUE.md` still lists 0027 in Queue A ahead of 0028 in Queue B.
- `RIE-005-GEN2-METHOD-EXTRACTION-STATUS.md` records 0027 as **CANONICAL COMPLETE / 0 PROPOSALS**, records 0028 as the next method assessment, and its 2026-12-04 closeout authorizes bounded 0028 adaptation design as the next RIE action.
- `docs/research/alpha-factory/EXECUTION-BOARD.md` also identifies 0028 as the current package.

The older queue-consequence paragraph in the status file says 0027 becomes next eligible after its source blocker is resolved. That statement is stale relative to the later canonical GEN2-003 closeout: 0027 has already been executed once and closed with zero proposals; no same-evidence rescue is allowed.

**Working interpretation:** 0027 is closed and must not be re-queued on the spent evidence. 0028 is the next authorized RIE design task, consistent with the latest status closeout and execution board. This interpretation must be reconciled explicitly in the authoritative queue/status documents before any future Development authorization. This note does not edit those existing files.

## 3. HMM design decision that must remain open

The source paper's described model uses zero-mean Gaussian emissions with state-specific covariance structures. The candidate hypothesis and some existing YATL registry language use bull/stable/bear terminology.

These are not automatically equivalent:

- A zero-mean, covariance-only HMM can describe volatility/correlation or risk regimes, but does not inherently identify directional bull versus bear states.
- Adding state-specific means may support directional state interpretation, but is a material YATL adaptation beyond the source-faithful covariance-only specification.

**Decision not frozen:** compare and explicitly choose between:
1. source-faithful zero-mean covariance-only model, with states interpreted as risk/correlation regimes; or
2. an explicitly labelled YATL adaptation with state-specific means and covariance, with additional complexity and validation burden.

Do not label covariance-only states Bull/Stable/Bear without a defensible training-only mapping and evidence that the states actually separate direction.

## 4. Other unresolved design dimensions

The following remain open and must be fixed in a bounded design packet before preregistration:

- observation universe: source-faithful daily BTC, YATL BTC-only, or joint BTC/ETH;
- sampling interval and venue/data-source scope;
- observation vector and treatment of return, volatility, and cross-asset dependence;
- fit window, warm-up, and refit cadence;
- state-count policy and total model-selection/restart budget;
- covariance form and numerical regularization;
- deterministic initialization, seed derivation, convergence tolerance, and iteration cap;
- training-only state canonicalization and weak-separation/tie handling;
- filtered probabilities only, with prefix-invariance test; smoothed probabilities prohibited for decision-time use;
- UNKNOWN behavior for missing data, degenerate states, and failed fits;
- diagnostic-only versus any later eligibility-gate role;
- if later used for eligibility: probability thresholds, hysteresis, exposure bounds, and opportunity-preservation gates;
- state stability, false activation/deactivation, recognition lag, missed opportunity, loss-before-shutdown, re-entry lag, and false re-entry metrics;
- exact likelihood-ratio null/alternative and calibration assumptions for any state-count test.

## 5. Safety and evidence boundary

Until a separate design is accepted and preregistered:

- no Development or performance run;
- no parameter tuning against candidate outcomes;
- no Fresh OOS, 2025-2026 Audit Holdout, or recent-reserve access;
- no P10 read/write;
- P11 remains locked;
- no runtime, exchange account, API, or execution-permission changes;
- PAPER / RESEARCH ONLY remains in force; no live trading authorization.

A regime detector's classification or forecast quality is not, by itself, evidence of net trading edge.

## 6. Next allowed action

Complete the bounded 0028 YATL adaptation design in `CHAT_DIRECTOR`, first resolving the model-meaning choice in Section 3 and documenting the queue-priority reconciliation. Keep the design explicitly **NOT FROZEN** until all required choices and tests are specified.

## 7. Repository review references

- `docs/research/research-intake/RIE-005-GEN2-REPRODUCTION-QUEUE.md`
- `docs/research/research-intake/RIE-005-GEN2-METHOD-EXTRACTION-STATUS.md`
- `docs/research/research-intake/RIE-CAND-0028-METHOD-ASSESSMENT-ADDENDUM-2026-12-04.md`
- `docs/research/alpha-factory/EXECUTION-BOARD.md`

This note records the discrepancy and design issues; it does not claim that the queue files have been reconciled or that the adaptation design is complete.


## 8. Further methodological review — emission meaning and state-count risk

A focused literature review on 2026-12-04 reinforces two design constraints.

### 8.1 Zero-mean covariance states are not directional bull/bear states

For a Gaussian emission with state-specific covariance but a common zero mean, the state-dependent likelihood changes through dispersion and dependence structure, not through a state-specific conditional expected return. Such a model may identify volatility/correlation or risk regimes. It does not, by itself, establish directional bull/stable/bear regimes.

Therefore the registry's directional bull/stable/bear wording must not be treated as source-faithful evidence. Before preregistration, explicitly choose one of:

- **Source-faithful risk-regime detector:** retain zero-mean emissions and interpret states only through training-derived risk/covariance characteristics; or
- **Directional YATL adaptation:** add state-specific conditional means (and specify whether covariance also varies), explicitly acknowledge this is a different model from the source, and account for its additional parameters and validation burden.

A covariance-only state must not be assigned a directional name merely by sorting volatility or covariance statistics.

### 8.2 State count is not the number of economic regimes

Pohle et al. (2017) document practical pitfalls in HMM order selection, including information criteria favoring excessive states when interpretable regimes are the goal. A 2026 study further shows that additional states can compensate for restrictive/misspecified emission distributions rather than correspond to additional scientific regimes.

Consequently:
- a three-state result is not automatically evidence for three economic regimes;
- state-count selection must be justified by the intended statistical object, not by a preferred market narrative;
- assess state occupancy, separation, transition stability, residual/emission adequacy, and reproducibility across time windows;
- if extra states mainly split one broad distributional pattern, prefer a simpler adequate model or a richer emission family only under a separately bounded design.

### 8.3 Identifiability and practical diagnostics

HMM parameter identification depends on structural conditions; label permutation is not the only possible problem. State-dependent distributions that are insufficiently distinct, weakly occupied states, or poorly conditioned transition structures can make estimates practically unstable.

The design should therefore report, per training fit:
- state occupancy and effective sample support;
- pairwise emission separation;
- transition-matrix rank/conditioning diagnostics where numerically meaningful;
- near-duplicate state detection;
- covariance eigenvalue/floor activity;
- fit-to-fit parameter/state consistency after training-only label alignment;
- explicit rejection/failure when a state is unsupported or indistinguishable.

Do not silently merge, rename, or drop states after seeing evaluation outcomes.

### 8.4 Design consequence — diagnostic first

The conservative first role is **diagnostic-only**, with filtered probabilities and frozen training-derived state descriptions. Any later use as a trade-eligibility gate or exposure controller must be a separately specified candidate and must demonstrate incremental value against a frozen ungated control, while preserving opportunity and respecting all existing evidence locks.

### 8.5 Additional literature reviewed

- Pohle, Langrock, van Beest & Schmidt (2017), *Selecting the Number of States in Hidden Markov Models — Pitfalls, Practical Challenges and Pragmatic Solutions*: https://arxiv.org/abs/1701.08673
- *Extra hidden states under emission misspecification in hidden Markov models* (first published 2026-10-14): https://onlinelibrary.wiley.com/doi/full/10.1111/stan.70042
- Alexandrovich, Holzmann & Leister (2016), *Nonparametric identification and maximum likelihood estimation for hidden Markov models*: https://doi.org/10.1093/biomet/asw001
- Renne, *Introduction to Time Series*, regime-switching chapter (label switching, local optima, degenerate fits): https://jrenne.github.io/TimeSeries_Bookdown/regime-switching.html

These sources inform model specification and diagnostics only. No YATL data or performance evidence was accessed, and no performance run is authorized.
