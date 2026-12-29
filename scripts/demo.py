"""Offline one-seed trace and independent auction/ledger reconciliation."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import matplotlib
import numpy as np

from crowding.market import Scenario, simulate

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402


def audit_trace(path: dict[str, np.ndarray]) -> dict[str, int]:
    initial = path["initial_ledger"].astype(np.int64)
    bank = path["bank"].astype(np.int64)
    orders = path["ledger"].astype(np.int64)
    price = path["price"][:, 0].astype(np.int64)
    cash, shares, debt = initial.T.copy()
    count = 0
    for t, step in enumerate(orders):
        bid, bq, ask, aq, buy, sell, actual_cash, actual_shares, actual_debt, repay, writeoff = step.T
        assert np.all(bq * (bid + (bid + 9999) // 10000) <= cash) and np.all(aq <= shares)
        candidates = set(bid[bq > 0]) | set(ask[aq > 0]) | {price[t]}

        def opt(p: int, b=bid, bqty=bq, a=ask, aqty=aq, prev=price[t]):
            btot = bqty[b >= p].sum()
            atot = aqty[a <= p].sum()
            return (-min(btot, atot), abs(btot - atot), abs(p - prev), p)

        best = min(candidates, key=opt)
        vol = -opt(best)[0]
        p = best if vol else price[t]
        assert p == price[t + 1] and buy.sum() == sell.sum() == vol
        assert np.all(buy <= bq) and np.all(sell <= aq) and not np.any((buy > 0) & (sell > 0))
        # Reconstruct price/ID priority with scalar algorithm independent of batch code.
        for bids, qty, filled, is_buy in ((bid, bq, buy, True), (ask, aq, sell, False)):
            left = int(vol)
            expected = np.zeros_like(qty)
            for j in sorted(
                range(len(qty)), key=lambda j, bids=bids, is_buy=is_buy: (-bids[j] if is_buy else bids[j], j)
            ):
                if (is_buy and bids[j] >= p) or (not is_buy and bids[j] <= p):
                    expected[j] = min(left, qty[j])
                    left -= expected[j]
            assert np.array_equal(expected, filled)
        fee = (buy + sell) * ((p + 9999) // 10000)
        cash += (sell - buy) * p - fee - repay
        shares += buy - sell
        debt -= repay + writeoff
        assert (
            np.array_equal(cash, actual_cash)
            and np.array_equal(shares, actual_shares)
            and np.array_equal(debt, actual_debt)
        )
        assert np.array_equal(bank[t + 1], bank[t] + [repay.sum(), -repay.sum() - writeoff.sum(), fee.sum()])
        assert cash.min() >= 0 and shares.min() >= 0 and debt.min() >= 0
        count += int((buy > 0).sum() + (sell > 0).sum())
    return dict(auctions=len(orders), filled_order_sides=count)


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--out", type=Path, default=Path("results/demo"))
    a = p.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    m, t = simulate(Scenario("demo", adoption=1, leverage=True, shock=-0.18), [42], trace=True)
    check = audit_trace(t)
    np.savez_compressed(a.out / "trace.npz", **t)
    summary = dict(
        scope="synthetic development seed 42",
        audit=check,
        return_excess=float(m["excess"][0]),
        forced_qty=float(m["forced_qty"][0]),
    )
    (a.out / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.plot(t["price"][:, 0] / 100, label="Auction price")
    ax.plot(t["fundamental"][:, 0] / 100, label="Latent fundamental")
    ax.axvline(176, color="gray", linestyle="--", label="Shock")
    ax.set(xlabel="Auction boundary", ylabel="Synthetic USD")
    ax.legend()
    fig.tight_layout()
    fig.savefig(a.out / "path.png", dpi=120)
    plt.close(fig)
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
