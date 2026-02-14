import streamlit as st
import pandas as pd
import plotly.express as px

# Page settings
st.set_page_config(page_title="Shopping Dashboard", layout="wide")

# ---------- Black & White Star Animation Theme ----------
st.markdown("""
<style>

/* Dark background */
.stApp {
    background: radial-gradient(circle at top, #111111, #000000);
    color: white;
    overflow: hidden;
}

/* Moving star particles */
.stApp::before {
    content: "";
    position: fixed;
    width: 200%;
    height: 200%;
    background-image: radial-gradient(white 1px, transparent 1px);
    background-size: 50px 50px;
    opacity: 0.07;
    animation: moveStars 80s linear infinite;
}

@keyframes moveStars {
    from { transform: translate(0, 0); }
    to { transform: translate(-400px, -400px); }
}

/* Header */
.main-title {
    font-size:42px;
    font-weight:800;
    text-align:center;
    color:white;
    padding:25px;
    border-radius:15px;
    background: rgba(255,255,255,0.05);
    backdrop-filter: blur(10px);
    margin-bottom:25px;
    border:1px solid rgba(255,255,255,0.1);
}

/* Glass metric cards */
.metric-card {
    background: rgba(255,255,255,0.05);
    padding:25px;
    border-radius:15px;
    text-align:center;
    color:white;
    backdrop-filter: blur(8px);
    border:1px solid rgba(255,255,255,0.1);
    box-shadow:0px 8px 25px rgba(0,0,0,0.6);
    font-size:20px;
}

</style>
""", unsafe_allow_html=True)

# ---------- Header ----------
st.markdown(
    '<div class="main-title">INVENTIVE FUSION<br>Online Shopping Analytics Dashboard</div>',
    unsafe_allow_html=True
)

# ---------- Load Data ----------
data = pd.read_csv("shopping_large_dataset.csv")
data["Revenue"] = data["Quantity"] * data["Price"]
data["Order_Date"] = pd.to_datetime(data["Order_Date"])

# ---------- Sidebar ----------
st.sidebar.header("Filters")

category_filter = st.sidebar.multiselect(
    "Select Category",
    options=data["Category"].unique(),
    default=data["Category"].unique()
)

payment_filter = st.sidebar.multiselect(
    "Select Payment Method",
    options=data["Payment_Method"].unique(),
    default=data["Payment_Method"].unique()
)

filtered_data = data[
    (data["Category"].isin(category_filter)) &
    (data["Payment_Method"].isin(payment_filter))
]

# ---------- Metrics ----------
total_revenue = filtered_data["Revenue"].sum()
total_orders = filtered_data["Order_ID"].nunique()
total_customers = filtered_data["Customer_ID"].nunique()

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(
        f"<div class='metric-card'><h2>₹{int(total_revenue)}</h2><p>Total Revenue</p></div>",
        unsafe_allow_html=True
    )

with col2:
    st.markdown(
        f"<div class='metric-card'><h2>{total_orders}</h2><p>Total Orders</p></div>",
        unsafe_allow_html=True
    )

with col3:
    st.markdown(
        f"<div class='metric-card'><h2>{total_customers}</h2><p>Total Customers</p></div>",
        unsafe_allow_html=True
    )

st.divider()

# ---------- Top Products ----------
st.subheader("Top Selling Products")
top_products = (
    filtered_data.groupby("Product")["Quantity"]
    .sum()
    .sort_values(ascending=False)
    .reset_index()
)

fig1 = px.bar(
    top_products,
    x="Product",
    y="Quantity",
    color="Product",
    template="plotly_dark"
)
st.plotly_chart(fig1, use_container_width=True)

# ---------- Category Revenue ----------
st.subheader("Category-wise Revenue")
category_sales = (
    filtered_data.groupby("Category")["Revenue"]
    .sum()
    .reset_index()
)

fig2 = px.pie(
    category_sales,
    names="Category",
    values="Revenue",
    hole=0.5
)
st.plotly_chart(fig2, use_container_width=True)

# ---------- Payment Methods ----------
st.subheader("Payment Method Distribution")
payment = (
    filtered_data["Payment_Method"]
    .value_counts()
    .reset_index()
)
payment.columns = ["Payment_Method", "Count"]

fig3 = px.bar(
    payment,
    x="Payment_Method",
    y="Count",
    color="Payment_Method",
    template="plotly_dark"
)
st.plotly_chart(fig3, use_container_width=True)

st.divider()

# ---------- Customer Behavior ----------
st.subheader("Top Customers")
top_customers = (
    filtered_data.groupby("Customer_ID")["Order_ID"]
    .count()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

fig4 = px.bar(
    top_customers,
    x="Customer_ID",
    y="Order_ID",
    color="Customer_ID",
    template="plotly_dark"
)
st.plotly_chart(fig4, use_container_width=True)

# ---------- Time-Based Sales ----------
st.subheader("Daily Revenue Trend")
daily_sales = (
    filtered_data.groupby("Order_Date")["Revenue"]
    .sum()
    .reset_index()
)

fig5 = px.line(
    daily_sales,
    x="Order_Date",
    y="Revenue",
    markers=True,
    template="plotly_dark"
)
st.plotly_chart(fig5, use_container_width=True)

st.divider()

# ---------- Recommendations ----------
st.subheader("Recommended Products")
recommended = top_products.head(3)

for product in recommended["Product"]:
    st.success(f"Recommended: {product}")

# ---------- Inventory Prediction ----------
st.subheader("High Demand Inventory Prediction")
product_demand = (
    filtered_data.groupby("Product")["Quantity"]
    .sum()
    .sort_values(ascending=False)
    .head(5)
)

for product in product_demand.index:
    st.info(f"High Demand: {product}")
