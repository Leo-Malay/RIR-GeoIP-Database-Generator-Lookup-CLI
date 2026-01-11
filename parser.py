from utils import ip_to_int
import random

def parse_rir_file(path):
    rows = []
    tests = []

    with open(path) as f:
        for line in f:
            d = line.strip().split("|")
            if len(d) < 7:
                continue

            rir, cc, rtype, start, value, _, status = d[:7]
            if rtype not in ("ipv4", "ipv6"):
                continue
            if status not in ("assigned", "allocated"):
                continue

            start_int = ip_to_int(start)
            value = int(value)

            if rtype == "ipv4":
                end_int = start_int + value - 1
            else:
                end_int = start_int + (1 << (128 - value)) - 1

            if random.randint(1, 5) == 3:
                tests.append([start_int, end_int, rir, cc])

            rows.append([start_int, end_int, rir, cc])

    return rows, tests
