import sqlite3

connection = sqlite3.connect("sensor_data.db")
cursor = connection.cursor()

test_readings = [
    ("2026-10-07 21:00:00", 24.5, 55),
    ("2026-10-07 21:05:00", 24.8, 56),
    ("2026-10-07 21:10:00", 25.1, 57),
    ("2026-10-07 21:15:00", 25.4, 58),
    ("2026-10-07 21:20:00", 25.0, 57),
    ("2026-10-07 21:25:00", 25.7, 59),
    ("2026-10-07 21:30:00", 26.1, 60),
    ("2026-10-07 21:35:00", 26.4, 61),
    ("2026-10-07 21:40:00", 26.0, 60),
    ("2026-10-07 21:45:00", 25.6, 58)
]

for timestamp, temperature, humidity in test_readings:

    cursor.execute("""
        INSERT INTO sensor_data(timestamp, temperature, humidity)
        VALUES (?, ?, ?)
    """, (timestamp, temperature, humidity))


connection.commit()
connection.close()

print("Test readings added successfully!")