import streamlit as st
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
import plotly.express as px

st.title("👥 Customer Segmentation")

required = [
    "data",
    "customer_col",
    "sales_col",
    "quantity_col"
]

for item in required:
    if item not in st.session_state:
        st.warning("Upload dataset and save mapping first.")
        st.stop()

df = st.session_state["data"]

customer_col = st.session_state["customer_col"]
sales_col = st.session_state["sales_col"]
quantity_col = st.session_state["quantity_col"]

customer = df.groupby(customer_col).agg({
    sales_col:"sum",
    quantity_col:"sum"
})

scaler = StandardScaler()

scaled = scaler.fit_transform(customer)

model = KMeans(
    n_clusters=3,
    random_state=42
)

customer["Cluster"] = model.fit_predict(scaled)

st.dataframe(customer)

fig = px.scatter(
    customer,
    x=quantity_col,
    y=sales_col,
    color="Cluster"
)

st.plotly_chart(
    fig,
    use_container_width=True
)