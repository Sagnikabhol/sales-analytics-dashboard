import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# --------------------------------
# 1. Load cleaned dataset
# --------------------------------

df = pd.read_csv(
    "dataset/cleaned_sales_data.csv"
)

# --------------------------------
# 2. Create output folder
# --------------------------------

os.makedirs("output", exist_ok=True)


# --------------------------------
# 3. Sales by Category
# --------------------------------

category_sales = (
    df.groupby("Category")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

plt.figure(figsize=(8, 5))

category_sales.plot(
    kind="bar"
)

plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")

plt.xticks(rotation=0)

plt.tight_layout()

plt.savefig(
    "output/sales_by_category.png",
    dpi=300
)

plt.close()


# --------------------------------
# 4. Profit by Category
# --------------------------------

category_profit = (
    df.groupby("Category")["Profit"]
    .sum()
    .sort_values(ascending=False)
)

plt.figure(figsize=(8, 5))

category_profit.plot(
    kind="bar"
)

plt.title("Profit by Category")
plt.xlabel("Category")
plt.ylabel("Total Profit")

plt.xticks(rotation=0)

plt.tight_layout()

plt.savefig(
    "output/profit_by_category.png",
    dpi=300
)

plt.close()


# --------------------------------
# 5. Sales by Region
# --------------------------------

region_sales = (
    df.groupby("Region")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

plt.figure(figsize=(8, 5))

region_sales.plot(
    kind="bar"
)

plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Total Sales")

plt.xticks(rotation=0)

plt.tight_layout()

plt.savefig(
    "output/sales_by_region.png",
    dpi=300
)

plt.close()


# --------------------------------
# 6. Monthly Sales Trend
# --------------------------------

monthly_sales = (
    df.groupby(
        ["Order Year", "Order Month"]
    )["Sales"]
    .sum()
    .reset_index()
)

monthly_sales["Year-Month"] = (
    monthly_sales["Order Year"].astype(str)
    + "-"
    + monthly_sales["Order Month"].astype(str).str.zfill(2)
)

plt.figure(figsize=(12, 6))

plt.plot(
    monthly_sales["Year-Month"],
    monthly_sales["Sales"],
    marker="o"
)

plt.title("Monthly Sales Trend")
plt.xlabel("Year-Month")
plt.ylabel("Sales")

plt.xticks(
    rotation=90
)

plt.tight_layout()

plt.savefig(
    "output/monthly_sales_trend.png",
    dpi=300
)

plt.close()


# --------------------------------
# 7. Top 10 Products
# --------------------------------

top_products = (
    df.groupby("Product Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .sort_values()
)

plt.figure(figsize=(10, 6))

top_products.plot(
    kind="barh"
)

plt.title("Top 10 Products by Sales")
plt.xlabel("Sales")
plt.ylabel("Product")

plt.tight_layout()

plt.savefig(
    "output/top_10_products.png",
    dpi=300
)

plt.close()


# --------------------------------
# 8. Sales vs Profit
# --------------------------------

plt.figure(figsize=(8, 6))

sns.scatterplot(
    data=df,
    x="Sales",
    y="Profit",
    hue="Category"
)

plt.title("Sales vs Profit")
plt.xlabel("Sales")
plt.ylabel("Profit")

plt.tight_layout()

plt.savefig(
    "output/sales_vs_profit.png",
    dpi=300
)

plt.close()


# --------------------------------
# 9. Completed
# --------------------------------

print("\n==============================")
print("VISUALIZATION COMPLETED")
print("==============================")

print("\nCharts saved in the output folder:")

print("1. sales_by_category.png")
print("2. profit_by_category.png")
print("3. sales_by_region.png")
print("4. monthly_sales_trend.png")
print("5. top_10_products.png")
print("6. sales_vs_profit.png")