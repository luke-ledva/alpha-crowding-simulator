# Architecture and causality

    scenario + keyed random innovations
              │
      latent current state → noisy agent views
              │                   │
      prior price + ledger → finite limit orders
                                  │
               integer uniform-price double auction
                                  │
                      exact cash/shares settlement
                                  │
               repayment, default, margin latch
                                  │
                      mark, metrics, next tick

- `market.py`: scenario manifest, state process, distinct policy rules, vectorized independent paths, metrics.
- `auction.py`: sorted cumulative supply/demand, lexicographic clearing objective, allocation by limit then ID.
- `ledger.py`: cash, collateral, finite credit, fee sink, repayment, loss and invariant checks.
- `run_experiments.py`: one unique directory per split, partial per-cell checkpoint CSV (not resume), paired seed inference, provenance hashes.
- `demo.py`: development seed fixture and independent scalar price/priority/ledger reconstruction.
- `check_results.py`: offline published-result reconciliation; no new market run.
- `figures.py` and dashboard: deterministic display of stored outputs; no trading endpoints.

Within each period, decisions use prior market marks and current noisy permitted information. Current fundamental increment is already realized; no subsequent innovation is observable. Market prices are only created by feasible crossing orders. Margin triggers follow marking and affect the next auction; the lender and fee sink do not trade. Shares and total cash (including lender/sink) are conserved; debt and lender loans reconcile; nonfilled orders expire. No forced transfer at terminal time.

Vectorization is over separate worlds, not a pooled market. Seeds are independent units; sharing seed/channel streams across scenarios reduces difference variance. Memory is bounded by the batch of paths per cell; no full locked order ledger stored. The public development fixture retains every order side and ledger state. All locked cells use identical frozen engine code.
