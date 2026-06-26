import sqlite3

bad = "database/users.db"
good = "database/final_recovered.db"

src = sqlite3.connect(bad)
dst = sqlite3.connect(good)

src.row_factory = sqlite3.Row

try:
    tables = src.execute(
        "SELECT name FROM sqlite_master WHERE type='table'"
    ).fetchall()

    print("Found tables:", tables)

    for table in tables:
        name = table[0]
        print("Recovering:", name)

        columns = src.execute(
            f"PRAGMA table_info({name})"
        ).fetchall()

        column_names = [c[1] for c in columns]

        dst.execute(
            f"CREATE TABLE IF NOT EXISTS {name} ({','.join(column_names)})"
        )

        rows = src.execute(
            f"SELECT * FROM {name}"
        ).fetchall()

        for row in rows:
            placeholders = ",".join(["?"] * len(row))
            dst.execute(
                f"INSERT INTO {name} VALUES ({placeholders})",
                tuple(row)
            )

    dst.commit()
    print("Recovery finished")

except Exception as e:
    print("Recovery failed:", e)

finally:
    src.close()
    dst.close()