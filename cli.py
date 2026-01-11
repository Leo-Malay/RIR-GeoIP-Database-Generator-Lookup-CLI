import argparse
import sqlite3
import ipaddress
from pathlib import Path
from pipeline import run_pipeline
from database import init_db
from utils import rir_region_name, get_country_name

def lookup_ip(ip_str, db_file):
    conn = sqlite3.connect(db_file)
    cur = conn.cursor()

    try:
        ip_int = int(ipaddress.ip_address(ip_str))
        ip_str_padded = str(ip_int).zfill(39)

        cur.execute("""
            SELECT region, cc
            FROM rir
            WHERE ? BETWEEN start_ip AND end_ip
            LIMIT 1
        """, (ip_str_padded,))

        row = cur.fetchone()
        if row:
            print(f"Region: {rir_region_name(row[0].upper())}  Country: {get_country_name(row[1])}")
        else:
            print("IP not found")
    finally:
        conn.close()


def main():
    parser = argparse.ArgumentParser(description="RIR - GeoIP DB Generator & Lookup")
    parser.add_argument("--urls", default="urls.txt", help="RIR URLs file")
    parser.add_argument("--db", default="geoip.db", help="SQLite DB file")
    parser.add_argument("--search", help="Search a single IP address")
    args = parser.parse_args()

    if args.search:
        lookup_ip(args.search, args.db)
        return

    urls = [u.strip() for u in open(args.urls) if u.strip()]
    conn = sqlite3.connect(args.db)
    init_db(conn)

    from pathlib import Path
    run_pipeline(urls, conn, Path("downloads"))

    conn.close()
    print("GeoIP database generated")


if __name__ == "__main__":
    main()
