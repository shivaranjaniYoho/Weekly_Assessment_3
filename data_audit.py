
import pandas as pd

# Read raw ticket data
df = pd.read_csv("tickets_raw.csv")

print("========== DATA AUDIT ==========")

# Total records
print("\nTotal records:", len(df))

# Missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Missing percentage
print("\nMissing Percentage:")
print((df.isnull().sum() / len(df)) * 100)

# Duplicate records
print("\nDuplicate Records:")
print("Total duplicates:", df.duplicated().sum())

# Category balance
print("\nCategory Balance:")
print(df["category"].value_counts(dropna=False))

# Category casing check
print("\nUnique Categories:")
print(df["category"].unique())
