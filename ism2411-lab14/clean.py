
"""
ISM2411 - Lab 14: Data Cleaning with Pandas
Name: Keron Burrows

Self-Assessment

1. If I found missing region or customer ID values, I would ask the
   data owner whether the information can be recovered and what the
   missing values represent before deciding how to handle them.

2. I added comments to explain each cleaning decision, including
   dropping rows with missing essential identifiers, filling missing
   quantities with the mean, converting data types, and removing
   duplicate records.

3. I was surprised that the maximum quantity sold was 9999 while
   the median was only 3. This suggests that 9999 is a placeholder
   rather than a realistic sale quantity, and it can greatly inflate
   the mean and revenue.
"""

import pandas as pd

# Exercise 1: Load and inspect the data
df = pd.read_csv("data/messy_sales.csv")

print("Original data information:")
df.info()

print("\nMissing values:")
print(df.isnull().sum())


# Exercise 2: Standardize column names
df.columns = (
    df.columns
    .str.lower()
    .str.replace(" ", "_")
)

print("\nStandardized column names:")
print(df.columns.tolist())


# Exercise 3: Handle missing values

# Remove rows missing essential order identifiers or dates.
df = df.dropna(subset=["order_id", "order_date"])

# Fill missing quantities with the mean of available quantities.
df["quantity_sold"] = df["quantity_sold"].fillna(
    df["quantity_sold"].mean()
)


# Exercise 4: Convert data types

# Convert order dates to datetime.
df["order_date"] = pd.to_datetime(
    df["order_date"],
    errors="coerce"
)

print("\nInvalid or unparseable dates:")
print(df["order_date"].isna().sum())

# Remove currency symbols and commas before converting prices.
df["unit_price"] = (
    df["unit_price"]
    .astype(str)
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
)

df["unit_price"] = df["unit_price"].astype(float)

# Convert quantity to integer.
df["quantity_sold"] = df["quantity_sold"].round().astype(int)

# Calculate revenue.
df["revenue"] = (
    df["unit_price"] * df["quantity_sold"]
).round(2)


# Exercise 5: Remove duplicates

print("\nDuplicate rows before removal:")
print(df.duplicated().sum())

df = df.drop_duplicates()

print("Duplicate rows after removal:")
print(df.duplicated().sum())


# Exercise 6: Analyze and remove outliers

print("\nDescriptive statistics:")
print(df.describe())

# The value 9999 is an unrealistic placeholder quantity.
print("\nRows with quantity 9999:")
print((df["quantity_sold"] == 9999).sum())

df = df[df["quantity_sold"] != 9999]

# Negative revenue is retained because it may represent returns.


# Exercise 7: Export and reload cleaned data

df.to_csv("data/clean_sales.csv", index=False)

print("\nReloading cleaned data:")

# Load normally.
reloaded = pd.read_csv("data/clean_sales.csv")
print(reloaded.dtypes)

# Load again with order_date parsed as datetime.
reloaded_dates = pd.read_csv(
    "data/clean_sales.csv",
    parse_dates=["order_date"]
)

print("\nData types after parsing dates:")
print(reloaded_dates.dtypes)

print("\nFinal cleaned dataset shape:")
print(df.shape)
