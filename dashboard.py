import streamlit as st
import pandas as pd
import plotly.express as px


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Sales Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)


# ==========================================
# LOAD DATA
# ==========================================

df = pd.read_csv(
    "dataset/cleaned_sales_data.csv"
)


# ==========================================
# TITLE
# ==========================================

st.title("📊 Sales Analytics Dashboard")

st.markdown(
    "### Interactive analysis of sales, profit, products and regions"
)

st.divider()


# ==========================================
# SIDEBAR FILTERS
# ==========================================

st.sidebar.title("🔎 Dashboard Filters")

st.sidebar.markdown(
    "Use the filters below to explore the sales data."
)


# Category

categories = sorted(
    df["Category"].unique()
)

selected_categories = st.sidebar.multiselect(
    "Category",
    categories,
    default=categories
)


# Region

regions = sorted(
    df["Region"].unique()
)

selected_regions = st.sidebar.multiselect(
    "Region",
    regions,
    default=regions
)


# Year

years = sorted(
    df["Order Year"].unique()
)

selected_years = st.sidebar.multiselect(
    "Year",
    years,
    default=years
)


# ==========================================
# APPLY FILTERS
# ==========================================

filtered_df = df[
    (df["Category"].isin(selected_categories))
    &
    (df["Region"].isin(selected_regions))
    &
    (df["Order Year"].isin(selected_years))
]


# ==========================================
# KPI CALCULATIONS
# ==========================================

total_sales = filtered_df["Sales"].sum()

total_profit = filtered_df["Profit"].sum()

total_quantity = filtered_df["Quantity"].sum()

total_orders = filtered_df["Order ID"].nunique()

profit_margin = (
    (total_profit / total_sales) * 100
    if total_sales != 0
    else 0
)


# ==========================================
# KPI CARDS
# ==========================================

st.subheader("📌 Key Performance Indicators")

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric(
    "💰 Total Sales",
    f"${total_sales:,.0f}"
)

col2.metric(
    "📈 Total Profit",
    f"${total_profit:,.0f}"
)

col3.metric(
    "📦 Quantity Sold",
    f"{total_quantity:,}"
)

col4.metric(
    "🧾 Orders",
    f"{total_orders:,}"
)

col5.metric(
    "📊 Profit Margin",
    f"{profit_margin:.2f}%"
)


st.divider()


# ==========================================
# BUSINESS INSIGHTS
# ==========================================

st.subheader("💡 Business Insights")

col1, col2, col3 = st.columns(3)


# Best Category

category_sales = (
    filtered_df
    .groupby("Category")["Sales"]
    .sum()
)

best_category = (
    category_sales.idxmax()
    if not category_sales.empty
    else "N/A"
)


col1.info(
    f"🏆 **Top Sales Category**\n\n"
    f"{best_category}"
)


# Best Region

region_sales = (
    filtered_df
    .groupby("Region")["Sales"]
    .sum()
)

best_region = (
    region_sales.idxmax()
    if not region_sales.empty
    else "N/A"
)


col2.success(
    f"🌎 **Top Sales Region**\n\n"
    f"{best_region}"
)


# Most Profitable Category

category_profit = (
    filtered_df
    .groupby("Category")["Profit"]
    .sum()
)

best_profit_category = (
    category_profit.idxmax()
    if not category_profit.empty
    else "N/A"
)


col3.warning(
    f"💵 **Most Profitable Category**\n\n"
    f"{best_profit_category}"
)


st.divider()


# ==========================================
# SALES BY CATEGORY
# ==========================================

st.subheader("📊 Sales Analysis")


col1, col2 = st.columns(2)


category_sales_df = (
    filtered_df
    .groupby("Category", as_index=False)["Sales"]
    .sum()
)


fig_category = px.bar(
    category_sales_df,
    x="Category",
    y="Sales",
    title="Sales by Category",
    text_auto=".2s"
)

col1.plotly_chart(
    fig_category,
    use_container_width=True
)


# ==========================================
# PROFIT BY CATEGORY
# ==========================================

category_profit_df = (
    filtered_df
    .groupby("Category", as_index=False)["Profit"]
    .sum()
)


fig_profit_category = px.bar(
    category_profit_df,
    x="Category",
    y="Profit",
    title="Profit by Category",
    text_auto=".2s"
)

col2.plotly_chart(
    fig_profit_category,
    use_container_width=True
)


# ==========================================
# SALES BY REGION
# ==========================================

col1, col2 = st.columns(2)


region_sales_df = (
    filtered_df
    .groupby("Region", as_index=False)["Sales"]
    .sum()
)


fig_region = px.bar(
    region_sales_df,
    x="Region",
    y="Sales",
    title="Sales by Region",
    text_auto=".2s"
)

col1.plotly_chart(
    fig_region,
    use_container_width=True
)


# ==========================================
# PROFIT DISTRIBUTION
# ==========================================

fig_profit_pie = px.pie(
    category_profit_df,
    names="Category",
    values="Profit",
    title="Profit Distribution by Category"
)

col2.plotly_chart(
    fig_profit_pie,
    use_container_width=True
)


# ==========================================
# MONTHLY SALES TREND
# ==========================================

st.subheader("📈 Sales Trend")


monthly_sales = (
    filtered_df
    .groupby(
        ["Order Year", "Order Month"],
        as_index=False
    )["Sales"]
    .sum()
)


monthly_sales["Year-Month"] = (
    monthly_sales["Order Year"].astype(str)
    + "-"
    + monthly_sales["Order Month"]
    .astype(str)
    .str.zfill(2)
)


fig_monthly = px.line(
    monthly_sales,
    x="Year-Month",
    y="Sales",
    markers=True,
    title="Monthly Sales Trend"
)


fig_monthly.update_xaxes(
    tickangle=45
)


st.plotly_chart(
    fig_monthly,
    use_container_width=True
)


# ==========================================
# TOP 10 PRODUCTS
# ==========================================

st.subheader("🏆 Top 10 Products")


top_products = (
    filtered_df
    .groupby("Product Name", as_index=False)["Sales"]
    .sum()
    .sort_values(
        "Sales",
        ascending=False
    )
    .head(10)
    .sort_values("Sales")
)


fig_products = px.bar(
    top_products,
    x="Sales",
    y="Product Name",
    orientation="h",
    title="Top 10 Products by Sales"
)


st.plotly_chart(
    fig_products,
    use_container_width=True
)


# ==========================================
# SALES VS PROFIT
# ==========================================

st.subheader("💰 Sales vs Profit")


fig_scatter = px.scatter(
    filtered_df,
    x="Sales",
    y="Profit",
    color="Category",
    hover_data=[
        "Product Name",
        "Region",
        "Customer Name"
    ],
    title="Sales vs Profit by Product"
)


st.plotly_chart(
    fig_scatter,
    use_container_width=True
)


# ==========================================
# DATA TABLE
# ==========================================

st.subheader("📋 Filtered Sales Data")


st.dataframe(
    filtered_df[
        [
            "Order ID",
            "Order Date",
            "Customer Name",
            "Category",
            "Sub-Category",
            "Region",
            "Sales",
            "Quantity",
            "Discount",
            "Profit"
        ]
    ],
    use_container_width=True,
    hide_index=True
)


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption(
    "Sales Analytics Dashboard | "
    "Built with Python, Pandas, Plotly and Streamlit"
)