"""Download a pinned public curriculum snapshot; no account access needed."""
import concurrent.futures
import json
import pathlib
import time
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[1]
CACHE = ROOT / "curriculum"


def fetch(path):
    target = CACHE / path
    if target.exists():
        return
    for attempt in range(4):
        try:
            url = f"https://raw.githubusercontent.com/freeCodeCamp/freeCodeCamp/{SHA}/{path}"
            data = urllib.request.urlopen(url, timeout=60).read()
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)
            return
        except Exception:
            if attempt == 3:
                raise
            time.sleep(attempt + 1)


if __name__ == "__main__":
    tree = json.loads((ROOT.parent / "fcc-tree.json").read_text())
    SHA = tree["sha"]
    CACHE.mkdir(parents=True, exist_ok=True)
    (CACHE / "revision.json").write_text(json.dumps({"repository": "https://github.com/freeCodeCamp/freeCodeCamp", "commit": SHA}, indent=2))
    structure = "curriculum/structure/superblocks/python-v9.json"
    fetch(structure)
    course = json.loads((CACHE / structure).read_text())
    blocks = [b for c in course["chapters"] if c.get("chapterType") != "exam" for m in c["modules"] for b in m["blocks"]]
    paths = [x["path"] for x in tree["tree"] if x["type"] == "blob" and (any(x["path"].startswith(f"curriculum/challenges/english/blocks/{b}/") for b in blocks) or x["path"] in [f"curriculum/structure/blocks/{b}.json" for b in blocks] or x["path"] == "LICENSE.md")]
    with concurrent.futures.ThreadPoolExecutor(max_workers=12) as pool:
        for i, _ in enumerate(pool.map(fetch, paths), 1):
            if i % 100 == 0:
                print(f"Downloaded {i}/{len(paths)} files", flush=True)
    print(f"Downloaded {len(paths)} files across {len(blocks)} blocks at {SHA}")
