import random
from utils import pad_ip

def run_tests(conn, tests):
    cur = conn.cursor()
    passed = 0

    for start, end, rir, cc in tests:
        ip = pad_ip(random.randint(start, end))
        cur.execute("""
            SELECT region, cc
            FROM rir
            WHERE ? BETWEEN start_ip AND end_ip
            LIMIT 1
        """, (ip,))

        row = cur.fetchone()
        if row and row[0] == rir and row[1] == cc:
            passed += 1

    return passed, len(tests)
