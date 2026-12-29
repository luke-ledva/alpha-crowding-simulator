# Public synthetic data dictionary

All quantities are synthetic; seed is the independent market-path identifier, not a timestamp. Rates are fractions unless labeled bp. Dollar amounts are synthetic currency units; raw ledger is integer cents.

## results/locked
- scenarios.json: registered scenario name, adoption (assigned proportion), rho (common noise variance fraction), cap (eligible resource multiplier), dealer (quantity per side), leverage, shock (log fundamental jump), pulse, placebo.
- seed_metrics.csv: one seed/scenario; evaluation from warmup boundary 50 through 350.
  - excess = focal_return − passive_return; both simple cumulative marked returns. gross_return adds same-path fees back to focal_return. focal_start_equity/end_equity in dollars.
  - focal_turnover = filled notional / starting equity; focal_fees in dollars; focal_drawdown max peak-to-trough.
  - shortfall_equity_bps = sum of signed fill deviations versus prior mark / initial evaluation equity × 10000; shortfall_fill_bps divides by prior-mark filled notional (missing if no fill).
  - focal_fill_qty, desired_qty, submitted_qty, unfilled_qty (all prefixed focal_) in shares aggregated across buys/sells; desired minus filled includes size/cash constraints.
  - volume one-sided matched shares; stale_fraction no-trade periods; depth mean submitted bid+ask shares; abs_imbalance mean absolute eligible imbalance at clearing.
  - mispricing = mean absolute log price/fundamental gap; volatility SD log auction returns; drawdown price peak-to-trough; stress_drawdown same after pre-shock anchor; overshoot minimum log price/fundamental after anchor.
  - forced_qty matched forced-sale shares; triggers count new calls; cascade_pairs consecutive evaluation auctions with new trigger; writeoff dollar loss; defaults cumulative accounts from start; called_debt final called debt in dollars; recovery auctions from minimum to first recovery to pre-shock mark, missing if censored.
  - crowd_equity_share average marked equity share assigned to common cohort; hold_hhi average ownership concentration; terminal_price dollars; initial_cash and initial_shares fixed whole economy resources.
  - signal_corr, position_corr, demand_corr mean within-path eligible pairwise temporal correlations; corresponding _pairs count nonconstant pairs.
- summary.csv: scenario means and finite-count _n for every metric, selected percentile bootstrap lower/upper and Monte Carlo SE, event probabilities/Wilson intervals.
- hypotheses.csv: contrast mean, bootstrap lower/upper, MCSE, paired t p and Holm secondary p (blank for H1).
- response_seeds.csv: paired pulse-minus-base log price bp by seed, adoption and sampled horizon; response.csv aggregates; half_response.json descriptive first sampled half-crossing and h5/h40.
- paths.csv: fixed seed 100 price/fundamental and forced sales, margin triggers, called debt; mean_price/p10/p90 are across seeds, not selected path. tick is boundary index, tick 0 initial.
- metadata.json: seed list, versions, runtime, native peak RSS (bytes on macOS), code/config SHA256 and frozen commit. Absolute runner path recorded by original run, portable checker resolves it locally.

## Fixture
dev_demo/trace.npz contains time×agent order/settlement array for dev seed 42: bid, bq, ask, aq, buy, sell, cash, shares, debt, repay, writeoff, initial cash/shares/debt, bank (cash/loans/fees), and path arrays. Raw prices/cash/debt are cents; volumes are shares. No private data. Validation gates contain metadata and logs only; complete original split outputs retained locally under ignored data/.
