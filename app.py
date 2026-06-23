import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="NeuralRetail AI",
    page_icon="🧠",
    layout="wide"
)

st.title("🧠 NeuralRetail")
st.subheader("AI-Powered Retail Analytics Platform")

uploaded_file = st.file_uploader(
    "📂Upload Dataset",
    type=["csv", "xlsx"]
)

if uploaded_file:

    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)
    else:
        df = pd.read_excel(uploaded_file)

    st.session_state["data"] = df

    st.success("Dataset uploaded successfully.")

    st.subheader("Dataset Preview")
    st.dataframe(df.head())

    columns = df.columns.tolist()

    st.subheader("Column Mapping")

    date_col = st.selectbox(
        "Select Date Column",
        columns
    )

    sales_col = st.selectbox(
        "Select Sales Column",
        columns
    )

    customer_col = st.selectbox(
        "Select Customer Column",
        columns
    )

    product_col = st.selectbox(
        "Select Product Column",
        columns
    )

    quantity_col = st.selectbox(
        "Select Quantity Column",
        columns
    )

    if st.button("Save Mapping"):

        st.session_state["date_col"] = date_col
        st.session_state["sales_col"] = sales_col
        st.session_state["customer_col"] = customer_col
        st.session_state["product_col"] = product_col
        st.session_state["quantity_col"] = quantity_col

        st.success("Mapping saved successfully.")


else:
    st.info("Upload a retail dataset.")

st.warning("""
⚠ Important: NeuralRetail requires a retail or sales dataset containing the following information.

Required Business Fields:

📅 Date Information
   Examples: Date, Order Date, Invoice Date

💰 Sales or Revenue Information
   Examples: Sales, Revenue, Amount, Total Sales

👤 Customer Information
   Examples: Customer, Customer Name, Sales Person, Client

📦 Product Information
   Examples: Product, Item, Product Name, Category

📊 Quantity Information
   Examples: Quantity, Units Sold, Boxes Shipped, Stock

If your dataset does not contain these business fields, some modules such as Forecasting, Churn Analysis, or Inventory Optimization may not work properly.
""")

st.markdown("---")

st.subheader("📘 Column Mapping Guide")

st.info("""
Column mapping tells the application which columns in your dataset represent
important business information.

Select the column that best matches each field below.
""")

mapping_data = {
    "Application Field": [
        "Date Column",
        "Sales Column",
        "Customer Column",
        "Product Column",
        "Quantity Column"
    ],
    "Purpose": [
        "Transaction or order date",
        "Revenue or sales amount",
        "Customer or salesperson name",
        "Product name or item",
        "Units sold or quantity"
    ],
    "Example Names": [
        "Date, Order Date, Invoice Date",
        "Sales, Revenue, Amount",
        "Customer, Sales Person, Client",
        "Product, Item, Product Name",
        "Quantity, Units, Boxes Shipped"
    ]
}

st.table(mapping_data)

st.markdown("""
### Example Dataset Mapping

| Dataset Column | Map To |
|---------------|---------|
| Sales Person | Customer Column |
| Product | Product Column |
| Date | Date Column |
| Amount | Sales Column |
| Boxes Shipped | Quantity Column |

---

### Why Column Mapping?

✅ Works with any retail dataset.

✅ Prevents column errors.

✅ Makes the dashboard reusable.

✅ Allows users to upload their own datasets.

✅ Similar to Power BI and Tableau data mapping.
""")