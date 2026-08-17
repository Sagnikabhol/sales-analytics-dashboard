import pandas as pd

# --------------------------------
# 1. Load cleaned dataset
# --------------------------------

df = pd.read_csv(
    "dataset/cleaned_sales_data.csv"
)

print("\n==============================")
print("SALES ANALYTICS - EDA")
print("==============================")


# --------------------------------
# 2. Basic statistics
# --------------------------------

print("\n--- Numerical Summary ---")

print(
    df[
        ["Sales", "Quantity", "Discount", "Profit"]
    ].describe()
)


# --------------------------------
# 3. Total Sales
# --------------------------------

total_sales = df["Sales"].sum()

print("\nTotal Sales:")
print(round(total_sales, 2))


# --------------------------------
# 4. Total Profit
# --------------------------------

total_profit = df["Profit"].sum()

print("\nTotal Profit:")
print(round(total_profit, 2))


# --------------------------------
# 5. Total Quantity
# --------------------------------

total_quantity = df["Quantity"].sum()

print("\nTotal Quantity Sold:")
print(total_quantity)


# --------------------------------
# 6. Average Order Sales
# --------------------------------

average_sales = df["Sales"].mean()

print("\nAverage Sales per Order:")
print(round(average_sales, 2))


# --------------------------------
# 7. Sales by Category
# --------------------------------

category_sales = (
    df.groupby("Category")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\n==============================")
print("SALES BY CATEGORY")
print("==============================")

print(category_sales)


# --------------------------------
# 8. Profit by Category
# --------------------------------

category_profit = (
    df.groupby("Category")["Profit"]
    .sum()
    .sort_values(ascending=False)
)

print("\n==============================")
print("PROFIT BY CATEGORY")
print("==============================")

print(category_profit)


# --------------------------------
# 9. Sales by Region
# --------------------------------

region_sales = (
    df.groupby("Region")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\n==============================")
print("SALES BY REGION")
print("==============================")

print(region_sales)


# --------------------------------
# 10. Profit by Region
# --------------------------------

region_profit = (
    df.groupby("Region")["Profit"]
    .sum()
    .sort_values(ascending=False)
)

print("\n==============================")
print("PROFIT BY REGION")
print("==============================")

print(region_profit)


# --------------------------------
# 11. Top 10 Products
# --------------------------------

top_products = (
    df.groupby("Product Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\n==============================")
print("TOP 10 PRODUCTS")
print("==============================")

print(top_products)


# --------------------------------
# 12. Monthly Sales
# --------------------------------

monthly_sales = (
    df.groupby(
        ["Order Year", "Order Month"]
    )["Sales"]
    .sum()
)

print("\n==============================")
print("MONTHLY SALES")
print("==============================")

print(monthly_sales)