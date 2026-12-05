import pandas as pd
import os

# Step 1: Load the dataset
file_path = "dataset/shopping_trends_updated.csv"

df = pd.read_csv(file_path)

# Step 2: Display first 5 rows
print("\n========== FIRST 5 RECORDS ==========")
print(df.head())

# Step 3: Display dataset shape
print("\n========== DATASET SHAPE ==========")
print("Number of rows:", df.shape[0])
print("Number of columns:", df.shape[1])

# Step 4: Display column names
print("\n========== COLUMN NAMES ==========")
print(df.columns.tolist())

# Step 5: Display information
print("\n========== DATASET INFORMATION ==========")
df.info()

# Step 6: Check missing values
print("\n========== MISSING VALUES ==========")
print(df.isnull().sum())

# Step 7: Check duplicate records
print("\n========== DUPLICATE RECORDS ==========")
print("Duplicate rows:", df.duplicated().sum())

# Step 8: Statistical summary
print("\n========== STATISTICAL SUMMARY ==========")
print(df.describe(include="all"))

# Step 9: Check data types
print("\n========== DATA TYPES ==========")
print(df.dtypes)