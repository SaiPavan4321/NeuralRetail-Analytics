import streamlit as st
import plotly.express as px

st.title("📦 Inventory Optimization")

required = [
    "data",
    "product_col",
    "quantity_col"
]

for item in required:
    if item not in st.session_state:
        st.warning("Upload dataset and save mapping first.")
        st.stop()

df = st.session_state["data"]

product_col = st.session_state["product_col"]
quantity_col = st.session_state["quantity_col"]

inventory = (
    df.groupby(product_col)[quantity_col]
    .sum()
    .reset_index()
)

st.metric(
    "Products",
    inventory.shape[0]
)

st.dataframe(inventory)

fig = px.bar(
    inventory,
    x=product_col,
    y=quantity_col,
    title="Inventory Distribution"
)

st.plotly_chart(
    fig,
    use_container_width=True
)