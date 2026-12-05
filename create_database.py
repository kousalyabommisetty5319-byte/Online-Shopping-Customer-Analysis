import pandas as pd
import sqlite3
import os

# Load cleaned dataset
df = pd.read_csv("dataset/cleaned_data.csv")

# Create database folder
os.makedirs("database", exist_ok=True)

# Connect to SQLite database
connection = sqlite3.connect("database/shopping.db")

# Store dataset in a table
df.to_sql(
    "customers",
    connection,
    if_exists="replace",
    index=False
)

# Verify database
cursor = connection.cursor()

cursor.execute("SELECT COUNT(*) FROM customers")
total_records = cursor.fetchone()[0]

print("========== DATABASE CREATED ==========")
print("Database Name: shopping.db")
print("Table Name: customers")
print("Total Records:", total_records)

# Display first five records
cursor.execute("SELECT * FROM customers LIMIT 5")

print("\nFirst 5 Records:")

for record in cursor.fetchall():
    print(record)

connection.close()

print("\nDatabase created successfully!")