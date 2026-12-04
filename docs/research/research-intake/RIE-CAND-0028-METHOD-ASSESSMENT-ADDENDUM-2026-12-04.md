# RIE-CAND-0028 — Method Assessment Addendum 2026-12-04

Status: **SOURCE/METHOD ASSESSMENT COMPLETE — YATL ADAPTATION DESIGN REQUIRED — NO PERFORMANCE AUTHORIZATION**

Work unit: `RIE-0028-METHOD-REVIEW-2026-12-04`  
Repository base: `cb503a70cd5bedd95a1b050c22f65be5203f3896`  
Candidate: `RIE-CAND-0028`  
Execution mode: `CHAT_DIRECTOR`  
Evidence class: public literature review only; no YATL market data or candidate outcomes were read.

## 1. Work completed

The existing extraction record `RIE-CAND-0028-v0.1.0.json` was re-read and checked against the publisher record for Giudici & Abu Hashish (2020). The source is a Bitcoin cross-exchange regime model, not a BTC/ETH intraday strategy.

Publisher record:
- Giudici, P. and Abu Hashish, I. (2020), *A hidden Markov model to detect regime changes in cryptoasset markets*, Quality and Reliability Engineering International, 36(6), 2057–2065.
- DOI: https://doi.org/10.1002/qre.2673
- Wiley article: https://onlinelibrary.wiley.com/doi/abs/10.1002/qre.2673

The publisher abstract confirms the latent bull/stable/bear objective, likelihood-ratio comparisons over state counts and covariance structures, and its reported preference for a parsimonious diagonal covariance specification over a full covariance model for prediction. The existing extraction JSON records the detailed sample/method reconstruction and source-to-YATL mismatches.

## 2. Additional methodological findings

### 2.1 Filtering, not smoothing, for any causal decision

A real-time detector must use filtered probabilities:
`P(Z_t | Y_{1:t})`.

Smoothed probabilities:
`P(Z_t | Y_{1:T})`, where `T > t`, condition on later observations and are retrospective descriptions, not valid decision inputs at time `t`.

Any future YATL design must make filtered inference the only permitted decision-time state estimate. A test should prove prefix invariance: appending observations after time `t` must not change previously emitted filtered probabilities through `t`.

Reference: https://tommasozeri.github.io/research/state-space-stat-arb/

### 2.2 State labels are not intrinsically named

HMM state labels are permutation-invariant. State 0 is not inherently Bear, Stable, or Bull. A YATL mapping must be derived from training-only state statistics, frozen for the following evaluation segment, and must explicitly handle ties, weak separation, and unseen/degenerate states. Re-labelling from the full evaluation sample would leak future information.

Reference: https://jrenne.github.io/TimeSeries_Bookdown/regime-switching.html

### 2.3 EM local optima and degenerate fits

Baum–Welch/EM can converge to local optima and can produce unstable or degenerate Gaussian components. If a future design permits multiple initializations, it must freeze:
- the exact initialization generator and bounded restart count;
- deterministic seed derivation;
- convergence tolerance and maximum iterations;
- covariance floor/regularization and transition-probability constraints;
- selection rule among converged fits;
- explicit failure output when no admissible fit converges.

A restart grid is a model-selection budget, not a free implementation detail.

Reference: https://jrenne.github.io/TimeSeries_Bookdown/regime-switching.html

### 2.4 State-count testing needs calibration scrutiny

The source uses a likelihood-ratio test to compare state counts and covariance structures. A YATL adaptation must not assume that a textbook chi-square reference distribution is automatically valid for every HMM state-count comparison: mixture/latent-state models can have nonstandard boundary and identifiability conditions. Before using the source's p-value rule as a hard selector, the adaptation design must document the exact null/alternative, degrees of freedom, regularity assumptions, and whether finite-sample calibration (for example, a preregistered parametric bootstrap) is required.

This is a methodological caution for adaptation, not a claim that the paper's reported result is invalid.

### 2.5 Regime detection is not proof of trading edge

A model can classify historical states or improve a price forecast without adding net trading value. Any eventual strategy use must be evaluated separately against a frozen ungated control and simple baselines, with point-in-time decisions, next-bar execution, registered costs, opportunity-preservation metrics, and independent evidence gates.



### 2.6 Clarification on likelihood-ratio calibration

The caution above is not a blanket rejection of chi-square calibration. Giudici, Rydén & Vandekerkhove (2000) show that standard asymptotic likelihood-ratio theory can hold for HMM tests under appropriate regularity conditions. Other HMM testing problems, especially boundary restrictions and some state-number comparisons, require non-standard treatment. Therefore the exact null/alternative and identifiability conditions must be checked for the specific model comparison; neither automatic chi-square use nor automatic bootstrap substitution is justified without that check.

References:
- Giudici, Rydén & Vandekerkhove (2000), *Likelihood-ratio tests for hidden Markov models*: https://pubmed.ncbi.nlm.nih.gov/10985210/
- Dannemann & Holzmann (2008), *Likelihood Ratio Testing for Hidden Markov Models Under Non-standard Conditions*: https://onlinelibrary.wiley.com/doi/10.1111/j.1467-9469.2007.00587.x
- Holzmann & Schwaiger (2016), *Testing for the number of states in hidden Markov models*: https://doi.org/10.1016/j.csda.2014.06.012

### 2.7 More states do not necessarily mean more economic regimes

A 2026 study shows that extra HMM states can compensate for restrictive or misspecified emission distributions rather than correspond to additional scientific regimes. YATL must therefore avoid interpreting a selected state count as a count of economically distinct market regimes without a separate emission-fit and state-coherence assessment.

Reference: https://onlinelibrary.wiley.com/doi/full/10.1111/stan.70042

## 3. Source-to-YATL decision

The current candidate registry hypothesis includes BTCUSDT/ETHUSDT, intraday timeframes, return/realized-volatility features, and an exposure mapping. Those are YATL design choices, not direct replications of the 2020 source.

No source evidence justifies silently choosing among:
- source-faithful multi-venue daily BTC observations;
- YATL-native BTC-only daily observations;
- joint BTC/ETH observations;
- 1h/4h intraday operation.

The existing extraction JSON remains authoritative for the unresolved-choice inventory. This addendum does not overwrite or narrow those choices.

## 4. Required adaptation-design packet

Before preregistration, a separate design record must freeze:
1. tested object and intended role (diagnostic only versus eligibility gate);
2. assets, venue scope, sampling interval, and observation vector;
3. fit window, refit cadence, warm-up, and update timestamp;
4. state-count policy and bounded trial/restart budget;
5. covariance structure and numerical regularization;
6. training-only state canonicalization;
7. filtered-probability and next-decision timing semantics;
8. UNKNOWN/failure/missing-data behavior;
9. probability-to-eligibility mapping, hysteresis if any, and exposure bounds;
10. detector metrics: false activation/deactivation, recognition lag, missed opportunity, loss before shutdown, re-entry lag, and false re-entry;
11. base/stress costs and opportunity-preservation gates;
12. no-lookahead, prefix-invariance, deterministic-replay, and failure-mode tests.

## 5. Evidence and authorization boundary

- No YATL performance run was performed or authorized.
- No Development, Fresh OOS, recent-reserve, or P10 data were read.
- No candidate parameters were tuned.
- No source code, runtime, account, or API permission was changed.
- `PAPER / RESEARCH ONLY`, `LIVE_MASTER_LOCK=OFF`, `P10` isolation, and `P11 LOCKED` remain unchanged.
- Direct source-replication claims are not permitted.
- Candidate state remains `SOURCE_METHOD_SPECIFIED_YATL_ADAPTATION_BLOCKED` until the separate adaptation design is accepted.

## 6. Next authorized action

Complete the bounded YATL adaptation-design packet in `CHAT_DIRECTOR`, without a performance run. In parallel, the Alpha Factory's MCF-PROD-001 path remains governed by its own pre-outcome freeze and VPS/runtime gates; this HMM literature review does not authorize bypassing those gates or spending its Development evidence.

## 7. References reviewed

1. Giudici & Abu Hashish (2020), publisher article/abstract: https://onlinelibrary.wiley.com/doi/abs/10.1002/qre.2673
2. State-space / regime inference notes distinguishing filtered and smoothed probabilities: https://tommasozeri.github.io/research/state-space-stat-arb/
3. Jérôme Renne, *Introduction to Time Series*, regime-switching chapter (identification, label switching, initialization, local optima): https://jrenne.github.io/TimeSeries_Bookdown/regime-switching.html
4. Related HMM regime-switching factor application (daily retraining and state interpretation): https://www.mdpi.com/1911-8074/13/12/311

These references support methodological design considerations only; none supplies YATL performance evidence.
