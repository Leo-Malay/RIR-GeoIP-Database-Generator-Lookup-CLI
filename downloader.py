import requests
from pathlib import Path

def download(url, dest_dir: Path):
    dest_dir.mkdir(exist_ok=True)
    path = dest_dir / url.split("/")[-1]

    if path.exists():
        return path

    with requests.get(url, stream=True, timeout=30) as r:
        r.raise_for_status()
        with open(path, "wb") as f:
            for chunk in r.iter_content(8192):
                f.write(chunk)

    return path
