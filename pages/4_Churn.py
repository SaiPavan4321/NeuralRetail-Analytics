import streamlit as st
import plotly.express as px

st.title("⚠ Customer Churn")

required = [
    "data",
    "customer_col",
    "sales_col"
]

for item in required:
    if item not in st.session_state:
        st.warning("Upload dataset and save mapping first.")
        st.stop()

df = st.session_state["data"]

customer_col = st.session_state["customer_col"]
sales_col = st.session_state["sales_col"]

customer = (
    df.groupby(customer_col)[sales_col]
    .sum()
    .reset_index()
)

average = customer[sales_col].mean()

customer["Risk"] = customer[
    sales_col
].apply(
    lambda x:
    "High Risk"
    if x < average
    else "Low Risk"
)

st.dataframe(customer)

fig = px.pie(
    customer,
    names="Risk",
    title="Churn Analysis"
)

st.plotly_chart(
    fig,
    use_container_width=True
)