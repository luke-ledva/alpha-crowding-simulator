"""Only plot archived locked data; capacity crossings are descriptive."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

ROOT = Path("results/locked")
OUT = Path("reports/figures")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    s = pd.read_csv(ROOT / "summary.csv").set_index("scenario")
    response = pd.read_csv(ROOT / "response.csv")
    paths = pd.read_csv(ROOT / "paths.csv")
    plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "font.size": 10})
    fig, axes = plt.subplots(2, 2, figsize=(11, 8), layout="constrained")
    for prefix, x, ax, label in [
        ("adopt_", [0, 0.1, 0.25, 0.5, 0.75, 0.9, 1], axes[0, 0], "Common-signal fraction (assigned)"),
        ("rho_", [0, 0.25, 0.5, 0.75, 1], axes[0, 1], "Shared noise parameter"),
    ]:
        g = s.loc[["adopt_1" if prefix == "rho_" and v == 1 else f"{prefix}{v:g}" for v in x]]
        ax.errorbar(
            x, 100 * g.excess, yerr=100 * np.stack([g.excess - g.excess_lo, g.excess_hi - g.excess]), marker="o"
        )
        ax.axhline(0, color="grey", lw=0.8)
        ax.set(xlabel=label, ylabel="Focal excess return (%)")
    rows = []
    for d in [4, 12]:
        g = s.loc[["adopt_0.5" if (v, d) == (1, 4) else f"capacity_{v:g}_d{d}" for v in [0.5, 1, 2, 4]]]
        axes[1, 0].errorbar(
            [0.5, 1, 2, 4],
            100 * g.excess,
            yerr=100 * np.stack([g.excess - g.excess_lo, g.excess_hi - g.excess]),
            marker="o",
            label=f"Dealer cap {d}",
        )
        for v, (name, row) in zip([0.5, 1, 2, 4], g.iterrows(), strict=True):
            rows.append(
                {
                    "dealer_cap": d,
                    "capacity": v,
                    "scenario": name,
                    "excess": row.excess,
                    "lower": row.excess_lo,
                    "upper": row.excess_hi,
                }
            )
    axes[1, 0].axhline(0, color="grey", lw=0.8)
    axes[1, 0].set(xlabel="Eligible capital multiplier", ylabel="Focal excess return (%)")
    axes[1, 0].legend()
    for a, g in response.groupby("adoption"):
        axes[1, 1].plot(g.horizon, g.response_bps, marker="o", label=f"Adoption {a}")
        axes[1, 1].fill_between(g.horizon, g.lower, g.upper, alpha=0.15)
    axes[1, 1].set(xlabel="Auctions since pulse", ylabel="Paired log-price response (bp)")
    axes[1, 1].legend()
    fig.suptitle(
        "Crowding changes outcomes, but not always in the predicted direction\n"
        "Synthetic markets · 200 seeds per cell · pointwise 95% intervals"
    )
    fig.savefig(OUT / "research_overview.png", dpi=160)
    plt.close(fig)
    capacity = pd.DataFrame(rows)
    capacity.to_csv(OUT.parent / "capacity.csv", index=False)
    fig, ax = plt.subplots(2, 2, figsize=(11, 8), layout="constrained")
    adoption = [0, 0.1, 0.25, 0.5, 0.75, 0.9, 1]
    g = s.loc[[f"adopt_{x:g}" for x in adoption]]
    ax[0, 0].plot(adoption, g.shortfall_fill_bps, marker="o", label="Per filled reference notional")
    ax[0, 0].set(xlabel="Common-signal fraction", ylabel="Signed execution shortfall (bp)")
    ax[0, 1].plot(adoption, g.position_corr, marker="o", label="Positions")
    ax[0, 1].plot(adoption, g.signal_corr, marker="o", label="Forecasts")
    ax[0, 1].set(xlabel="Common-signal fraction", ylabel="Mean pairwise correlation")
    ax[0, 1].legend()
    for scenario in ["stress_0_0", "stress_0_1", "stress_1_0", "stress_1_1"]:
        p = paths[paths.scenario == scenario]
        ax[1, 0].plot(p.tick, p.price, label=scenario)
        ax[1, 1].plot(p.tick, p.forced_qty.cumsum(), label=scenario)
    ax[1, 0].plot(p.tick, p.fundamental, "k--", alpha=0.65, label="Fundamental")
    ax[1, 0].set(xlabel="Auction", ylabel="Synthetic dollars")
    ax[1, 1].set(xlabel="Auction", ylabel="Cumulative matched forced sales (shares)")
    for a in ax[1]:
        a.axvline(176, color="grey", ls=":")
        a.legend(fontsize=8)
    fig.suptitle("Execution and stress diagnostics · bottom panels: fixed seed 100, not a representative forecast")
    fig.savefig(OUT / "mechanisms.png", dpi=160)
    plt.close(fig)


if __name__ == "__main__":
    main()
