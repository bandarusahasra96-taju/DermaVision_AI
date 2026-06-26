import sqlite3

conn = sqlite3.connect("database/users.db")
cursor = conn.cursor()

try:
    cursor.execute("""
        ALTER TABLE patients 
        ADD COLUMN confidence REAL
    """)

    print("Confidence column added successfully!")

except sqlite3.OperationalError as e:
    print(e)

conn.commit()
conn.close()