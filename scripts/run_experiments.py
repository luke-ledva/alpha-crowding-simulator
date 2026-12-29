"""Registered synthetic experiments; unique outputs, complete paired paths."""

from __future__ import annotations

import argparse
import hashlib
import json
import platform
import resource
import subprocess
import time
from dataclasses import asdict
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import ttest_1samp

from crowding.market import scenarios, simulate

HORIZONS = (0, 1, 2, 5, 10, 20, 40)


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def interval(x: np.ndarray, draws: np.ndarray) -> tuple[float, float, float]:
    if not np.isfinite(x).all():
        return np.nan, np.nan, np.nan
    lo, hi = np.quantile(x[draws].mean(axis=1), [0.025, 0.975])
    return float(x.mean()), float(lo), float(hi)


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--split", choices=["dev", "validation", "locked"], required=True)
    p.add_argument("--out", type=Path, required=True)
    a = p.parse_args()
    if a.out.exists():
        raise FileExistsError(a.out)
    protocol = json.loads(Path("configs/protocol.json").read_text())
    start, end = protocol[a.split + "_seeds"]
    seeds = list(range(start, end + 1))
    n = len(seeds)
    a.out.mkdir(parents=True)
    began = time.monotonic()
    manifest = [asdict(c) for c in scenarios()]
    (a.out / "scenarios.json").write_text(json.dumps(manifest, indent=2) + "\n")
    bundles = []
    prices = {}
    traces = []
    for cfg in scenarios():
        m, t = simulate(cfg, seeds, protocol["steps"], protocol["warmup"])
        if not np.isfinite(m["excess"]).all() or not np.isfinite(m["drawdown"]).all() or np.sum(m["volume"]) <= 0:
            raise ValueError("validation finite/market-activity gate failed: " + cfg.name)
        df = pd.DataFrame(m)
        df.insert(0, "seed", seeds)
        df.insert(0, "scenario", cfg.name)
        bundles.append(df)
        prices[cfg.name] = t["price"]
        if a.split == "locked":
            for tick in range(protocol["steps"] + 1):
                values = t["price"][tick] / 100
                traces.append(
                    dict(
                        scenario=cfg.name,
                        tick=tick,
                        seed=seeds[0],
                        price=values[0],
                        fundamental=t["fundamental"][tick, 0] / 100,
                        mean_price=float(values.mean()),
                        p10=float(np.quantile(values, 0.1)),
                        p90=float(np.quantile(values, 0.9)),
                        forced_qty=float(t["forced"][tick - 1, 0]) if tick else 0.0,
                        margin_triggers=float(t["triggers"][tick - 1, 0]) if tick else 0.0,
                        called_debt=float(t["called_debt"][tick - 1, 0] / 100) if tick else 0.0,
                    )
                )
        pd.concat(bundles, ignore_index=True).to_csv(a.out / "seed_metrics.csv", index=False)
        print(cfg.name, "finished", flush=True)
    data = pd.concat(bundles, ignore_index=True)
    agg = []
    rng = np.random.default_rng(protocol["bootstrap_seed"])
    draws = rng.integers(0, n, (protocol["bootstrap_draws"], n))
    for name, g in data.groupby("scenario", sort=False):
        row = {"scenario": name, "paths": len(g)}
        for col in g.columns[2:]:
            v = g[col].to_numpy()
            v = v[np.isfinite(v)]
            row[col + "_n"] = len(v)
            row[col] = float(v.mean()) if len(v) else np.nan
            if col in ("excess", "stress_drawdown", "drawdown", "shortfall_equity_bps", "forced_qty"):
                _, lo, hi = interval(g[col].to_numpy(), draws)
                row[col + "_lo"] = lo
                row[col + "_hi"] = hi
                row[col + "_mcse"] = float(v.std(ddof=1) / np.sqrt(len(v))) if len(v) > 1 else np.nan
        row["default_probability"] = float((g.defaults > 0).mean())
        row["margin_probability"] = float((g.triggers > 0).mean())
        row["cascade_probability"] = float((g.cascade_pairs > 0).mean())
        # Wilson score interval (independent seed population; synthetic event only)
        for col in ("default", "margin", "cascade"):
            prob = row[col + "_probability"]
            z = 1.959963984540054
            den = 1 + z * z / n
            ctr = (prob + z * z / (2 * n)) / den
            rad = z * np.sqrt(prob * (1 - prob) / n + z * z / (4 * n * n)) / den
            row[col + "_lo"] = max(0, ctr - rad)
            row[col + "_hi"] = min(1, ctr + rad)
        agg.append(row)
    pd.DataFrame(agg).to_csv(a.out / "summary.csv", index=False)

    def col(name: str, metric: str) -> np.ndarray:
        return data.loc[data.scenario == name].sort_values("seed")[metric].to_numpy()

    res = []
    response = {}
    for adoption in (0, 1):
        base = prices[f"adopt_{adoption}"]
        pulse = prices[f"pulse_{adoption}"]
        v = []
        for h in HORIZONS:
            tick = protocol["pulse_time"] + h + 1
            diff = np.log(pulse[tick] / base[tick]) * 1e4
            v.append(diff)
        response[adoption] = np.stack(v, axis=1)

    def diff(label: str, d: np.ndarray) -> None:
        mean, lo, hi = interval(d, draws)
        pval = float(ttest_1samp(d, 0).pvalue) if d.std() > 0 else (1.0 if d.mean() == 0 else 0.0)
        res.append(
            dict(hypothesis=label, mean=mean, lower=lo, upper=hi, mcse=float(d.std(ddof=1) / np.sqrt(n)), p=pval)
        )

    diff("H1_excess", col("adopt_1", "excess") - col("adopt_0", "excess"))
    diff("H2_early_response_bps", response[1][:, 3] - response[0][:, 3])
    diff("H3_shortfall_equity_bps", col("adopt_1", "shortfall_equity_bps") - col("adopt_0", "shortfall_equity_bps"))
    diff(
        "H4_leverage_drawdown_did",
        (col("stress_1_1", "stress_drawdown") - col("stress_0_1", "stress_drawdown"))
        - (col("stress_1_0", "stress_drawdown") - col("stress_0_0", "stress_drawdown")),
    )
    diff("H5_diversified_excess", col("rho_0", "excess") - col("adopt_1", "excess"))
    df = pd.DataFrame(res)
    df["holm_secondary"] = np.nan
    order = df.index[1:][np.argsort(df.p.iloc[1:].to_numpy())]
    running = 0.0
    for rank, idx in enumerate(order):
        running = max(running, min(1.0, float(df.loc[idx, "p"]) * (len(order) - rank)))
        df.loc[idx, "holm_secondary"] = running
    df.to_csv(a.out / "hypotheses.csv", index=False)
    rows = []
    response_desc = []
    for adoption, x in response.items():
        for j, h in enumerate(HORIZONS):
            mean, lo, hi = interval(x[:, j], draws)
            rows.append(dict(adoption=adoption, horizon=h, response_bps=mean, lower=lo, upper=hi))
        means = x.mean(axis=0)
        valid = means[-1] > 0
        cross = np.flatnonzero(means >= 0.5 * means[-1]) if valid else []
        if len(cross) and np.any(means[: cross[0] + 1] < 0):
            cross = []
        response_desc.append(
            dict(
                adoption=adoption,
                half_horizon=int(HORIZONS[cross[0]]) if len(cross) else None,
                early_ratio=float(means[3] / means[-1]) if valid else None,
            )
        )
    pd.DataFrame(rows).to_csv(a.out / "response.csv", index=False)
    (a.out / "half_response.json").write_text(json.dumps(response_desc, indent=2) + "\n")
    # Seed-level impulse responses make inference independently reproducible without full paths.
    pd.DataFrame(
        [
            dict(adoption=k, seed=s, horizon=h, response_bps=x[i, j])
            for k, x in response.items()
            for i, s in enumerate(seeds)
            for j, h in enumerate(HORIZONS)
        ]
    ).to_csv(a.out / "response_seeds.csv", index=False)
    if traces:
        pd.DataFrame(traces).to_csv(a.out / "paths.csv", index=False)
    info = dict(
        scope="synthetic only",
        split=a.split,
        seeds=seeds,
        scenarios=len(manifest),
        paths=len(data),
        steps=protocol["steps"],
        warmup=protocol["warmup"],
        runtime_seconds=time.monotonic() - began,
        peak_rss_native=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
        platform=platform.platform(),
        python=platform.python_version(),
        numpy=np.__version__,
        pandas=pd.__version__,
        commit=subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip(),
        hashes={
            str(p): sha(p)
            for p in [
                Path("DESIGN.md"),
                Path("configs/protocol.json"),
                Path(__file__),
                *sorted(Path("src/crowding").glob("*.py")),
            ]
        },
    )
    (a.out / "metadata.json").write_text(json.dumps(info, indent=2, allow_nan=False) + "\n")
    print("completed", len(data), "paths", flush=True)


if __name__ == "__main__":
    main()
