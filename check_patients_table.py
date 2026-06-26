import sqlite3

conn = sqlite3.connect("database/users.db")
cursor = conn.cursor()

cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
tables = cursor.fetchall()

print("Tables:")
for t in tables:
    print(t[0])

print("\nPatients table columns:")
cursor.execute("PRAGMA table_info(patients);")
columns = cursor.fetchall()

for col in columns:
    print(col)

conn.close()