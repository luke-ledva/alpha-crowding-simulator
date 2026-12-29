# Product Requirements Document
# The Alpha Crowding Simulator

**Version:** 1.0 — proposed research specification  
**Repository:** `alpha-crowding-simulator` (new standalone project; not yet created or implemented)  
**Owner:** Luke Ledva  
**Audience:** Quantitative researchers, systematic portfolio managers, market microstructure researchers, technical interviewers  
**Scope:** Original synthetic market research, not a live trading platform or recommendation

## 1. Executive brief

**Can a profitable trading signal destroy its own edge as more capital pursues it, and when does crowded positioning become a self-reinforcing liquidity crisis?**

Build an endogenous market laboratory in which heterogeneous agents interact through a functioning exchange, buying and selling from one another. Prices emerge from submitted orders, not from a predetermined market return plus an arbitrary penalty for crowding. Compare identical exogenous information and initial market resources across different concentrations of strategy capital, signal correlation and leverage. Measure trade selection, price discovery, execution costs, realized returns, liquidity and stress amplification. Identify conditions in which crowding accelerates information incorporation, erodes participant returns, produces nonlinear losses, or does none of those things.

This is the logical next step after the market-making simulator, order-book alpha research, Half-Life of Alpha and adaptive market-making platform. Those empirical replays hold the observed market path fixed, so they cannot identify feedback from hypothetical orders. The new laboratory explicitly models that missing feedback. Its findings are conditional on a synthetic economy; no claim of actual investor crowding, real-world profitability, or a universal capacity threshold is permitted.

### Product goals

- Demonstrate an original, falsifiable research question rather than reproduce a textbook strategy or existing simulator.
- Separate the effects of common information, aggregate capital, signal quality, independent noise, leverage and liquidity.
- Build a rigorous inventory/cash/credit ledger and a deterministic, testable price-forming exchange.
- Show mechanisms using paired counterfactual paths, transparent ablations and uncertainty estimates.
- Deliver an interview-ready paper, public offline demo, figures, interactive explorer and independently audited repository.

### Out of scope

No real trades, broker credentials, paid data or cloud spending; no individualized investing recommendations. No reinforcement learning, full multi-exchange HFT engine, private holdings inference, or dynamic cross-asset contagion in the MVP. A richer continuous limit-order book, multi-asset extension and empirical validation are optional later work, not substitutes for the core experiment. Preserve the existing projects and ongoing A12/E3 prospective collection; do not access or tune to their outcomes. Do not claim superiority to ABIDES, HftBacktest or established market simulators without a genuine matched benchmark.

## 2. Research questions and falsifiable hypotheses

| ID | Question / directional hypothesis | Primary estimand |
|---|---|---|
| H1 | Does higher common-strategy capital reduce the focal strategy's excess return? | Paired difference at high vs low adoption in focal net return minus passive benchmark, per initial equity |
| H2 | Does common information become incorporated into price more rapidly? | Paired change in fixed-horizon signal-response curve and predeclared first-passage time to half of its modeled long-horizon price response |
| H3 | Does synchronized demand worsen execution? | Paired difference in signed arrival-price implementation shortfall, including nonfills separately |
| H4 | Does correlated positioning amplify a common adverse shock? | Crowding × leverage interaction in peak-to-trough drawdown and unpaid margin/liquidation events |
| H5 | Does signal diversification reduce crowding pressure at fixed capital and marginal information quality? | Paired effect of lower cross-agent forecast correlation on net return, depth and stress loss |
| H6 | Is capacity nonlinear? | Descriptive response surface of strategy-capital dose and liquidity, with uncertainty; capacity only if predeclared threshold actually crossed |

H1 is the principal experiment; H2–H5 are prespecified secondary mechanisms, H6 is a response surface. Exact primary contrasts, time windows, denominators, test family, and multiple-testing treatment must be frozen before locked runs. Null, opposite-sign, mixed, and inconclusive findings are acceptable. Do not encode declining returns, increasing volatility or crash probabilities as functions of adoption. Such effects must emerge from decisions and exchange clearing. Do not call a synthetic return difference an empirically identified market alpha.

## 3. Market design and information structure

### 3.1 Synthetic economy

Single risky asset, nonnegative bounded price tick, fixed circulating shares, cash numeraire, fixed horizon. Use discrete periods and a latent fundamental process in log units, e.g. persistent AR(1) information state and log-fundamental innovations. Specify process, innovation variances, drift, initialization, horizon, price collar and any dividends before results. No dividend in MVP; fundamental process is a valuation anchor, not an injection of cash. Draw exogenous shocks independently of agent actions; price discovery is endogenous. Agents observe only the prior published price, book/auction history, allowed private or public noisy information about the *current* state, and account state. Do not expose future latent innovations, future clearing price, or perfect terminal fundamental except in explicitly labeled oracle diagnostic.

The common informed signal is informative about future fundamental change **by construction** via the persistent current state. The simulation is a theoretical mechanism study, not proof of real-world predictability. Compare with zero-predictability/no-information placebo. Use explicit information timing at each tick and a predeclared signal decay process. Compare price response with a passive or unaffected fundamental benchmark; don't identify fundamental value with an executable price.

### 3.2 Heterogeneous agents

| Agent | MVP rule | Function |
|---|---|---|
| Fundamental value trader | Target position increases with estimated value minus last price, risk-scaled and bounded | Correct mispricing; noisy independent valuations |
| Common-signal trader | Shared noisy signal and fixed mapping to bounded target holdings | Crowded strategy under study |
| Diverse informed trader | Same target mapping and marginal forecast quality, less correlated noise | Matched information-diversity control |
| Momentum trader | Lagged price trend only; bounded target | Endogenous feedback |
| Liquidity supplier | Two-sided price-limited orders around prior reference, inventory skew and resource limits | Supplies endogenous liquidity |
| Noise/liquidity-demand trader | Seeded bounded orders independent of future outcomes | Background activity |
| Passive control | Hold initial position, no discretionary orders | Benchmark, kept comparable across experiments |

Use integer shares/ticks and finite initial endowments for robust accounting. Target positions may be clipped and orders may remain partly or wholly unfilled. No perpetual free liquidity supplier, exogenous forced fill, price-reset-to-fundamental, unlimited balance sheet, or strategy-specific privileged matching. Keep agent count and total initial resources constant in composition experiments. An identified focal informed probe remains unchanged across all adoption levels, including the low-adoption limit; define its contribution to crowding separately.

### 3.3 Exchange — MVP periodic call auction

Choose a uniform-price periodic double auction, not a claimed replica of a specific exchange. At each step:

1. Publish only prior market history and the current permitted information set; update agent views.
2. Agents submit finite good-for-this-auction limit orders (buy/sell, price tick, quantity, unique agent/order ID). Account-level reservation checks prevent cash overcommitment, share oversell, and self-trading. A dealer with both sides must submit non-crossing limits and separately reserve resources.
3. For every feasible candidate price tick at submitted limits (plus previous price), compute eligible buy/sell volumes after self-trade prevention. Select price maximizing executable volume, then minimizing absolute imbalance, then minimizing distance to previous price; deterministic lower-price final tie. Validate optimization against brute-force tiny books. If self-crossing orders are prohibited, document exact rule; no latent side cancellations after viewing the clearing result. Use deterministic price priority, then seeded or FIFO tie-breaking fixed before outcomes, and match executable orders at the single clearing price. Prevent trading against oneself. For no executable volume, no trade; retain previous marked price and flag staleness. Define candidate price collar and reject out-of-range orders, do not clip outcomes to hide instability.
4. Settle each buy/sell pair with equal quantity and equal clearing price, debit fees to explicit fee-sink cash if enabled; update signed cash, shares, reservations and trade ledger. Expire all unfilled auction orders.
5. Publish clearing result, residual order quantities, executable depth and imbalance; compute mark-to-market state. No fixed exogenous price impact coefficient drives the primary exchange. Realized price impact is the consequence of clearing finite supply and demand.

A one-step decision-to-match latency and longer lag sensitivities may be added with explicit order expiry, reservation and stale information rules; do not call the periods milliseconds without calibration. Call auction depth metrics are indicative submitted-book liquidity, not real continuous-market spreads/queues. Use distinct secondary continuous-order-book extension only after the auction passes all invariants.

## 4. Capital and crowding identification

### Experiment A — Adoption at fixed capital

Baseline propose 100 agents, fixed total starting cash and shares, one focal informed probe, fixed liquidity suppliers and background agents. Define an eligible active cohort; vary the fraction assigned to the common informed strategy (e.g. 0, 10, 25, 50, 75, 90, 100% of eligible cohort, deterministic rounding disclosed), reassign remaining eligible agents to a predeclared diverse-informed alternative. Keep each reassigned agent's initial endowment, decision frequency, risk limit and signal marginal quality fixed. The focal probe and fixed background groups stay constant. Preserve all assigned-agent and dollar-equity weights, report realized exposure and concentration rather than assume assigned adoption equals actual ownership. A separate alternative reallocation to passive/noise agents is a sensitivity, not a primary control because it changes demand composition.

### Experiment B — Information correlation at fixed strategy capital

Use a normalized noise construction `eps_i = sqrt(rho)*z_common + sqrt(1-rho)*z_i`, where each standard normal component is independent and keyed by time/agent. Every informed agent receives the same latent signal plus noise of fixed marginal variance. Vary rho in {0,.25,.5,.75,1}. Component forecast quality does not mechanically change with rho; total information available to the market can change and must be acknowledged. Report realized forecast correlation and position correlation. This isolates a synchronization channel distinct from total capital. Adoption controls and rho manipulations are deliberately separate contrasts; don't assert independent causal channels if interacting.

### Experiment C — Capacity at fixed adoption

Vary strategy cohort initial equity budget relative to fixed background resources (proposed multipliers .5,1,2,4); explicitly state whether scaling cash and shares jointly increases aggregate market endowment, or reallocates ownership at fixed supply and total wealth. Default reallocation of cash and shares from a passive funding pool, capped by availability; inventory and equity conservation verified. Use fixed focal capital and strategy parameters, report total initial supply/wealth across cells. Compare alternative budget regimes separately. No capacity definition based on a cherry-picked return crossing; predefine net focal excess-return cutoff and report crossing only if observed between tested points with appropriate uncertainty. Report monotonicity failures. No extrapolation outside grid.

### Experiment D — Shock and leveraged fire sales

Initially run unlevered long-only to validate the primary model. Then add a separate margin-enabled mode with explicit lender account and liabilities. At initialization or approved borrowing, transfer cash from finite lender to borrower and increase debt; liability is lender asset. No free money. Restrict shares nonnegative (no short lending MVP). Margin equity = cash + marked shares − debt; specify maintenance margin floor, collateral/risk rule and insolvency threshold. On breach after a mark, queue liquidation orders for next auction, use bounded aggressive limits, and apply actual matched proceeds to debt repayment under explicitly fixed priority. Unfilled balances remain outstanding, not instantly liquidated. At default freeze new discretionary orders, track unpaid debt and lender loss as a dated ledger event (write-off reduces borrower debt and lender asset equally; do not discard shares/cash). Stop or resolve insolvent state according to fixed protocol; no hidden recapitalization. Test all accounting identities including fees, debt and defaults.

Use fixed adverse exogenous fundamental shock time and magnitude in standard-deviation units, e.g. ±2,4,6 sigma and no-shock, paired by seed and with/without leverage. Primary contrast is difference-in-differences at fixed shock: `(DD_high_crowd,lev − DD_low_crowd,lev) − (DD_high_crowd,unlev − DD_low_crowd,unlev)`; freeze comparable initial equity/asset supply and measure both realized exposures. Separate exogenous value fall from endogenous price overshoot; no assumption that a margin cascade occurs. Count sequential forced dispositions, margin triggers, nonfills, depth depletion, defaults and recovery; cascade definition (e.g. new margin breaches in consecutive periods following initial trigger) frozen in advance. Include margin disabled, no-shock, same-shock diversified control and deep-liquidity counterfactual. If the mechanism cannot occur within valid constraints, report that, do not insert ad hoc liquidation-price penalties.

## 5. Experiment governance, calibration and statistics

Phase 0: verify literature on endogenous market simulators, crowded trades, strategy capacity, market impact and leverage-induced fire sales. Inspect original open-source projects (ABIDES and relevant order-book frameworks) through their official docs/licenses; distinguish conceptual overlap from copied implementation. Cite verified primary papers; no claiming literature novelty before review. Build from original specification or reuse only compatible licensed components with attribution. Freeze `DESIGN.md`, `ARCHITECTURE.md`, YAML configs, definitions and hash manifests before locked evaluation; independent read-only design audit.

- Development seeds 0–49 for debugging/stability; validation 50–99; locked seeds 100–299 (proposed minimum 200 paired market paths per primary cell). Freeze exact budgets and any reduced grid prior to evaluation, after performance profiling; never select or exclude seeds from outcome attractiveness. Keep separate RNG namespaces for common fundamentals, agent noise, tie-breaks, activation, parameters/shocks, with keys by seed/step/agent so changes in number of calls do not alter exogenous shocks. Common random numbers yield paired comparable *exogenous* paths across treatments; endogenous prices may legitimately differ.
- Suggested T=1,000 auction steps after 100-step warmup; warmup accounting and initial equity reference must be defined consistently. Freeze market scale, all parameters, primary thresholds, active cohort, baseline price/reference, collars, scenario grid and reporting units before validation/locked runs. Use developer sanity checks for clearing/trading/positive information and feasible market activity, not covert fitting to desired crowding effects. If validation fails, record amendment and disjoint new locked seeds before use.
- Primary 7-point adoption sweep crossed with baseline signal correlation setting, with targeted secondary rho/capital/liquidity/shock interactions; avoid full Cartesian explosion. Publish all registered feasible cells and excluded cells with reasons. Report run counts, no-trade paths, failures and numerical instability. No silent dropping bankrupt paths or illiquid no-trade periods; marked equity uses stale last price with explicit staleness and separate fundamental reference. If a failure invalidates a result, suppress pooled claim and report failure counts. Do not mechanically use generic annualization on abstract auction ticks.
- Unit of uncertainty is independent market seed, not agent, trade, tick or related scenario. Paired bootstrap resample seed differences (e.g. 5,000 resamples, fixed RNG); report effect sizes/95% intervals, seed distributions, MCSE and predeclared multiplicity correction (Holm for secondary confirmatory synthetic contrasts). No empirical significance claim. For nonlinear threshold crossing, provide grid resolution and uncertainty and report undefined if absent. Stress-event probability curves use seed-level intervals and zero-event limits. No tuning after locked outcomes; preserve originals, disclose any corrected-spec rerun and spent locked set.
- Optional empirical anchoring only if lawful currently accessible data and distinct development source exist. Descriptive distributions (returns, spreads/depth, volumes, autocorrelation, kurtosis, impact proxies) can inform parameter ranges but not calibrate investor strategy labels or true crowding. No claims that stylized moments alone validate economics. No live A12/E3 data access, network dependency in MVP, or paid data. If unavailable, publish synthetic-only research clearly.

## 6. Required metrics and invariants

| Dimension | Metrics |
|---|---|
| Focal strategy | Marked net return, passive paired excess return, gross/net USD, trade turnover, fee and financing costs, bounded risk exposure, drawdown, downside loss |
| Execution | Signed arrival shortfall (buy fill minus prior reference, reverse sign for sell), fill quantity-weighted average and unfilled desired quantity; realized spread proxies and trading cost; nonfill separately (never silently drop) |
| Market quality | Auction volume, executable volume/imbalance, indicative spread/depth, stale-price frequency, price/fundamental error, return volatility, realized response to exogenous innovations |
| Crowding | Assigned and realized strategy-capital share, position correlation, signed demand correlation, position concentration/HHI, co-movement, strategy turnover |
| Stress | Peak-to-trough drawdown, overshoot relative to fundamental path, forced-sell volume, margin triggers, defaults/unpaid debt, recovery time (right-censored if unrecovered) |

Signal-life estimation: compute paired response to predeclared standardized latent-information innovations on the same market-seed counterfactual; conditional projection or impulse-response contrast with fixed horizon. Define half-response using predeclared long-horizon response and first crossing in same direction; undefined for near-zero, reversal or no crossing, report counts and full curve. Do not equate faster price discovery with shorter executable alpha half-life; separately measure focal forward payoff.

Conservation: cash across traders+lender+fee sink equals initial cash except explicitly logged external transfers; shares sum to fixed issue, never negative in long-only mode; total debt equals lender loans; each trade transfers identical cash before fees and identical shares; total marked market wealth changes only via mark changes, fees transferred within system, explicitly logged funding/default entries. Reconcile at every step and end; integer cents/ticks and shares preferred, explicit float tolerances if needed. Never credit unfilled orders or force terminal liquidation without matching; mark terminal at last valid price, report inability to liquidate. Reconcile signed P&L, notional, fees, debt and final inventory from ledger independently. Test price-time ordering, tie cases, partial fills, self-trade, bankrupt collateral, no trade, reservation, stale prices, reproducibility, future perturbations, fixed total resources, false-positive placebo and direct brute-force auction comparison.

## 7. Engineering and architecture

```text
configs + keyed random streams
        │
fundamental process ──► information generator ──► agent policies
                                                      │ orders
                                                      ▼
                                      deterministic double auction
                                                      │ fills/rejections
                                                      ▼
                                        cash/share/credit ledger
                                                      │ state history
                                                      ▼
                          metrics, paired experiments, stress diagnostics
                                                      │
                             aggregate result checks, figures, dashboard
```

Proposed repo: `src/crowding/{market,auction,ledger,agents,signals,credit,experiments,metrics}.py`, `configs/`, `scripts/`, `tests/`, `reports/`, `dashboard/`, `results/`. Python 3.12, NumPy, pandas, matplotlib, optional Streamlit; pin dependencies, lint, types, CI. Start transparent reference implementation; profile before optimization; vectorized or compiled fast path only if bitwise or tolerance-equivalent to reference on fixtures. Use deterministic minimal configs; require `make demo` (or one Python command), synthetic run <60s after install on ordinary laptop (measure actual), independent offline aggregate checker, full experiment runner with chunk checkpoints, unique output paths, hashes, runtime and peak memory. Store private/full ledgers locally if large; publish reproducible synthetic fixture traces and aggregate CSV/JSON, not private market data. Test clean checkout and no-network execution after installation. Complete provenance: git hash, config hash, seed list, software versions, data source/assumption manifest, audit findings and status.

## 8. Product and research deliverables

Dashboard (not a trading interface) with aggregate paths or small public synthetic demos: (1) adoption dose vs focal excess return with intervals; (2) crowding vs liquidity and break-even/capacity surface, show undefined threshold; (3) common signal/price/fundamental response curves; (4) synchronized positioning and execution shortfall; (5) stressed and matched unlevered price/position paths, forced-sale and default timeline; (6) table of predeclared comparisons and risk/return; (7) explanatory agent/clearing visualization. Controls for registered scenarios, seed demo, correlation, leverage and liquidity; no selective optimization based on results or user-facing live profit claims. Plot real outputs only; display missing data and scenario limits, identify synthetic values. Separate stored results from interactive sandbox runs.

Formal 8–12 page research-paper-style manuscript (Markdown source; PDF optional): abstract, motivation, verified literature, model and auction, information boundary, matching controls, accounting, hypothesis results, mechanism ablations, robustness, limitations, reproducibility and citations. README answers question, key evidence (including nulls), plot, architecture, 2-minute quickstart, related repos, license and audit. Include interview guide explaining clearing math, contrasts, why crowding is endogenous, cash conservation, common-random-number discipline, what could falsify findings, and what evidence is *not* real-world. No fabricated numerical findings or claims of personal authorship beyond work actually performed. MIT for original code unless incompatible dependencies require otherwise; document licenses and attributions.

## 9. Execution gates and milestones

| Phase | Deliverable and hard gate | Approximate effort |
|---|---|---|
| 0 | Related work; original design and immutable hypothesis/config freeze; independent pre-run review | 1–2 h |
| 1 | Exchange + accounting reference engine; exact tiny-auction and conservation tests; causal clocks | 3–6 h |
| 2 | Agent population, signal generation, adoption/rho experiments; smoke stress, profile | 3–6 h |
| 3 | Credit/lender/forced liquidation, stress and capacity experiments; test defaults/unfilled path | 3–6 h |
| 4 | Frozen validation and locked paired runs; complete registered outputs, inference and independent code/ledger audit | 2–6 h + compute |
| 5 | Dashboard, figures, formal paper, README, clean clone CI, interview guide and publication | 3–6 h |
| 6 (optional) | Fresh external anchoring; multi-asset or continuous LOB extension; separate protocol | Days/weeks |

Indicative 15–32 hours of engineering/research, subject to profiling and feasibility. Local CPU and synthetic data: $0 incremental paid budget, not electricity/storage/account usage. No paid or live trading services. If computational cost is high, reduce exploratory grid before freeze or optimize after profiling; never alter locked seed count after observing results. Existing A12/E3 schedules untouched. User approves independent audit and publication after quality gates; no unnecessary approvals for local compute. Do not claim background work has started if no process is running. Report actual progress, elapsed time, blockers, failures and next milestones; use separate local commits after phases and publish only audited work. If GitHub auth blocks publication, preserve exact commits and request the user push; don't bypass access controls.

### Definition of done

- Original functioning price-forming market with auditable settlement and explicit finite resources.
- Development, validation and locked protocols and result lineage preserved; locked runs not tuned after outcomes.
- Adoption, correlation, capacity, margin/shock and placebo experiments run as frozen or transparently blocked; all outcomes, including null and negative, published with effect sizes and intervals.
- Independent technical review verifies ledger, clearing, causal information, RNG, matching controls, stress accounting and results; no unresolved material defect in promoted claims.
- Reproducible demo/figures, clean tests, lint/type checks, data-free dashboard, research paper, concise interview guide, license and CI.
- Clear boundary: this is a synthetic mechanism laboratory, not a validated executable edge or a demonstration of actual systemic contagion. No empirical claims without genuinely new data/protocol.

**Success is not proving that crowding destroys alpha. Success is building a model capable of producing a falsifiable answer, explaining the mechanism, and honestly reporting when the hypothesis fails.**
