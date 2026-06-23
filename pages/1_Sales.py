import streamlit as st
import pandas as pd
import plotly.express as px

st.title("📈 Sales Analytics Dashboard")

required = [
    "data",
    "date_col",
    "sales_col"
]

for item in required:
    if item not in st.session_state:
        st.warning("Upload dataset and save mapping first.")
        st.stop()

df = st.session_state["data"]

date_col = st.session_state["date_col"]
sales_col = st.session_state["sales_col"]

df[date_col] = pd.to_datetime(
    df[date_col]
)

col1, col2 = st.columns(2)

col1.metric(
    "Total Revenue",
    f"{df[sales_col].sum():,.0f}"
)

col2.metric(
    "Total Records",
    len(df)
)

sales = (
    df.groupby(date_col)[sales_col]
    .sum()
    .reset_index()
)

fig = px.line(
    sales,
    x=date_col,
    y=sales_col,
    title="Sales Trend"
)

st.plotly_chart(
    fig,
    use_container_width=True
)