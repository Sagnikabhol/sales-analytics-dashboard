import pandas as pd

# --------------------------------
# 1. Load dataset
# --------------------------------

df = pd.read_csv(
    "dataset/sales_data.csv",
    encoding="latin1"
)

print("Original dataset shape:", df.shape)


# --------------------------------
# 2. Remove duplicate rows
# --------------------------------

duplicates = df.duplicated().sum()

print("Duplicate rows:", duplicates)

df = df.drop_duplicates()


# --------------------------------
# 3. Convert date columns
# --------------------------------

df["Order Date"] = pd.to_datetime(
    df["Order Date"],
    errors="coerce"
)

df["Ship Date"] = pd.to_datetime(
    df["Ship Date"],
    errors="coerce"
)


# --------------------------------
# 4. Check missing values
# --------------------------------

print("\nMissing values after cleaning:")
print(df.isnull().sum())


# --------------------------------
# 5. Create useful date features
# --------------------------------

df["Order Year"] = df["Order Date"].dt.year

df["Order Month"] = df["Order Date"].dt.month

df["Order Month Name"] = df["Order Date"].dt.month_name()

df["Order Quarter"] = df["Order Date"].dt.quarter


# --------------------------------
# 6. Calculate shipping days
# --------------------------------

df["Shipping Days"] = (
    df["Ship Date"] - df["Order Date"]
).dt.days


# --------------------------------
# 7. Save cleaned dataset
# --------------------------------

df.to_csv(
    "dataset/cleaned_sales_data.csv",
    index=False
)


# --------------------------------
# 8. Final information
# --------------------------------

print("\n==============================")
print("CLEANING COMPLETED")
print("==============================")

print("Final dataset shape:", df.shape)

print("\nNew columns:")
print([
    "Order Year",
    "Order Month",
    "Order Month Name",
    "Order Quarter",
    "Shipping Days"
])

print("\nCleaned dataset saved successfully!")