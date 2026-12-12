import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="UAE Sales & Commission Tracker", layout="wide")
st.title("Enterprise Sales & Commission Performance Dashboard")
st.caption("Interactive tracker for monthly revenue targets, deal pipelines, and commission payouts (AED)")

data = pd.DataFrame({
    "Month": ["Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
    "Target_AED": [120000, 120000, 130000, 130000, 150000, 150000],
    "Achieved_AED": [115000, 132000, 128000, 145000, 162000, 174000],
    "Deals_Closed": [14, 17, 16, 19, 22, 24]
})

data["Attainment_%"] = (data["Achieved_AED"] / data["Target_AED"] * 100).round(1)
data["Commission_AED"] = np.where(
    data["Achieved_AED"] >= data["Target_AED"],
    data["Achieved_AED"] * 0.08,
    data["Achieved_AED"] * 0.05
).round(2)

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total 6-Month Revenue", f"AED {data['Achieved_AED'].sum():,.0f}")
col2.metric("Average Target Attainment", f"{data['Attainment_%'].mean():.1f}%")
col3.metric("Total Deals Closed", int(data["Deals_Closed"].sum()))
col4.metric("Total Commission Earned", f"AED {data['Commission_AED'].sum():,.0f}")

st.subheader("Monthly Target vs. Achieved Revenue (AED)")
st.bar_chart(data.set_index("Month")[["Target_AED", "Achieved_AED"]])

st.subheader("Detailed Monthly Performance Breakdown")
st.dataframe(data, use_container_width=True)
