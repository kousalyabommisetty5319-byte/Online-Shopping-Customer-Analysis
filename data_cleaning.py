import pandas as pd
import os

# Load original dataset
df = pd.read_csv("dataset/shopping_trends_updated.csv")

print("========== DATA CLEANING STARTED ==========")

# 1. Check original dataset shape
print("\nOriginal Dataset Shape:", df.shape)

# 2. Remove duplicate records
df = df.drop_duplicates()

# 3. Handle missing values
for column in df.columns:

    if df[column].dtype == "string" or df[column].dtype == "object":
        df[column] = df[column].fillna("Unknown")

    else:
        df[column] = df[column].fillna(df[column].median())

# 4. Remove unnecessary spaces from text columns
for column in df.select_dtypes(include=["string", "object"]).columns:
    df[column] = df[column].str.strip()

# 5. Standardize column names
df.columns = (
    df.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "_")
    .str.replace(r"[^a-z0-9_]", "", regex=True)
)

# 6. Save cleaned dataset
os.makedirs("dataset", exist_ok=True)

df.to_csv("dataset/cleaned_data.csv", index=False)

# 7. Display final results
print("\nCleaned Dataset Shape:", df.shape)

print("\nMissing Values After Cleaning:")
print(df.isnull().sum().sum())

print("\nDuplicate Rows After Cleaning:")
print(df.duplicated().sum())

print("\nCleaned Column Names:")
print(df.columns.tolist())

print("\nCleaned dataset saved successfully!")

print("\n========== DATA CLEANING COMPLETED ==========")