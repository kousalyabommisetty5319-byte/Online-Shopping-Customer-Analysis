# Online Shopping Customer Behavior Analysis

## Customer Behavior Analytics Dashboard

### Project Overview

Online Shopping Customer Behavior Analysis is a data analytics project that studies customer shopping patterns and purchasing behavior.

The project uses a customer shopping trends dataset to analyze product categories, gender distribution, seasonal preferences, purchase amounts, and subscription status.

An interactive web dashboard presents the analysis through charts, summary statistics, and key insights.

## Objectives

- Analyze customer shopping behavior.
- Clean and preprocess the dataset.
- Identify popular product categories.
- Analyze customer distribution by gender.
- Study seasonal shopping preferences.
- Examine customer subscription status.
- Store cleaned data in an SQLite database.
- Execute SQL queries to extract useful insights.
- Display analytical results through a web dashboard.

## Dataset

**Dataset:** Customer Shopping Trends Dataset

**Source:** Kaggle

https://www.kaggle.com/datasets/iamsouravbanerjee/customer-shopping-trends-dataset

**Original records:** 3,900

**Original columns:** 18

The dataset includes customer age, gender, purchased item, category, purchase amount, location, season, review rating, subscription status, payment method, and purchase frequency.

## Data Cleaning and Preprocessing

The following operations were performed:

- Checked for missing values.
- Checked and removed duplicate records.
- Handled missing values where applicable.
- Standardized column names.
- Removed unnecessary spaces from text values.
- Checked numerical columns for outliers.
- Saved the cleaned dataset as `cleaned_data.csv`.

## Data Visualizations

Five visualizations were created using Matplotlib and Seaborn:

1. Category-wise Customer Distribution
2. Gender Distribution
3. Seasonal Purchase Analysis
4. Average Purchase Amount by Category
5. Subscription Status Analysis

## Database

**Database:** SQLite

**Database file:** `database/shopping.db`

**Table:** `customers`

The cleaned dataset containing 3,900 customer records is stored in the database.

## SQL Analysis

The project includes SQL queries to analyze:

1. Total number of customers.
2. Customer distribution by category.
3. Average purchase amount by category.
4. Gender-wise customer distribution.
5. Seasonal purchase analysis.
6. Subscription status analysis.

## Key Project Insights

- Clothing is the most popular product category, with 1,737 customer records.
- Accessories account for 1,240 customer records.
- Footwear has the highest average purchase amount at $60.26.
- Male customers represent the larger share of the dataset.
- Spring has the highest number of customer records.
- Most customers do not have a subscription.
- The average purchase amount across the dataset is $59.76.

## Technologies Used

- Python
- Pandas
- Matplotlib
- Seaborn
- SQLite
- Flask
- Flask-CORS
- HTML
- CSS
- JavaScript
- Chart.js

## Project Structure

```text
Online_Shopping_Customer_Analysis/
│
├── dataset/
│   ├── shopping_trends_updated.csv
│   └── cleaned_data.csv
│
├── notebooks/
│
├── database/
│   └── shopping.db
│
├── backend/
│   └── app.py
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── visualizations/
│   ├── category_purchases.png
│   ├── gender_distribution.png
│   ├── seasonal_purchases.png
│   ├── average_purchase_amount.png
│   └── subscription_status.png
│
├── sql/
│   └── queries.sql
│
├── data_exploration.py
├── data_quality.py
├── data_cleaning.py
├── data_visualization.py
├── create_database.py
├── execute_queries.py
├── requirements.txt
└── README.md
```

## How to Run the Project

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Create the Database

```bash
python create_database.py
```

### 3. Execute SQL Queries

```bash
python execute_queries.py
```

### 4. Start the Flask Backend

```bash
python backend/app.py
```

### 5. Open the Frontend

Open `frontend/index.html` using VS Code Live Server.

The dashboard will display customer statistics, charts, and key insights.

## Conclusion

This project demonstrates how data analysis, data cleaning, SQL, database management, and web development can be combined to understand online shopping customer behavior.

The dashboard provides meaningful insights that can help businesses understand customer preferences and make data-driven decisions.

---

**Project:** Online Shopping Customer Behavior Analysis  
**Course:** Foundations of Data Engineering (FDE)