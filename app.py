
import streamlit as st
import pandas as pd
import plotly.express as px

# Page configuration
st.set_page_config(
    page_title="Clothing Sales Analytics",
    page_icon="👕",
    layout="wide"
)

# Load dataset
@st.cache_data
def load_data():
    df = pd.read_csv("cleaned_clothing_sales.csv")
    df["Order_Date"] = pd.to_datetime(df["Order_Date"])
    return df

df = load_data()

# Dashboard heading
st.title("👕 Clothing Brand Sales Analytics Dashboard")
st.markdown(
    "Analyze sales performance, products, cities and customer segments."
)

st.divider()

# Sidebar
st.sidebar.title("Dashboard Filters")

# City filter
cities = ["All"] + sorted(df["City"].dropna().unique().tolist())
selected_city = st.sidebar.selectbox("Select City", cities)

# Category filter
categories = ["All"] + sorted(
    df["Product_Category"].dropna().unique().tolist()
)
selected_category = st.sidebar.selectbox(
    "Select Product Category", categories
)

# Segment filter
segments = ["All"] + sorted(df["Segment"].dropna().unique().tolist())
selected_segment = st.sidebar.selectbox(
    "Select Customer Segment", segments
)


# Date Range Filter
valid_dates = df["Order_Date"].dropna()

min_date = valid_dates.min().date()
max_date = valid_dates.max().date()

selected_dates = st.sidebar.date_input(
    "Select Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

# Apply filters
filtered_df = df.copy()

if selected_city != "All":
    filtered_df = filtered_df[
        filtered_df["City"] == selected_city
    ]

if selected_category != "All":
    filtered_df = filtered_df[
        filtered_df["Product_Category"] == selected_category
    ]

if selected_segment != "All":
    filtered_df = filtered_df[
        filtered_df["Segment"] == selected_segment
    ]


# Apply date filter
if len(selected_dates) == 2:
    start_date, end_date = selected_dates

    filtered_df = filtered_df[
        filtered_df["Order_Date"].notna()
        & (filtered_df["Order_Date"].dt.date >= start_date)
        & (filtered_df["Order_Date"].dt.date <= end_date)
    ]


# Exclude records with invalid sales inputs from revenue KPIs
valid_sales = filtered_df[
    filtered_df["Units_Sold"].notna()
    & filtered_df["Unit_Price"].notna()
    & filtered_df["Discount_%"].between(0, 1)
    & (filtered_df["Units_Sold"] > 0)
]

# KPI calculations
total_revenue = valid_sales["Sales_Amount"].sum()
total_units = valid_sales["Units_Sold"].sum()
total_orders = valid_sales["Order_ID"].nunique()
total_profit = valid_sales["Profit"].sum()

# KPI display
st.subheader("Business Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Revenue", f"₹{total_revenue:,.2f}")
col2.metric("Total Units Sold", f"{total_units:,.0f}")
col3.metric("Total Orders", f"{total_orders:,}")
col4.metric("Total Profit", f"₹{total_profit:,.2f}")

st.divider()

# Product category sales chart
st.subheader("Sales by Product Category")

category_sales = (
    valid_sales.groupby("Product_Category")["Sales_Amount"]
    .sum()
    .reset_index()
)

fig_category = px.bar(
    category_sales,
    x="Product_Category",
    y="Sales_Amount",
    color="Product_Category",
    title="Revenue by Product Category"
)

st.plotly_chart(fig_category, use_container_width=True)

# City-wise sales chart
st.subheader("Sales by City")

city_sales = (
    valid_sales.groupby("City")["Sales_Amount"]
    .sum()
    .reset_index()
)

fig_city = px.pie(
    city_sales,
    names="City",
    values="Sales_Amount",
    title="Revenue Distribution by City"
)

st.plotly_chart(fig_city, use_container_width=True)


# Top 10 Products by Revenue
st.divider()
st.subheader("🏆 Top 10 Best-Selling Products")

product_sales = (
    valid_sales.groupby("Product_Name")["Sales_Amount"]
    .sum()
    .reset_index()
    .sort_values(by="Sales_Amount", ascending=False)
    .head(10)
)

fig_products = px.bar(
    product_sales.sort_values("Sales_Amount"),
    x="Sales_Amount",
    y="Product_Name",
    orientation="h",
    color="Sales_Amount",
    color_continuous_scale="Blues",
    title="Top 10 Products by Revenue",
    labels={
        "Sales_Amount": "Revenue (₹)",
        "Product_Name": "Product"
    }
)

st.plotly_chart(fig_products, use_container_width=True)

# Customer Segment Analysis
st.divider()
st.subheader("👥 Sales by Customer Segment")

segment_sales = (
    valid_sales.groupby("Segment")["Sales_Amount"]
    .sum()
    .reset_index()
)

fig_segment = px.bar(
    segment_sales,
    x="Segment",
    y="Sales_Amount",
    color="Segment",
    title="Revenue by Customer Segment",
    labels={
        "Segment": "Customer Segment",
        "Sales_Amount": "Revenue (₹)"
    }
)

st.plotly_chart(fig_segment, use_container_width=True)


# Monthly Sales Trend
st.divider()
st.subheader("📈 Monthly Sales Trend")

# Use records with valid dates and valid sales inputs
monthly_data = valid_sales.dropna(subset=["Order_Date"]).copy()

monthly_data["Month"] = (
    monthly_data["Order_Date"].dt.to_period("M").astype(str)
)

monthly_sales = (
    monthly_data.groupby("Month")["Sales_Amount"]
    .sum()
    .reset_index()
)

fig_monthly = px.line(
    monthly_sales,
    x="Month",
    y="Sales_Amount",
    markers=True,
    title="Monthly Revenue Trend",
    labels={
        "Month": "Month",
        "Sales_Amount": "Revenue (₹)"
    }
)

st.plotly_chart(fig_monthly, use_container_width=True)

# Data table
st.subheader("Sales Records")

st.dataframe(filtered_df, use_container_width=True)

# Download Filtered Sales Data
st.divider()
st.subheader("📥 Download Sales Report")

csv_data = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Sales Data (CSV)",
    data=csv_data,
    file_name="clothing_sales_report.csv",
    mime="text/csv"
)


st.caption(
    "Revenue KPIs include only records with positive units sold "
    "and valid discount values. Missing or questionable records "
    "are excluded from these KPIs."
)

# ---------------- DATA QUALITY REPORT ----------------

st.divider()

st.header("Data Quality Report")
st.write("Overview of missing and potentially incorrect records in the dataset.")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Records", len(df))

with col2:
    st.metric("Missing Order Dates", df["Order_Date"].isna().sum())

with col3:
    st.metric("Missing Units Sold", df["Units_Sold"].isna().sum())

col4, col5, col6 = st.columns(3)

with col4:
    st.metric("Missing Unit Prices", df["Unit_Price"].isna().sum())

with col5:
    st.metric("Invalid Discounts", df["Invalid_Discount"].sum())

with col6:
    st.metric("Negative Units Sold", df["Negative_Units"].sum())

st.caption(
    "Note: These quality checks are based on the complete cleaned dataset, "
    "not only the currently selected filters."
)

# ---------------- BUSINESS INSIGHTS ----------------

st.divider()

st.header("Business Insights")

if not valid_sales.empty:

    # Best performing product category
    category_sales = (
        valid_sales.groupby("Product_Category")["Sales_Amount"]
        .sum()
        .sort_values(ascending=False)
    )

    best_category = category_sales.index[0]
    best_category_revenue = category_sales.iloc[0]

    # Best performing city
    city_sales = (
        valid_sales.groupby("City")["Sales_Amount"]
        .sum()
        .sort_values(ascending=False)
    )

    best_city = city_sales.index[0]
    best_city_revenue = city_sales.iloc[0]

    # Most profitable product
    product_profit = (
        valid_sales.groupby("Product_Name")["Profit"]
        .sum()
        .sort_values(ascending=False)
    )

    best_product = product_profit.index[0]
    best_product_profit = product_profit.iloc[0]

    st.success(
        f"Top Category: {best_category} generated "
        f"₹{best_category_revenue:,.2f} in revenue."
    )

    st.info(
        f"Top City: {best_city} generated "
        f"₹{best_city_revenue:,.2f} in revenue."
    )

    st.warning(
        f"Most Profitable Product: {best_product} generated "
        f"₹{best_product_profit:,.2f} in profit."
    )

else:
    st.info("No valid sales records available for the selected filters.")
