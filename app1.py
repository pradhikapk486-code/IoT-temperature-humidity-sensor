from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import sqlite3

app= Flask(__name__)
CORS(app)

DATABASE="sensor_data.db"

def initialize_database():

    connection=sqlite3.connect(DATABASE)
    cursor=connection.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS sensor_data(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP NOT NULL,
        temperature REAL NOT NULL,
        humidity REAL NOT NULL
)
""")
    
    cursor.execute("""
    CREATE INDEX IF NOT EXISTS idx_timestamp
    ON sensor_data(timestamp)
""")
    
    connection.commit()
    connection.close()

initialize_database()

@app.route("/sensor", methods=["POST"])
def receive_sensor_data():

    data=request.get_json()

    if not data:
        return jsonify({"error":"No JSON data received"}), 400
    
    if "readings" not in data:
        return jsonify({"error":"no readings found"}), 400

    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    for reading in data["readings"]:

        temperature = float(reading["temperature"])
        humidity = reading["humidity"]
        timestamp = reading["timestamp"]
        print("helloooooo!!!",temperature,humidity,timestamp)
        cursor.execute("""
        INSERT INTO sensor_data(timestamp, temperature, humidity)
        VALUES (?, ?, ?)
        """, (timestamp, temperature, humidity))
   

    connection.commit()
    cursor.execute("SELECT COUNT(*) FROM sensor_data")
    print(cursor.fetchone()[0]) 
    connection.close()

    return jsonify({
        "message": "Sensor data stored successfully!"
    }), 201

@app.route("/data", methods=["GET"])
def get_sensor_data():

    start = request.args.get("start")
    end = request.args.get("end")

    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    cursor = connection.cursor()

    

    if start and end:

        cursor.execute("""
            SELECT *
            FROM sensor_data
            WHERE timestamp BETWEEN ? AND ?
            ORDER BY timestamp
        """, (start, end))

    elif start:

        cursor.execute("""
            SELECT *
            FROM sensor_data
            WHERE timestamp >= ?
            ORDER BY timestamp
        """, (start,))

    elif end:

        cursor.execute("""
            SELECT *
            FROM sensor_data
            WHERE timestamp <= ?
            ORDER BY timestamp
        """, (end,))

    else:

        cursor.execute("""
            SELECT *
            FROM sensor_data
            ORDER BY timestamp
        """)

    rows = cursor.fetchall()

    connection.close()

    return jsonify([dict(row) for row in rows])

@app.route("/") 
def home(): 
    return render_template("test.html")

if __name__=="__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)








