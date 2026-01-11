from downloader import download
from parser import parse_rir_file
from merger import merge_ranges
from database import insert_rows
from tester import run_tests
from tqdm import tqdm

def run_pipeline(urls, conn, download_dir):
    for url in tqdm(urls, desc="Processing RIRs"):
        file = download(url, download_dir)

        print(f"{file.name}: Parsing file")
        rows, tests = parse_rir_file(file)

        print(f"{file.name}: Merging range")
        merged = merge_ranges(rows)

        print(f"{file.name}: Inserting to DB")
        insert_rows(conn, merged)

        passed, total = run_tests(conn, tests)
        print(f"{file.name}: {passed}/{total} tests passed")
