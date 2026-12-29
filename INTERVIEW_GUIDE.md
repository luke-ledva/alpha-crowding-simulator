# Explain the research in an interview

**30 seconds:** I built a synthetic market where 60 agents submit orders and prices emerge from finite supply and demand. I varied common information, capital and leverage over 6,000 matched-seed paths. The focal strategy earned more, not less, as signals synchronized, despite higher execution costs. I then identified a key limitation: deterministic same-price priority favors this focal agent. I would test that interaction on fresh seeds before claiming a broad crowding effect.

**Mechanism:** At each feasible tick compute executable volume min(total bids eligible, total asks eligible); maximize volume, then minimize imbalance and distance from previous mark. Allocate cheaper sells/higher buys first, then ID. A price exists only because orders crossed. Nontrades retain last mark. Integer ledger conserves cash including lender/fee sink and all shares; lender loan assets equal borrower debt.

**Information:** agents see noisy current state and prior price, not future increments. Keyed RNG means same exogenous paths across cells. The shared latent component makes forecasts informative by construction; no real predictive signal is asserted.

**Why a negative result matters:** H1 and H2 opposite, H3 aligned, H4 inconclusive, H5 duplicates H1 in reverse, H6 undefined. A priori design makes this a legitimate falsification of the proposed model-specific prediction. The data are synthetic and the pilot revealed priority as a potential explanation, not an identified causal mechanism.

**What would falsify the interpretation?** Randomize focal ID, measure all informed agents, vary order price resolution and dealer liquidity, fresh seeds under frozen contrasts. Examine whether H1 survives removal of priority. Do not reuse the locked sample for new confirmatory inference.

**What I'd never claim:** annualized or realizable alpha, empirical contagion, market-calibrated capacity, superior strategy, or independent implementation of established published models without acknowledgment. Be specific about AI assistance and which decisions you can independently explain.
