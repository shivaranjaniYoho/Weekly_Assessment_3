
import pandas as pd

df = pd.read_csv("tickets_raw.csv")

print("Duplicate ticket records:")
print(df[df.duplicated(keep=False)].sort_values("text"))

print("\nTotal duplicate rows:", df.duplicated().sum())
# Before cleaning summary
print("========== BEFORE CLEANING ==========")
print("Total rows:", len(df))
print("Missing values:", df.isnull().sum().sum())
print("Duplicate rows:", df.duplicated().sum())

# Remove rows with missing values
df = df.dropna()

# Standardize category names
df["category"] = df["category"].str.strip().str.title()

# Remove duplicate records
df = df.drop_duplicates()

# Reset row numbers
df = df.reset_index(drop=True)

# Save cleaned data
df.to_csv("tickets_clean.csv", index=False)

# After cleaning summary
print("\n========== AFTER CLEANING ==========")
print("Total rows:", len(df))
print("Missing values:", df.isnull().sum().sum())
print("Duplicate rows:", df.duplicated().sum())

print("\nCategory Balance:")
print(df["category"].value_counts())

print("\nCleaned data saved successfully!")
