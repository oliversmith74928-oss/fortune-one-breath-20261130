#!/usr/bin/env python3
"""Fortune in One Breath — write one single-sentence fortune to entry.txt.

The fortune is a fixed, original line of wisdom for a person living in
2026. The program is deterministic: it writes the exact same bytes on
every run, using only the Python standard library, and writes only to
$MAKEFUN_OUTPUT_DIR/entry.txt (never into the repository directory).
"""

import os
import sys

FORTUNE = "Guard your attention \u2014 it is the one currency the feed cannot print."


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not output_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    text = FORTUNE.strip()
    if not 1 <= len(text) <= 80:
        print(f"fortune is {len(text)} chars, must be 1-80", file=sys.stderr)
        return 1
    if "\n" in text or not text.endswith("."):
        print("fortune must be a single sentence ending with a period", file=sys.stderr)
        return 1
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
