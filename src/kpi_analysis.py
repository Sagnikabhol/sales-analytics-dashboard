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
# 3. Display KPI results
# --------------------------------

print("\n==============================")
print("SALES KPI SUMMARY")
print("==============================")

print(f"Total Sales: ${total_sales:,.2f}")

print(f"Total Profit: ${total_profit:,.2f}")

print(f"Total Quantity Sold: {total_quantity:,}")

print(f"Total Orders: {total_orders:,}")

print(
    f"Average Order Value: "
    f"${average_order_value:,.2f}"
)

print(
    f"Profit Margin: "
    f"{profit_margin:.2f}%"
)


# --------------------------------
# 4. Business insights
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


print("\n==============================")
print("KEY BUSINESS INSIGHTS")
print("==============================")

print(
    f"Best Sales Category: "
    f"{best_category}"
)

print(
    f"Best Sales Region: "
    f"{best_region}"
)

print(
    f"Most Profitable Category: "
    f"{most_profitable_category}"
)