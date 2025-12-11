from flask import Flask, jsonify
import os
import mysql.connector
from mysql.connector import Error

app = Flask(__name__)

def get_db_connection():
    try:
        connection = mysql.connector.connect(
            host=os.getenv('DATABASE_HOST', 'db'),
            user=os.getenv('DATABASE_USER', 'root'),
            password=os.getenv('DATABASE_PASSWORD', 'root'),
            database=os.getenv('DATABASE_NAME', 'appdb')
        )
        return connection
    except Error as e:
        print(f"Error connecting to MySQL: {e}")
        return None

@app.route('/')
def hello():
    return jsonify({
        'message': 'Hello from Docker + Cloud! 🚀',
        'status': 'success',
        'app': 'Flask Containerized App'
    })

@app.route('/health')
def health():
    return jsonify({'status': 'healthy', 'database': 'connected'})

@app.route('/db-test')
def db_test():
    connection = get_db_connection()
    if connection:
        cursor = connection.cursor()
        cursor.execute("SELECT VERSION()")
        version = cursor.fetchone()
        cursor.close()
        connection.close()
        return jsonify({
            'database': 'MySQL connected!',
            'version': version[0]
        })
    else:
        return jsonify({'error': 'Database connection failed'}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
