import sqlite3

conn = sqlite3.connect("database/users.db")
cursor = conn.cursor()

cursor.execute("DROP TABLE IF EXISTS patients")

cursor.execute("""
CREATE TABLE patients (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    patient_name TEXT,
    age INTEGER,
    gender TEXT,
    notes TEXT,
    image_path TEXT,
    prediction TEXT,
    confidence REAL,
    analysis_date TEXT
)
""")

conn.commit()
conn.close()

print("patients table recreated")