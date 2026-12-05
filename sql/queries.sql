-- QUERY 1: Count total customers
SELECT COUNT(*) AS total_customers
FROM customers;


-- QUERY 2: Number of customers in each category
SELECT category, COUNT(*) AS total_customers
FROM customers
GROUP BY category
ORDER BY total_customers DESC;


-- QUERY 3: Average purchase amount by category
SELECT category,
       ROUND(AVG(purchase_amount_usd), 2) AS average_purchase
FROM customers
GROUP BY category
ORDER BY average_purchase DESC;


-- QUERY 4: Gender-wise customer distribution
SELECT gender, COUNT(*) AS total_customers
FROM customers
GROUP BY gender;


-- QUERY 5: Seasonal purchase analysis
SELECT season, COUNT(*) AS total_purchases
FROM customers
GROUP BY season
ORDER BY total_purchases DESC;


-- QUERY 6: Subscription status analysis
SELECT subscription_status,
       COUNT(*) AS total_customers
FROM customers
GROUP BY subscription_status;