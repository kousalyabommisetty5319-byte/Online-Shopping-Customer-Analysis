from flask import Flask, jsonify, send_from_directory
from flask_cors import CORS
import sqlite3
import os

app = Flask(__name__)
CORS(app)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATABASE = os.path.join(BASE_DIR, "database", "shopping.db")

VISUALIZATION_FOLDER = os.path.join(BASE_DIR, "visualizations")


def get_database_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


# HOME ROUTE
@app.route("/")
def home():
    return jsonify({
        "message": "Online Shopping Customer Analysis API",
        "status": "Running successfully"
    })


# DASHBOARD STATISTICS
@app.route("/api/statistics")
def statistics():

    connection = get_database_connection()

    cursor = connection.cursor()

    cursor.execute("SELECT COUNT(*) FROM customers")
    total_customers = cursor.fetchone()[0]

    cursor.execute("""
        SELECT ROUND(AVG(purchase_amount_usd), 2)
        FROM customers
    """)
    average_purchase = cursor.fetchone()[0]

    cursor.execute("""
        SELECT category, COUNT(*) AS total
        FROM customers
        GROUP BY category
        ORDER BY total DESC
    """)

    categories = [dict(row) for row in cursor.fetchall()]

    cursor.execute("""
        SELECT subscription_status, COUNT(*) AS total
        FROM customers
        GROUP BY subscription_status
    """)

    subscriptions = [dict(row) for row in cursor.fetchall()]

    connection.close()

    return jsonify({
        "total_customers": total_customers,
        "average_purchase": average_purchase,
        "categories": categories,
        "subscriptions": subscriptions
    })


# VISUALIZATION IMAGES
@app.route("/visualizations/<filename>")
# GENDER ANALYSIS
@app.route("/api/gender")
def gender_analysis():

    connection = get_database_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT gender, COUNT(*) AS total
        FROM customers
        GROUP BY gender
    """)

    result = [dict(row) for row in cursor.fetchall()]

    connection.close()

    return jsonify(result)


# SEASONAL ANALYSIS
@app.route("/api/seasons")
def seasonal_analysis():

    connection = get_database_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT season, COUNT(*) AS total
        FROM customers
        GROUP BY season
        ORDER BY total DESC
    """)

    result = [dict(row) for row in cursor.fetchall()]

    connection.close()

    return jsonify(result)
def get_visualization(filename):

    return send_from_directory(
        VISUALIZATION_FOLDER,
        filename
    )


if __name__ == "__main__":
    app.run(debug=True)