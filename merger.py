from utils import pad_ip

def merge_ranges(rows):
    merged = []

    for start, end, rir, cc in rows:
        if not merged:
            merged.append([start, end, rir, cc])
            continue

        last = merged[-1]
        if last[1] + 1 == start and last[2] == rir and last[3] == cc:
            last[1] = end
        else:
            merged.append([start, end, rir, cc])

    for row in merged:
        row[0] = pad_ip(row[0])
        row[1] = pad_ip(row[1])

    return merged
