import pandas as pd
import streamlit as st
from pathlib import Path

st.set_page_config(page_title="Zippto Night Owl", layout="wide")

@st.cache_data
def load():
    return pd.read_csv(Path(__file__).with_name("dashboard_data.csv.gz"))

df = load()
st.title("Zippto Night Owl")
st.caption("Delivered orders. Margin includes rider, packaging, refunds and night store cost.")

for col, label in [("city", "City"), ("band", "Hour band"), ("week", "Week starting"), ("group", "Experiment group")]:
    pick = st.sidebar.multiselect(label, sorted(df[col].unique()))
    if pick:
        df = df[df[col].isin(pick)]

if df.empty:
    st.warning("No orders match these filters.")
    st.stop()

def summary(d, by):
    g = d.groupby(by)
    t = g.agg(Orders=("order_id", "size"), GMV=("gmv", "sum"), AOV=("gmv", "mean"),
              Margin_per_order=("margin", "mean"), On_time_pct=("on_time", "mean"))
    per = d.groupby([by, "customer_id"]).size()
    t["Repeat_rate_pct"] = per.gt(1).groupby(level=0).mean() * 100
    t["On_time_pct"] *= 100
    return t.round(2)

k = st.columns(6)
k[0].metric("Orders", f"{len(df):,}")
k[1].metric("GMV", f"₹{df.gmv.sum() / 1e7:.2f} Cr")
k[2].metric("AOV", f"₹{df.gmv.mean():.0f}")
k[3].metric("Margin / order", f"₹{df.margin.mean():.2f}")
k[4].metric("Repeat rate", f"{df.customer_id.value_counts().gt(1).mean():.1%}")
k[5].metric("On-time", f"{df.on_time.mean():.1%}")

st.subheader("Weekly margin per order by hour band")
st.line_chart(df.pivot_table(index="week", columns="band", values="margin", aggfunc="mean"))

st.subheader("By city (drill down below)")
st.dataframe(summary(df, "city"))
city = st.selectbox("City", sorted(df.city.unique()))
in_city = df[df.city == city]
st.dataframe(summary(in_city, "store_id"))
store = st.selectbox("Store", sorted(in_city.store_id.unique()))
st.caption("First 500 orders for this store")
st.dataframe(in_city[in_city.store_id == store].head(500), hide_index=True)
