# Video Research Note — ExpertOption MA(14) Yellow-Line Method

- **Status:** UNVALIDATED HYPOTHESIS — RESEARCH ONLY
- **Source video:** https://youtu.be/nM1b4qv0Wcw
- **Title:** المنصة المسموحة في سوريا اكسبيرت اوبشن || افضل منصة للتداول Expertoption || للمبتدئين
- **Creator:** محمد صقر تك (Mohamad Sakr Tk)
- **Video length:** 10:56
- **Transcript:** User-provided auto-generated Arabic transcript in the conversation
- **Recorded:** 2026-12-04
- **Target project:** مهندس يحيى للتداول (YATL)

## 1. Executive summary

The creator demonstrates short-duration Up/Down trades on ExpertOption and describes a simple trend-following idea based on a yellow moving-average line set to period 14:
- Price/candles above the line → the creator looks for an UP trade.
- Price/candles below the line → the creator looks for a DOWN trade.
- He advises waiting for a fresh move from/around the line rather than entering after price has already travelled far.
- He discusses choosing a trade expiry (examples include about 30 seconds or one minute) and claims one balance grew from about $9 to $118.

The balance-growth claim is **not independently verified** and is not evidence of repeatable profitability. The transcript does not provide a complete trade log, losing-trade history, reproducible data, or a statistically meaningful sample.

## 2. Extracted method — as described, not endorsed

| Element | What the video says | What remains unspecified |
|---|---|---|
| Platform / product | ExpertOption, short-duration Up/Down contracts | Contract terms, jurisdictional eligibility, execution quality |
| Market selection | Creator prefers “Smart” rather than OTC | Exact instrument definitions and data source |
| Indicator | Yellow moving average, period 14 | SMA or EMA, applied price, chart timeframe, platform calculation |
| Direction | Above line: UP; below line: DOWN | Objective definition of trend and valid signal |
| Entry timing | Wait for a fresh move from/around the line; avoid entering mid-move | Exact crossing/retest rule and confirmation conditions |
| Expiry | Examples around 30 seconds or one minute | Why these horizons were selected; volatility/session filters |
| Payout example | About 82% payout mentioned | Whether payout is fixed, instrument-specific, or time-varying |
| Money management | Creator shows small balance and variable stake sizes | No validated position-sizing or drawdown protocol |

**Important ambiguity:** “Moving Average 14” is not a complete technical specification. Do not silently assume SMA, EMA, candle timeframe, price source, crossing logic, or expiry.

## 3. Basic payout arithmetic from the example

If a winning $1 stake returns **$0.82 net profit** and a losing stake loses **$1**, the break-even win rate is:

1 / (1 + 0.82) = 54.945...%

So the approximate break-even win rate is **54.95%**, before any additional costs or payout variation. This is arithmetic only; it does not establish that the method can achieve that win rate.

## 4. Evidence quality and cautions

- The video is an instructional/promotional demonstration, not an independently audited performance report.
- A displayed balance or selected winning trade cannot establish an edge.
- A moving average is lagging and can produce repeated false signals in sideways/choppy conditions.
- Very short expiries are highly sensitive to noise, timing, spread/price-feed differences, and platform settlement rules.
- The transcript's country availability, deposit/withdrawal, and payment-channel statements are claims by the creator and have not been independently verified.
- Do not send funds to a referral, intermediary, or wallet based on the video.
- This note does not recommend using ExpertOption or any binary/digital-options product.

## 5. Critical YATL compatibility boundary

YATL's documented initial scope is Crypto Spot research for BTCUSDT and ETHUSDT. The video describes short-duration Up/Down contracts on a different platform and product.

Therefore:
- This method is **not** an approved YATL Spot strategy.
- Do not map its DOWN signal to short selling or any YATL order action.
- Do not add ExpertOption connectivity, credentials, deposits, withdrawals, or execution.
- Do not alter P10, operational services, production features, or P11 gates for this hypothesis.
- Keep all work research-only and isolated from the existing accepted strategy/backtest pipeline until an explicit compatibility review is approved.

## 6. Minimum specification needed before any test

An AI researcher must first resolve and document, without guessing:
1. Exact indicator formula: SMA or EMA; period 14; applied price; initialization.
2. Exact chart timeframe and candle-close versus intrabar evaluation.
3. Exact UP/DOWN entry event: cross, retest, or another reproducible rule.
4. Exact expiry/holding horizon and settlement convention.
5. Eligible instruments, sessions, data source, and treatment of OTC instruments.
6. Payout schedule and any fees, spread, slippage, ties, or refund rules.
7. Full sample definition, including all signals and rejected/losing cases.

If any required item cannot be established from a reliable source, mark it **UNSPECIFIED / BLOCKED**. Do not fill gaps with assumptions.

## 7. Suggested research plan — not execution authorization

1. **Source verification:** obtain a complete, reliable specification and distinguish platform claims from independently verifiable facts.
2. **Formalization:** write deterministic entry/exit rules and tests before examining outcomes.
3. **Data suitability:** determine whether suitable historical price and settlement data exist. Do not substitute Binance Spot candles for ExpertOption prices without proving equivalence.
4. **Baseline comparison:** compare against a no-skill/base-rate benchmark and simple alternatives.
5. **Out-of-sample evaluation:** use chronological splits, walk-forward validation, adequate sample size, and controls for repeated parameter searches.
6. **Robustness:** measure performance across instruments, sessions, volatility regimes, and nearby parameter values.
7. **Report:** include every trade, win rate, net expectancy, drawdown/streaks, sample size, uncertainty intervals, and all exclusions.

No backtest or paper result should be described as proof of future profitability.

## 8. Instructions for the next AI assistant

Read /AGENTS.md, docs/PROJECT-STATE.md, and docs/WORK-LOG.md first.

Treat this document as a source-derived hypothesis only. Preserve the uncertainty labels. Do not claim the strategy is profitable, do not invent missing parameters, do not access or fund ExpertOption, and do not place trades. Do not modify production code, P10, P11, or live settings. The next safe task is to produce a gap list and a fully specified, testable rule set only if reliable evidence is available; otherwise leave the hypothesis BLOCKED.

**Safety state remains:** PAPER ONLY · LIVE_MASTER_LOCK=OFF · P11 LOCKED · NO AI-DIRECT EXECUTION.