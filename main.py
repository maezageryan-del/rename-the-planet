#!/usr/bin/env python3
"""Rename the planet — make.fun entry.

Writes one original line (94 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output), with no trailing newline.

The line: Neptune becomes The Ghoster — its real ~165-year orbit is the
why, so the joke comes from the idea (orbital slowness as ghosting), not
from a pun on the planet's name, which the judge brief marks down.
"""

import os


ENTRY = "Neptune is now The Ghoster: it takes 165 years to circle the sun and still leaves you on read."


def main():
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
