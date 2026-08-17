import pandas as pd

# --------------------------------
# 1. Load cleaned dataset
# --------------------------------

df = pd.read_csv(
    "dataset/cleaned_sales_data.csv"
)


# --------------------------------
# 2. Calculate KPIs
# --------------------------------

total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_quantity = df["Quantity"].sum()
total_orders = df["Order ID"].nunique()

average_order_value = (
    total_sales / total_orders
)

profit_margin = (
    total_profit / total_sales
) * 100


# --------------------------------
# 3. Find best performers
# --------------------------------

best_category = (
    df.groupby("Category")["Sales"]
    .sum()
    .idxmax()
)

best_region = (
    df.groupby("Region")["Sales"]
    .sum()
    .idxmax()
)

most_profitable_category = (
    df.groupby("Category")["Profit"]
    .sum()
    .idxmax()
)


# --------------------------------
# 4. Create summary table
# --------------------------------

summary = pd.DataFrame({
    "Metric": [
        "Total Sales",
        "Total Profit",
        "Total Quantity",
        "Total Orders",
        "Average Order Value",
        "Profit Margin",
        "Best Sales Category",
        "Best Sales Region",
        "Most Profitable Category"
    ],

    "Value": [
        round(total_sales, 2),
        round(total_profit, 2),
        total_quantity,
        total_orders,
        round(average_order_value, 2),
        round(profit_margin, 2),
        best_category,
        best_region,
        most_profitable_category
    ]
})


# --------------------------------
# 5. Save summary
# --------------------------------

summary.to_csv(
    "output/kpi_summary.csv",
    index=False
)


# --------------------------------
# 6. Display result
# --------------------------------

print("\n==============================")
print("KPI SUMMARY CREATED")
print("==============================")

print(summary)

print("\nSaved to:")
print("output/kpi_summary.csv")