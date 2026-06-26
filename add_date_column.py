import sqlite3

conn = sqlite3.connect("database/users.db")
cursor = conn.cursor()

try:
    cursor.execute("""
        ALTER TABLE patients 
        ADD COLUMN analysis_date TEXT
    """)

    print("Date column added!")

except sqlite3.OperationalError as e:
    print(e)

conn.commit()
conn.close()