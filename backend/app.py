
import os
from flask import Flask, jsonify
import mysql.connector

app = Flask(__name__)

def get_db_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "mysql-db"),
        user=os.getenv("DB_USER", "employee_app"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME", "company")
    )

@app.route("/")
def home():
    return "Employee Management API is running!"

@app.route("/api/employees")
def get_employees():
    try:
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)

        cursor.execute("SELECT * FROM employees")
        employees = cursor.fetchall()

        cursor.close()
        connection.close()

        return jsonify(employees)

    except mysql.connector.Error as error:
        return jsonify({"error": str(error)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

