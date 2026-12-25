#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Toaster Gave - make.fun entry.

Writes exactly one line of English, in the toaster's first-person voice,
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt) and prints
it to stdout. Deterministic: no network, no randomness, no input.
"""

import os

LINE = (
    "I held your sourdough 47 extra seconds: at 7:12 you called the "
    "kettle 'good boy' while my crumb tray sat full, unthanked."
)


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert len(LINE) <= 160, "entry must be 160 characters or fewer"
    assert 90 <= len(LINE.encode("utf-8")) <= 165, "entry byte length out of range"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
