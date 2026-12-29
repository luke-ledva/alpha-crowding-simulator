# Alpha Crowding Simulator

**When everyone trades the same signal, who captures the return?**

An original synthetic market laboratory for endogenous price discovery, shared signals, capacity, execution costs and funding stress. Rather than impose price impact or declining alpha, heterogeneous agents submit finite orders to an integer-tick exchange and determine clearing prices themselves.

**Result:** synchronization improved the focal strategy's modeled excess return by **25.55 percentage points** (95% paired interval 23.62–27.65), opposite the registered hypothesis, while increasing execution shortfall. The focal agent has first ID priority at equal limit prices: a plausible model-specific advantage that prevents a general statement about crowded strategies. This is a synthetic counterfactual, **not observed or tradeable alpha**.

![Registered experiments](reports/figures/research_overview.png)

| Research scope | Outcome |
|---|---|
| 30 scenarios × 200 paired seeds | 6,000 locked synthetic paths |
| Adoption and forecast correlation | Nonmonotonic across rho; H5 duplicates H1 in reverse |
| Execution costs | Higher at full synchronization |
| Leverage × crowding shock | +4.11 pp drawdown interaction; interval spans zero |
| Capacity | No registered break-even crossing |
| No-information placebo | Negative mean excess at both adoption endpoints |

## Run locally

Python 3.12; no external market data, keys or paid services.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
pip install '.[dev]'
make test lint types
make demo verify
make dashboard
```

Demo independently reconstructs the integer auction and settlement over 350 auctions. The dashboard uses archived locked aggregates and a public development fixture, not a trading system. To reproduce the original locked experiment separately (new directory, not a fresh holdout):

```bash
python scripts/run_experiments.py --split locked --out data/reproduction
python scripts/check_results.py --out data/reproduction
```

## What makes this different?

Historical replay holds the historical market path fixed. Here the orders form the price, and the price alters subsequent risk, order flow and margin calls. Absolute conservation of cash and shares, finite lender balance, deterministic matching, and predeclared counterfactuals make the mechanism inspectable. The project complements the author's order-book execution, adaptive market-making and alpha half-life research: move from simulated execution against a market to a market that reacts to its participants. It does not compete with universal backtest libraries or claim novel academic theory.

## Research and engineering

- [Registered design](DESIGN.md) · [PRD](PRD.md) · [literature](LITERATURE.md)
- [Results](reports/RESULTS.md) · [manuscript](reports/RESEARCH_PAPER.md) · [audit](AUDIT.md)
- [Architecture](ARCHITECTURE.md) · [data dictionary](DATA_DICTIONARY.md) · [interview guide](INTERVIEW_GUIDE.md)
- `src/crowding/`: NumPy batched market, integer auction, settlement ledger
- `results/locked/`: seed metrics, response curves, selected price paths, hashes
- `results/dev_demo/`: full audited synthetic fixture; `results/validation_gate/`: validation provenance
- `scripts/`: experiment runner, reconciliation, demo, and figures

MIT licensed original implementation; third-party dependencies retain their own licenses. No external simulator code copied. AI-assisted implementation and independent agent reviews; research design, interpretation and model limitations are explicitly documented.
