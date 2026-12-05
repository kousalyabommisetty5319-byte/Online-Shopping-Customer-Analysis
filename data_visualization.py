import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Load cleaned dataset
df = pd.read_csv("dataset/cleaned_data.csv")

# Create visualization folder
os.makedirs("visualizations", exist_ok=True)

sns.set_theme(style="whitegrid")

print("Generating all 5 charts...\n")


# CHART 1: Category Purchases
plt.figure(figsize=(8, 5))

sns.countplot(data=df, x="category",
              order=df["category"].value_counts().index)

plt.title("Number of Purchases by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Number of Customers")
plt.xticks(rotation=20)
plt.tight_layout()

plt.savefig("visualizations/category_purchases.png")
plt.close()

print("1. Category chart saved")


# CHART 2: Gender Distribution
plt.figure(figsize=(7, 5))

sns.countplot(data=df, x="gender")

plt.title("Customer Distribution by Gender")
plt.xlabel("Gender")
plt.ylabel("Number of Customers")
plt.tight_layout()

plt.savefig("visualizations/gender_distribution.png")
plt.close()

print("2. Gender chart saved")


# CHART 3: Seasonal Purchases
plt.figure(figsize=(8, 5))

sns.countplot(data=df, x="season",
              order=["Winter", "Spring", "Summer", "Fall"])

plt.title("Customer Purchases Across Seasons")
plt.xlabel("Season")
plt.ylabel("Number of Purchases")
plt.tight_layout()

plt.savefig("visualizations/seasonal_purchases.png")
plt.close()

print("3. Seasonal chart saved")


# CHART 4: Average Purchase Amount
plt.figure(figsize=(8, 5))

sns.barplot(data=df, x="category",
            y="purchase_amount_usd", errorbar=None)

plt.title("Average Purchase Amount by Category")
plt.xlabel("Product Category")
plt.ylabel("Average Purchase Amount (USD)")
plt.tight_layout()

plt.savefig("visualizations/average_purchase_amount.png")
plt.close()

print("4. Average purchase chart saved")


# CHART 5: Subscription Status
plt.figure(figsize=(7, 5))

sns.countplot(data=df, x="subscription_status")

plt.title("Customer Subscription Status")
plt.xlabel("Subscription Status")
plt.ylabel("Number of Customers")
plt.tight_layout()

plt.savefig("visualizations/subscription_status.png")
plt.close()

print("5. Subscription chart saved")


print("\n========== ALL CHARTS GENERATED SUCCESSFULLY ==========")