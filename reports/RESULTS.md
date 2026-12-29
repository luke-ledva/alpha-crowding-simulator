# Locked results: does synchronization destroy alpha?

**No, not for the particular first-priority focal agent in this synthetic market.** The principal experiment returned the opposite of the hypothesized effect. This is not empirical alpha, nor a result about the average trader. The deterministic ID tie-break (focal ID 0 first among equal-price orders) gives the focal trader a plausible structural advantage as signals synchronize. We did not isolate that channel in the locked design.

## Registered comparisons

200 paired seeds per cell, 30 cells, 6,000 paths, 350 auctions each. Intervals are 95% paired seed bootstrap; two-sided paired t tests, Holm for H2–H5. Returns are cumulative over 300 evaluation auctions, not annualized. pp = percentage points.

| Hypothesis | Estimate (95% interval) | p / adjusted p | Interpretation |
|---|---:|---:|---|
| H1: high − low adoption focal excess | +25.55 pp [23.62, 27.65] | 1.98e−62 | Opposite |
| H2: high − low h5 price response | −372.0 bp [−433.1, −312.7] | 3.34e−25 | Opposite |
| H3: high − low signed arrival shortfall/equity | +1,436.8 bp [1,399.5, 1,474.7] | 2.07e−146 | Predicted direction |
| H4: leverage × adoption drawdown DiD | +4.11 pp [−0.61, 8.82] | .0970 | Inconclusive |
| H5: rho0 − rho1 excess | −25.55 pp [−27.65, −23.62] | 5.93e−62 | Opposite, exactly −H1 |
| H6: capital × liquidity | no positive→nonpositive crossing | descriptive | Capacity undefined |

H5 endpoints are mechanically identical to H1 in reverse (adoption 0 and adoption 1/rho 0 produce identical signal assignments); not independent corroboration. Holm remains valid for dependent tests. See all rows in `results/locked/hypotheses.csv`.

![Research overview](figures/research_overview.png)

## Mechanism diagnostics

At 0% vs 100% assigned shared-signal cohort, focal excess is −1.10% vs +24.44%; focal net return is approximately 0.04% vs 26.35%, and passive benchmark 1.14% vs 1.91%. Mean signal correlation increases .487→1 and position correlation .423→.494. Volume falls 68,960→33,536 shares per path; focal turnover rises 14.89→17.59 times warmup equity. Execution shortfall rises both in equity basis points and per filled reference notional (24.38→102.73 bp). Focal desired minus filled order quantity falls from 2,262 to 1,701 shares. Those quantities cannot isolate the cost of missing trades. A first-in-line informed agent can benefit even while buying/selling at worse prices. The price-priority/ID interaction is not experimentally separated; it is the leading structural concern, not a proven causal explanation.

No-information placebo returns are −2.99% and −3.43% excess (low/high). Informative common-signal outcomes differ sharply from placebo, but the model does not prove the latent signal is real or independently identify priority. The placebo changes information, not the matching rule. At fixed 100% cohort assignment, intermediate rho values .25/.50/.75 give excess −13.41%, −15.78%, −12.98%; effects are nonmonotone.

At h5, impulse responses are 1,176.3 and 804.3 bp; at h40, 600.2 and 776.6 bp. First sampled half-horizon 0 vs 2; h5/h40 1.96 vs 1.04. Overshooting and unequal h40 amplitudes mean this is not a clean empirical half-life or definitive speed test. The pulse modifies latent state and future fundamental increments, not a pure announcement holding all future fundamental paths fixed.

![Execution and stress](figures/mechanisms.png)

## Stress

For low/high adoption, leveraged stress mean drawdowns are 57.09%/59.36%; unlevered 37.03%/35.18%. The difference-in-differences interval crosses zero. Any margin call occurs in 82.5%/63.0% of leveraged shocked paths; any default in 41.0%/23.5%. Average actually matched forced quantity 1,449/946 shares. A no-shock leveraged control itself exhibits 82.0%/59.5% margin incidence. Higher average drawdown does not imply more defaults. Deeper dealers in the high-adoption stressed cell reduce mean drawdown to 56.76%; a larger fundamental shock raises it to 62.54%. These are descriptive comparisons, not additional confirmatory hypotheses. Consecutive trigger counts do not establish contagion. The tail includes a price at the $1 collar and an extreme −54.43 excess return (passive hold benchmark rebased at a depressed warmup price); all paths are retained, so selected levered averages are unstable rather than plausible investment forecasts. Gross return means same-path fee add-back.

## Capacity

For dealer cap 4, mean focal excess across .5/1/2/4x eligible capital is −1.17%, 4.89%, 9.46%, 11.36%. For cap 12, it is 4.34%, 11.92%, 15.69%, 18.06%. There is no registered positive-to-nonpositive crossing; the shallow dealer curve crosses the other way. No extrapolation, no dollar capacity estimate. Exact estimates and intervals in `capacity.csv`.

## Limitations and next experiment

Priority confounding; highly stylized target policies; no calibrated timescale, dividends, real spreads, queue competition, latency or shorting; discrete auction and fee rounding; 50/50 benchmark not risk-matched; liquidity supplied only by finite model agents. Adoption changes cross-agent information aggregation, not marginal forecast noise. Capacity changes distribution of fixed resources rather than aggregate supply. Funding treatment includes additional buying power, not pure forced liquidation. The recovery mean excludes censored paths; count available in summary. No alternate parameter grid run after locked results. Independent next experiment: randomize focal tie rank by seed, average all informed agents, compare predeclared priority × adoption on fresh seeds, and include alternative tick resolution. Do not treat existing locked results as confirmatory evidence for that new design.
