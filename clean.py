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