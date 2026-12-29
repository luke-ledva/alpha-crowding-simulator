# When Crowd Trades Become the Market
## An endogenous auction study of forecast synchronization, price discovery, execution and funding constraints

Luke Ledva — independent portfolio research, December 2026  
Synthetic mechanism study · AI-assisted implementation and independent technical review

### Abstract

Alpha erosion is commonly discussed as a side effect of competing investors discovering and trading the same information. But an investor's realized return depends not only on the relationship between its forecast and future fundamentals, but also on how orders are filled, how others trade, and how prices respond. We construct a transparent, original synthetic periodic double auction with a finite-resource heterogeneous agent population, persistent latent information, explicit lender and margin accounts, and endogenous market marks. A registered suite of 30 market configurations is evaluated on 200 paired independent seeds (6,000 paths), with 300 evaluation auctions after warmup. Contrary to the primary hypothesis, full synchronization increases the measured focal agent's cumulative marked excess return by 25.55 percentage points (95% paired interval 23.62–27.65). Signed execution shortfall increases, the immediate fundamental-state response is smaller, and the crowding-by-leverage drawdown contrast is inconclusive. A central qualification is that the focal agent has deterministic first-ID priority among tied prices; identical forecasts can disproportionately benefit its fills. Our design does not independently identify that channel. We therefore interpret the results as a model-specific counterexample to a simple alpha-erosion story, not as evidence of an actual strategy's profitability or general equilibrium crowding effect. The entire locked synthetic result set and independent accounting fixture are reproducible without external data.

## 1. Motivation and related research

When traders independently backtest a signal, their hypothetical executions generally do not change the historical market path. This is useful for measurement but leaves an unresolved counterfactual: what would happen if a substantial fraction of other market participants traded the same signal? The possibility of simultaneous rebalancing introduces two competing effects. Trading can improve price discovery by transmitting information into the clearing price; however, traders can also compete for the same liquidity and become vulnerable to common adverse price movements. Even in a simple market, these mechanisms need not have a consistent sign for an individual investor.

Khandani and Lo (2011) study empirical factor returns and transactions around the August 2007 quant dislocation. Their work motivates looking at coordinated portfolio unwinds; it does not imply that the parameters of our artificial market describe that episode. Brunnermeier and Pedersen (2009) connect funding liquidity and market liquidity, motivating a model with balance-sheet constraints and forced sales rather than an imposed crash coefficient. Brock and Hommes (1998) demonstrate the importance of heterogeneous beliefs in asset-price dynamics. The current work borrows these broad economic questions, not their model implementations.

A rich existing ecosystem of simulations already exists. ABIDES provides a high-fidelity discrete-event market environment with exchange and network infrastructure. HftBacktest models historical replay and queue behavior, with limitations on simulated orders changing the market. Our research contribution is narrower: a deliberately small endogenous call auction and a controlled experiment crossing noisy signal correlation, initial capital, dealer liquidity and borrowing. We do not claim unprecedented agent-based finance, more realistic executions than those systems, or a direct head-to-head benchmark. Restricting the environment improves inspectability at the cost of realism.

## 2. Questions and registered protocol

The principal hypothesis H1 is that increasing the fraction of a fixed eligible informed cohort receiving a shared forecast reduces the focal informed investor's marked net excess return. Secondary questions are whether synchronization increases the early price response (H2), raises execution shortfall (H3), amplifies an adverse shock under leverage (H4), and whether reducing cross-agent noise correlation improves focal excess (H5). H6 descriptively asks whether increasing eligible capital at fixed adoption crosses a positive-to-nonpositive excess-return threshold under two dealer liquidity regimes.

Before opening the locked seeds, we defined the treatment cells, decision timing, estimands, uncertainty procedure, and accounting gates. The independent reviewer examined both the specification and code. Amendments corrected the handling of zero-trade paths and the descriptive half-response rule before the locked run. No outcome direction served as a validation gate. We used seeds 0–49 for development, 50–99 for validation, and 100–299 for the frozen evaluation. All 30 cells have complete coverage of the same 200 locked seeds. This is a synthetic experimental split, not an empirical sample from an exchange; the word locked denotes protection against model-selection feedback in this study.

## 3. Model

### 3.1 Economy and information

The initial risky asset mark is 100 synthetic dollars. The 60 accounts comprise one focal informed investor, 30 eligible informed investors, ten fundamental traders, five momentum traders, six liquidity suppliers, seven noise traders, and a passive funding pool. Active traders begin with 100 shares and $10,000 cash; the funding pool permits endowment reallocations without creating resources. An explicit finite lender holds additional cash and loans. The supply of risky shares and total cash inclusive of lender and fee sink never change. There are no dividends, short sales or intraperiod loans.

A latent state evolves with persistence .8 and Gaussian innovation standard deviation .003. Latent log fundamental changes with the prior state plus Gaussian innovation of standard deviation .004. This generates by construction a current signal that predicts part of future fundamental movement. Informed agents observe current state plus noise; they cannot see subsequent innovations. Noise equals .005 times a mixture of shared and idiosyncratic standard normal draws whose weights are square roots of rho and one minus rho. Thus marginal noise variance is fixed as rho changes, but aggregate information at the market level need not be. All draws are separately keyed by seed, channel, auction and agent. Reassignment does not advance any random stream.

The focal trader always receives the common-noise component. The adoption treatment reallocates eligible investors between identical target rules with correlated and independent forecast noise; background agents and fixed endowments are unchanged. At zero adoption, every eligible noise component is independent except through shared latent state. Even zero rho therefore does not mean uncorrelated realized forecasts. Adoption is not the percentage of actual market wealth currently held in an identical position.

Fundamental traders use perturbed current fundamental value relative to the last mark. Momentum traders use five-auction lagged price changes, while noise traders submit independently generated signed demands. Informed and other directional policies use bounded target equity fractions and capped share adjustments. Liquidity suppliers quote around the previous mark with inventory skew, a fixed quantity cap, and available resources. These fixed policies are not estimated from real traders.

### 3.2 Clearing and execution

At each auction, quotes must be integer ticks and quantities, within a fixed collar of 100 to 1,000,000 cents. Bids cannot exceed cash after fee reservation; asks cannot exceed inventory. Dealers may quote both sides only with noncrossing limits and separate resource reservation. Unfilled quotes expire. The candidate set consists of submitted limits and previous mark, not every tick across a plateau.

For each candidate tick p, eligible demand B(p) is the total quantity bid at or above p, and eligible supply S(p) the total asked at or below p. Executable volume V(p) equals min(B(p), S(p)). We select the candidate by lexicographically maximizing volume, minimizing absolute imbalance, minimizing distance from prior mark, and choosing the lower price as final tie-break. Executable quantities are allocated by better price first and ascending numerical account ID second. The focal investor has ID zero. All matched shares settle at the chosen uniform clearing price; zero executable volume retains the old mark. The clearing mark is never assigned the latent fundamental.

A central consequence of the priority convention is that information equality can create order-price equality. In synchronized configurations, the focal investor wins same-price priority ahead of every other eligible investor. This convention is deterministic, simple and registered, but crucially limits external interpretation. One cannot assume the investor without that privileged position would earn the same return.

### 3.3 Settlement, funding and stress

Every fill transfers equal shares and equal gross cash across sides. Fees are one basis point rounded upward to the next cent per share, placed in the explicit sink. Cash and shares remain nonnegative. The credit ledger reconciles outstanding liabilities with lender loan assets. Marked wealth changes with the traded asset's market price rather than through unlogged cash injections. Tests include no-trade and partial-fill markets, priority, accounting and default.

Leveraged cells initially borrow one times eligible agents' own equity from the finite lender, increasing cash without changing starting net equity. This treatment increases trading power; it is not a pure liquidation intervention. Once a marked borrower has an equity-to-gross-asset ratio below .45, liquidation is latched. At the next auction the account submits forced sell orders within inventory, replaces discretionary orders, and repays outstanding debt from filled proceeds and idle cash. Unfilled liquidation requests do not create fictitious trades. If no cash or shares remain, residual debt is written off on both ledgers and the account is frozen. There is no hidden source of funding.

The common adverse shock is an illustrative negative .12 log fundamental jump at auction 175. A more severe .18 jump is a separate registered cell. Because trading determines the price, neither jump directly sets the market mark. Additional no-shock leverage and deeper-liquidity controls permit descriptive comparisons of model stress. Consecutive margin triggers are a timing diagnostic rather than a causal measure of inter-agent contagion.

## 4. Estimation and quality controls

The focal excess return is the change in marked focal equity divided by warmup equity, minus the return on a virtual 50/50 cash-and-shares benchmark initialized at warmup. This removes a simple buy-and-hold exposure but is not a risk-matched or factor-adjusted alpha measure. Gross return is same-path fee add-back rather than a separate fee-free simulation. Execution shortfall is the sum of signed price differences from the preceding mark multiplied by actually filled quantity, scaled by warmup equity. The per-filled reference-notional normalization and desired-minus-filled quantity are separate diagnostics.

For H2, a positive impulse to current latent state at auction 100 is compared with an otherwise matched no-impulse path, observing log price differences at horizons 0, 1, 2, 5, 10, 20 and 40. The primary early-horizon contrast is at 5. The descriptive half-response is the first sampled horizon where the mean reaches half the h40 mean, provided the latter is positive and no earlier sign reversal occurs. This is not a decay fit. H4 is the difference in adoption-associated post-shock maximum market drawdowns between levered and unlevered conditions.

Each trial is an independent artificial market, not an independent individual transaction. Pairwise differences use the same seed and exogenous streams in both treatments. The empirical distribution of the seed-level differences is resampled with replacement 5,000 times for percentile intervals. Two-sided paired t-test p-values are reported as model-conditional diagnostics, with Holm adjustment across the four registered secondary comparisons. The primary H1 has no secondary correction. For capacity, a crossing is only identified between adjacent observed multipliers if mean excess goes from positive to nonpositive; we do not estimate unobserved dollar capacity. The confidence intervals describe Monte Carlo variation conditional on all modeling choices, not real-market sampling or parameter uncertainty.

We independently reconstructed the auction selection, strict priority allocation and accounting in a documented synthetic development stress path. The audit reconciled all 350 auctions, 6,546 filled order sides and 932 shares of matched forced sales. The locked run recorded input hashes and all 6,000 seed metrics. A separate post-lock review reproduced statistics, intervals, multiple-testing correction and source hashes. No locked rerun was performed.

## 5. Findings

![Registered experiments](figures/research_overview.png)

### 5.1 Synchronization and focal return

High adoption produced mean focal excess of +24.44%, compared with −1.10% under low adoption. The paired +25.55 percentage point contrast (95% interval +23.62 to +27.65) strongly rejects the anticipated direction within this fixed model. Mean filled market volume falls by approximately half, while the focal agent's own turnover increases. Common forecast correlation rises from .487 to 1 and position correlation from .423 to .494.

A structural concern is priority: the larger the synchronized cohort, the more likely its quotes coincide in limit tick. The focal trader has preferential allocation among identical price orders. In the independently examined development fixture, 326 auctions had focal quotes tied with eligible peer quotes, including 220 with focal fills while a tied peer remained underfilled. This is direct evidence that the rule can matter operationally, but not a counterfactual estimate of its role in the locked results. The return advantage may combine predictive information, endogenous demand and this matching advantage. We cannot separate these mechanisms with the frozen design.

An important negative control is the no-information placebo. When the current predictable state is removed from the forecast, low and high adoption mean focal excess is −2.99% and −3.43%. The sign reversal relative to the informative high-adoption case supports the importance of the model's information structure. It does not establish an authentic market signal or fully eliminate priority effects. Similarly, the H5 endpoints exactly reproduce H1 in reverse because the signal assignments coincide. Its adjusted p-value is not independent evidence. Intermediate noise correlations .25, .5 and .75 yield negative excess and nonmonotonic outcomes, making simple monotone crowding intuition unreliable in the model.

### 5.2 Price response and execution

At horizon five, the high-adoption price response is 804.3 bp and low-adoption response 1,176.3 bp. The paired difference is −372.0 bp (interval −433.1 to −312.7). At horizon forty the ordering reverses: 776.6 versus 600.2 bp. The first sampled half-horizons are 2 and 0, and ratios h5/h40 are 1.04 and 1.96. The full curves exhibit overshoot, so the early association does not isolate pure information incorporation speed. Moreover, the state pulse propagates through latent fundamentals; it is not an announcement with all future values held fixed.

Signed shortfall rises by 1,436.8 bp of evaluation starting equity (interval 1,399.5 to 1,474.7). Per filled reference notional shortfall increases from 24.38 to 102.73 bp and aggregate focal unfilled quantity falls from about 2,262 to 1,701 shares. Thus worse execution prices need not imply worse total marked outcomes for a priority-favored investor. Total shortfall also depends on the quantity traded. Neither cost scale alone identifies losses on unexecuted trades.

### 5.3 Leverage and capacity

The crowding-by-leverage drawdown contrast is +4.11 pp (interval −0.61 to +8.82 pp). Leveraged drawdowns averaged 57.09% and 59.36% under low and high adoption; corresponding unlevered figures are 37.03% and 35.18%. The evidence is inconclusive for the registered interaction. In the shocked leveraged cells, any margin call occurs in 82.5% of low-adoption paths and 63.0% of high-adoption paths; default occurs in 41.0% and 23.5%. High adoption therefore has slightly greater mean shocked drawdown while exhibiting fewer forced sales and defaults. Different margins of stress do not move uniformly.

No-shock leveraged scenarios themselves show substantial modeled margin activity (82.0% and 59.5% path incidence). Raising dealer quantity cap improves the high-adoption shocked mean drawdown to 56.76%, while the larger fundamental shock raises it to 62.54%. These descriptive facts should be read together with low calibration and heavy tails: some paths approach the price collar and benchmark rebasing at a depressed warmup price creates an extreme −54.43 focal excess return. We retain these observations rather than choosing a more attractive sample after the fact.

Across capacity multiples .5, 1, 2 and 4, shallow dealers show −1.17%, 4.89%, 9.46%, and 11.36% mean excess. Deeper dealers show 4.34%, 11.92%, 15.69%, and 18.06%. Neither observed series crosses the registered positive-to-nonpositive threshold. The shallow-dealer curve crosses in the opposite direction; calling that value maximum capacity would invert the protocol.

![Mechanism diagnostics](figures/mechanisms.png)

## 6. Limitations and prospective research

The principal limitation is that a first-in-line focal probe is not a representative informed trader. The experiment would be substantially more informative if focal priority were independently varied, and if we reported the distribution of outcomes across all informed accounts. An independent prospective protocol should randomize tie rank in paired paths, vary tick granularity and include a crowd-average contrast on new seeds. It should specify whether ties preserve queue rank, allocate pro rata, or have seeded ordering; those rules describe materially different markets. We should not choose between them based on the existing H1 effect and retest it on the same locked seeds.

The present model also lacks continuous order arrival, queue age, cancellations across auctions, realistic information timestamps, transaction fees calibrated to a venue, short selling, dividends and market-wide portfolio interactions. The benchmark is not beta-matched. The fixed policy mappings and fund process are assumptions, not estimates. High levered stress incidence is a property of the synthetic economy. Financing changes buying power concurrently with liquidation exposure. Even a convincing future sensitivity would need empirical data, distinct measurement and a realistic execution model before drawing market conclusions.

## 7. Conclusion

Crowding is not synonymous with mechanical alpha destruction when traders actively form the market price. Within the registered environment, high synchronization increased the focal probe's marked excess despite worse execution. The margin interaction was inconclusive, and no capacity threshold emerged. The apparent return advantage must be interpreted alongside the focal account's preferential tie rank and redundant correlation endpoints. The strongest contribution is a reproducible environment in which these explanations can be made explicit, challenged, and investigated without presupposing the desired result.

## References and reproducibility

1. Khandani, A. and Lo, A. (2011). *What happened to the quants in August 2007? Evidence from factors and transactions data*. Journal of Financial Markets. [DOI](https://doi.org/10.1016/j.finmar.2010.07.005).
2. Brunnermeier, M. and Pedersen, L. (2009). *Market liquidity and funding liquidity*. Review of Financial Studies. [Working paper](https://www.nber.org/papers/w12939).
3. Brock, W. and Hommes, C. (1998). *Heterogeneous beliefs and routes to chaos in a simple asset pricing model*. Journal of Economic Dynamics and Control. [DOI](https://doi.org/10.1016/S0165-1889(98)00011-6).
4. Byrd, D., Hybinette, M. and Balch, T. (2019). *ABIDES: Towards High-Fidelity Market Simulation for AI Research*. [arXiv](https://arxiv.org/abs/1904.12066).
5. HftBacktest, [order-fill documentation](https://hftbacktest.readthedocs.io/en/latest/order_fill.html).

All scenario definitions, parameters and original hypotheses are in DESIGN.md; exact contrasts, intervals and every synthetic path metric are in results/locked. See AUDIT.md for independent reviews and unresolved design limitations. Run make demo and make verify in an installed Python 3.12 environment. No private or market data required.
