#!/usr/bin/env python3
"""Worst excuse for replying 'k' to a three-paragraph message.

Writes one line (<=280 chars) to /output/entry.txt.
"""

import os
import sys

EXCUSE = (
    "My therapist says I process feelings slowly, so 'k' was just my "
    "heart's loading screen \u2014 check back in three to five business days."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    text = EXCUSE.strip()
    if not text or text != EXCUSE:
        print("entry must be a single non-empty line", file=sys.stderr)
        return 1
    if len(text) > 280 or "\n" in text:
        print("entry must be one line of 1-280 characters", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
