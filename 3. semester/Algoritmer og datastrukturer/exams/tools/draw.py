#!/usr/bin/env python3
"""Open the drawing editor, optionally pre-filled:  python tools/draw.py "bst 42 15 68 8 30"."""
import sys
import webbrowser
from pathlib import Path
from urllib.parse import quote

PAGE = Path(__file__).resolve().parent.parent / "draw" / "index.html"


def build_url(text: str) -> str:
    url = PAGE.as_uri()
    return url + "#" + quote(text) if text else url


def main(argv: list[str]) -> int:
    url = build_url(" ".join(argv).strip())
    if not PAGE.exists():
        print(f"warning: {PAGE} does not exist yet", file=sys.stderr)
    try:
        ok = webbrowser.open(url)
    except Exception:
        ok = False
    if not ok:
        print("could not start a browser, open this URL yourself:")
    print(url)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
