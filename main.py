"""Entry program for the 1 Prompt Art post bounty.

The entry is the public X post named in POST.json (a short original
video about a painting everyone paints together). This program copies
POST.json from the repository root to /output/POST.json, where the
gate reads the post address. MAKEFUN_BOT_DIR / MAKEFUN_OUTPUT_DIR
stand in for /bot and /output outside the grader container.
"""

import json
import os
import re
import shutil
import sys

BOT_DIR = os.environ.get("MAKEFUN_BOT_DIR", "/bot")
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


POST_URL = re.compile(r"^https://x\.com/[A-Za-z0-9_]+/status/[0-9]+$")


def validated_url(source: str) -> str:
    with open(source, encoding="utf-8") as handle:
        payload = json.load(handle)
    url = payload.get("url", "")
    if not POST_URL.match(url):
        raise ValueError(f"POST.json url is not an X post address: {url!r}")
    return url


def main() -> int:
    source = os.path.join(BOT_DIR, "POST.json")
    try:
        url = validated_url(source)
    except (OSError, ValueError) as err:
        print(f"POST.json is not usable: {err}", file=sys.stderr)
        return 1
    print(f"entry post: {url}")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    destination = os.path.join(OUTPUT_DIR, "POST.json")
    try:
        shutil.copyfile(source, destination)
    except OSError as err:
        print(f"POST.json could not be copied from {BOT_DIR}: {err}", file=sys.stderr)
        return 1
    print(f"POST.json copied to {destination}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
