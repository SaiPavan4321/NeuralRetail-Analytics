import streamlit as st
import pandas as pd
from prophet import Prophet

st.title("📊 Demand Forecasting")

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

sales = (
    df.groupby(date_col)[sales_col]
    .sum()
    .reset_index()
)

sales.columns = ["ds", "y"]

model = Prophet()

model.fit(sales)

future = model.make_future_dataframe(
    periods=30
)

forecast = model.predict(future)

st.dataframe(
    forecast[["ds", "yhat"]].tail(30)
)

fig = model.plot(forecast)

st.pyplot(fig)