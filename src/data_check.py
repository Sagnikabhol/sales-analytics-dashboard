import pandas as pd

# --------------------------------
# 1. Load the sales dataset
# --------------------------------

df = pd.read_csv(
    "dataset/sales_data.csv",
    encoding="latin1"
)


# --------------------------------
# 2. Display first 5 rows
# --------------------------------

print("\n==============================")
print("FIRST 5 ROWS")
print("==============================")

print(df.head())


# --------------------------------
# 3. Display dataset shape
# --------------------------------

print("\n==============================")
print("DATASET SHAPE")
print("==============================")

print("Rows:", df.shape[0])
print("Columns:", df.shape[1])


# --------------------------------
# 4. Display column names
# --------------------------------

print("\n==============================")
print("COLUMN NAMES")
print("==============================")

print(df.columns.tolist())


# --------------------------------
# 5. Display data types
# --------------------------------

print("\n==============================")
print("DATA TYPES")
print("==============================")

print(df.dtypes)


# --------------------------------
# 6. Check missing values
# --------------------------------

print("\n==============================")
print("MISSING VALUES")
print("==============================")

print(df.isnull().sum())


# --------------------------------
# 7. Basic dataset information
# --------------------------------

print("\n==============================")
print("DATASET INFORMATION")
print("==============================")

df.info()