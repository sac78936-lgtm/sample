
import streamlit as st
import pandas as pd

st.set_page_config(page_title="Silicon SCRM ML Dashboard", layout="wide")

st.title("Silicon Supply Chain Risk Management (ML Project)")

st.markdown("""
This dashboard demonstrates:
- Silicon price risk analysis
- Supply disruption risk scoring
- Inventory optimization concept
""")

uploaded = st.file_uploader("Upload silicon_daily_prices.csv", type=["csv"])

if uploaded:
    df = pd.read_csv(uploaded)
    st.subheader("Raw Data Preview")
    st.dataframe(df.head())

    if 'Price' in df.columns:
        st.subheader("Price Trend")
        st.line_chart(df['Price'])

    st.subheader("Risk Insight (Demo)")
    st.info("High volatility periods indicate elevated supply chain risk.")

st.markdown("---")
st.caption("MEGA ML Project – Silicon Commodity SCRM")
