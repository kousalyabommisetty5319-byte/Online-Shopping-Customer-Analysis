from flask import Flask, jsonify, send_from_directory
import sqlite3
import os

app = Flask(__name__)

# Project paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

FRONTEND_FOLDER = os.path.join(BASE_DIR, "frontend")
DATABASE = os.path.join(BASE_DIR, "database", "shopping.db")
VISUALIZATION_FOLDER = os.path.join(BASE_DIR, "visualizations")


# Database connection
def get_database_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


# HOME - DISPLAY DASHBOARD
@app.route("/")
def home():
    return send_from_directory(FRONTEND_FOLDER, "index.html")


# FRONTEND FILES (CSS AND JAVASCRIPT)
@app.route("/<path:filename>")
def frontend_files(filename):
    return send_from_directory(FRONTEND_FOLDER, filename)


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


# VISUALIZATION IMAGES
@app.route("/visualizations/<filename>")
def get_visualization(filename):
    return send_from_directory(VISUALIZATION_FOLDER, filename)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)