"""Offline research dashboard, backed only by archived synthetic outputs."""

from pathlib import Path

import numpy as np
import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parents[1] / "results"
st.set_page_config(page_title="Alpha Crowding Lab", layout="wide")
st.title("Alpha Crowding Lab")
st.caption("Synthetic call-auction experiments · not a market forecast or trading tool")
summary = pd.read_csv(ROOT / "locked/summary.csv").set_index("scenario")
paths = pd.read_csv(ROOT / "locked/paths.csv")
st.subheader("Locked research")
st.image(str(ROOT.parent / "reports/figures/research_overview.png"))
st.image(str(ROOT.parent / "reports/figures/mechanisms.png"))
st.caption("Capacity: no registered positive-to-nonpositive crossing at either liquidity level.")
st.dataframe(pd.read_csv(ROOT / "locked/hypotheses.csv"), hide_index=True)
scenario = st.selectbox("Registered scenario (includes leverage, correlation and liquidity controls)", summary.index)
row = summary.loc[scenario]
a, b, c = st.columns(3)
a.metric("Focal mean excess", f"{row.excess:.2%}")
b.metric("Mean shortfall (equity bp)", f"{row.shortfall_equity_bps:.1f}")
c.metric("Any margin trigger", f"{row.margin_probability:.1%}")
st.dataframe(row.to_frame("Mean / diagnostic"))
p = paths[paths.scenario == scenario].set_index("tick")
st.caption("Fixed seed 100 with cross-seed mean and 10th/90th percentiles; no selection by outcome.")
st.line_chart(p[["price", "fundamental", "mean_price", "p10", "p90"]])
st.line_chart(p[["forced_qty", "margin_triggers"]])
st.line_chart(p[["called_debt"]])
st.subheader("Development seed 42: exchange and settlement")
with np.load(ROOT / "dev_demo/trace.npz") as demo:
    tick = st.slider("Auction boundary", 1, len(demo["ledger"]), 176)
    trace = demo["ledger"][tick - 1]
    st.write(f"Clearing price: ${demo['price'][tick,0]/100:.2f}")
    table = pd.DataFrame(
        trace,
        columns=[
            "bid_cents",
            "bid_qty",
            "ask_cents",
            "ask_qty",
            "buy",
            "sell",
            "cash_cents",
            "shares",
            "debt_cents",
            "repayment_cents",
            "writeoff_cents",
        ],
    )
    table.index.name = "Agent ID"
    st.dataframe(table)
    st.line_chart(
        pd.DataFrame(
            {"focal shares": demo["ledger"][:, 0, 7], "eligible shares": demo["ledger"][:, 1:31, 7].mean(axis=1)}
        )
    )
st.caption("This fixture is development data, not an extra locked experiment.")
