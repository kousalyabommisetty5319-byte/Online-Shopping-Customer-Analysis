import sqlite3

# Connect to database
connection = sqlite3.connect("database/shopping.db")

cursor = connection.cursor()

print("========== SQL QUERY EXECUTION ==========")

# QUERY 1
print("\n1. TOTAL CUSTOMERS")

cursor.execute("""
SELECT COUNT(*) FROM customers
""")

print(cursor.fetchall())


# QUERY 2
print("\n2. CUSTOMERS BY CATEGORY")

cursor.execute("""
SELECT category, COUNT(*)
FROM customers
GROUP BY category
ORDER BY COUNT(*) DESC
""")

for row in cursor.fetchall():
    print(row)


# QUERY 3
print("\n3. AVERAGE PURCHASE AMOUNT BY CATEGORY")

cursor.execute("""
SELECT category, ROUND(AVG(purchase_amount_usd), 2)
FROM customers
GROUP BY category
ORDER BY AVG(purchase_amount_usd) DESC
""")

for row in cursor.fetchall():
    print(row)


# QUERY 4
print("\n4. GENDER-WISE CUSTOMER DISTRIBUTION")

cursor.execute("""
SELECT gender, COUNT(*)
FROM customers
GROUP BY gender
""")

for row in cursor.fetchall():
    print(row)


# QUERY 5
print("\n5. SEASONAL PURCHASE ANALYSIS")

cursor.execute("""
SELECT season, COUNT(*)
FROM customers
GROUP BY season
ORDER BY COUNT(*) DESC
""")

for row in cursor.fetchall():
    print(row)


# QUERY 6
print("\n6. SUBSCRIPTION STATUS ANALYSIS")

cursor.execute("""
SELECT subscription_status, COUNT(*)
FROM customers
GROUP BY subscription_status
""")

for row in cursor.fetchall():
    print(row)


connection.close()

print("\n========== ALL SQL QUERIES EXECUTED SUCCESSFULLY ==========")