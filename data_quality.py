import pandas as pd

# Load dataset
df = pd.read_csv("dataset/shopping_trends_updated.csv")

print("\n========== DATA QUALITY ANALYSIS ==========")

# 1. Check missing values
print("\n1. Missing Values:")
print(df.isnull().sum())

# 2. Check duplicate rows
print("\n2. Duplicate Rows:")
print(df.duplicated().sum())

# 3. Check duplicate customer IDs
print("\n3. Duplicate Customer IDs:")
print(df["Customer ID"].duplicated().sum())

# 4. Check numerical columns
print("\n4. Numerical Column Summary:")
print(df.describe())

# 5. Check categorical values
categorical_columns = df.select_dtypes(
    include=["object", "str"]
).columns

print("\n5. Unique Categorical Values:")

for column in categorical_columns:
    print("\n", column)
    print(df[column].unique())

# 6. Check empty spaces
print("\n6. Empty String Values:")

for column in df.columns:
    if df[column].dtype == "str" or df[column].dtype == "object":
        count = df[column].str.strip().eq("").sum()
        print(column, ":", count)

# 7. Check numerical outliers using IQR
print("\n7. OUTLIER DETECTION:")

numeric_columns = [
    "Age",
    "Purchase Amount (USD)",
    "Review Rating",
    "Previous Purchases"
]

for column in numeric_columns:

    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)

    IQR = Q3 - Q1

    lower_limit = Q1 - 1.5 * IQR
    upper_limit = Q3 + 1.5 * IQR

    outliers = df[
        (df[column] < lower_limit) |
        (df[column] > upper_limit)
    ]

    print("\nColumn:", column)
    print("Lower Limit:", lower_limit)
    print("Upper Limit:", upper_limit)
    print("Outliers:", len(outliers))

print("\n========== ANALYSIS COMPLETED ==========")