#1 
#2 
#3 

import pandas as pd

df = pd.read_csv("data/messy_sales.csv")

print("--- EXERCISE 1 ---")
df.info()
print("\nNull counts:")
print(df.isnull().sum())

# Data Quality Issues:
# 1. Column names contain inconsistent spacing and capitalization.
# 2. 'order_id' and 'order_date' contain missing values (nulls).
# 3. 'unit_price' is stored as object dtype because of '$' and commas.

# EXERCISE 2: Standardize column names
df.columns = df.columns.str.lower().str.strip().str.replace(" ", "_")

print("\n--- EXERCISE 2 ---")
print(df.columns.tolist())

# EXERCISE 3: Handle missing values
print("\n--- EXERCISE 3 ---")
print(f"Shape before dropping essential rows: {df.shape}")

# Drop rows missing essential IDs or dates because transactions cannot be tracked without them.
df = df.dropna(subset=["order_id", "order_date"])

# Fill numeric columns with few missing values using the column mean to preserve row count.
for col in df.select_dtypes(include=["number"]).columns:
    if df[col].isnull().sum() > 0:
        df[col] = df[col].fillna(df[col].mean())

print(f"Shape after dropping essential rows: {df.shape}")
print("Null counts after handling:")
print(df.isnull().sum())

# EXERCISE 4: Fix types
print("\n--- EXERCISE 4 ---")
initial_nat = df["order_date"].isnull().sum()
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
new_nat = df["order_date"].isnull().sum() - initial_nat
print(f"Dates converted to NaT: {new_nat}")

if df["unit_price"].dtype == "object":
    df["unit_price"] = (
        df["unit_price"]
        .astype(str)
        .str.replace("$", "", regex=False)
        .str.replace(",", "", regex=False)
        .astype(float)
    )
else:
    df["unit_price"] = df["unit_price"].astype(float)

df["quantity_sold"] = df["quantity_sold"].astype(int)
df["revenue"] = (df["unit_price"] * df["quantity_sold"]).round(2)

print("Datatypes:")
print(df.dtypes)

# EXERCISE 5: Check duplicates
print("\n--- EXERCISE 5 ---")
print(f"Duplicate rows found: {df.duplicated().sum()}")
df = df.drop_duplicates()
print(f"Shape after removing duplicates: {df.shape}")