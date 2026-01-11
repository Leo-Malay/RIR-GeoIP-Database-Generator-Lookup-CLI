import sqlite3

def init_db(conn):
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS rir (
            start_ip TEXT,
            end_ip TEXT,
            region TEXT,
            cc TEXT
        )
    """)
    cur.execute("CREATE INDEX IF NOT EXISTS idx_ip ON rir(start_ip, end_ip)")
    conn.commit()

def insert_rows(conn, rows):
    conn.executemany(
        "INSERT INTO rir VALUES (?, ?, ?, ?)",
        rows
    )
    conn.commit()
