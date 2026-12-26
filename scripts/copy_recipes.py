"""Copy the published recipe collection into a folder.

    python3 scripts/copy_recipes.py <folder>

Any error ends the run, so that a half copy never replaces the last good one.
"""
import json
import re
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

SOURCE = "https://boroylab.github.io/recipes/"
MAX_BYTES = 5_000_000
ATTEMPTS = 6
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")


def fetch(path: str, optional: bool = False):
    request = urllib.request.Request(SOURCE + path, headers={"User-Agent": "hoppybrew-old-address"})
    for attempt in range(1, ATTEMPTS + 1):
        try:
            with urllib.request.urlopen(request, timeout=30) as answer:
                body = answer.read(MAX_BYTES + 1)
            break
        except urllib.error.HTTPError as error:
            if optional and error.code == 404:
                return None
            # GitHub Pages answers 503 or 429 when it is asked too much at once.
            if error.code not in (429, 500, 502, 503, 504) or attempt == ATTEMPTS:
                raise
        except (urllib.error.URLError, TimeoutError):
            if attempt == ATTEMPTS:
                raise
        time.sleep(3 * attempt)
    if len(body) > MAX_BYTES:
        raise SystemExit(f"{path} is larger than {MAX_BYTES} bytes")
    return body


def main(folder: Path) -> None:
    index = fetch("index.json")
    slugs = [entry["slug"] for entry in json.loads(index)["recipes"]]
    if not slugs or any(not SLUG.fullmatch(slug) for slug in slugs):
        raise SystemExit("index.json is not the index of the recipes")
    wanted = [("index.html", False), ("schema/recipe.schema.json", False), ("shops.json", True)]
    wanted += [(f"recipes/{slug}.json", False) for slug in slugs]
    wanted += [(f"ratings/{slug}.json", True) for slug in slugs]
    with ThreadPoolExecutor(2) as pool:
        bodies = list(pool.map(lambda item: fetch(*item), wanted))
    for (path, _), body in [(("index.json", False), index), *zip(wanted, bodies)]:
        if body is not None:
            target = folder / path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(body)
    print(f"{len(slugs)} recipes copied")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
