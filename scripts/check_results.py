"""Independent public result reconciliation; no regeneration of locked outcomes."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd


def check(root: Path) -> None:
    meta = json.loads((root / "metadata.json").read_text())
    seeds = meta["seeds"]
    n = len(seeds)
    for name, sha in meta["hashes"].items():
        path = Path(name)
        if path.is_absolute():
            path = Path("scripts") / path.name
        assert hashlib.sha256(path.read_bytes()).hexdigest() == sha, name
    data = pd.read_csv(root / "seed_metrics.csv")
    s = pd.read_csv(root / "summary.csv").set_index("scenario")
    h = pd.read_csv(root / "hypotheses.csv").set_index("hypothesis")
    r = pd.read_csv(root / "response_seeds.csv")
    manifest = json.loads((root / "scenarios.json").read_text())
    assert len(data) == n * len(manifest) == meta["paths"] and not data.duplicated(["scenario", "seed"]).any()
    assert len(s) == len(manifest) == 30 and set(data.scenario) == {x["name"] for x in manifest}
    for name, g in data.groupby("scenario"):
        assert sorted(g.seed) == seeds
        for col in g.columns[2:]:
            assert np.isclose(g[col].mean(), s.loc[name, col], equal_nan=True, atol=1e-10), (name, col)
        assert (g.focal_unfilled_qty == g.focal_desired_qty - g.focal_fill_qty).all()
        assert (g.focal_fill_qty <= g.focal_submitted_qty).all()
    assert data.initial_shares.nunique() == 1 and data.initial_cash.nunique() == 1

    def vals(name: str, col: str) -> np.ndarray:
        return data.loc[data.scenario == name].sort_values("seed")[col].to_numpy()

    def resp(a: int) -> np.ndarray:
        return r.loc[(r.adoption == a) & (r.horizon == 5)].sort_values("seed").response_bps.to_numpy()

    d = {
        "H1_excess": vals("adopt_1", "excess") - vals("adopt_0", "excess"),
        "H2_early_response_bps": resp(1) - resp(0),
        "H3_shortfall_equity_bps": vals("adopt_1", "shortfall_equity_bps") - vals("adopt_0", "shortfall_equity_bps"),
        "H4_leverage_drawdown_did": vals("stress_1_1", "stress_drawdown")
        - vals("stress_0_1", "stress_drawdown")
        - vals("stress_1_0", "stress_drawdown")
        + vals("stress_0_0", "stress_drawdown"),
        "H5_diversified_excess": vals("rho_0", "excess") - vals("adopt_1", "excess"),
    }
    rng = np.random.default_rng(20261228)
    draws = rng.integers(0, n, (5000, n))
    for name, x in d.items():
        a, b = np.quantile(x[draws].mean(axis=1), [0.025, 0.975])
        assert np.allclose([x.mean(), a, b], h.loc[name, ["mean", "lower", "upper"]].astype(float))
    response = pd.read_csv(root / "response.csv")
    for row in response.itertuples(index=False):
        v = r.loc[(r.adoption == row.adoption) & (r.horizon == row.horizon)].sort_values("seed").response_bps.to_numpy()
        assert len(v) == n
        lo, hi = np.quantile(v[draws].mean(axis=1), [0.025, 0.975])
        assert np.allclose([v.mean(), lo, hi], [row.response_bps, row.lower, row.upper])
    print("Checked", len(data), "synthetic market paths, all means, paired bootstrap contrasts and response curves")


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--out", type=Path, default=Path("results/locked"))
    a = p.parse_args()
    check(a.out)


if __name__ == "__main__":
    main()
