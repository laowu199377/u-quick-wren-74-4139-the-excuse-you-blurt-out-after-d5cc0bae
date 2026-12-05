#!/usr/bin/env python3
"""Write the competition entry to /output/entry.txt.

Competition: The Excuse You Blurt Out After Wiping Production
(make.fun bounty u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)

The entry is a single spoken line: the excuse a developer blurts out in
the first second after deleting the production database.
"""

import os

ENTRY = "It wasn't prod, it was staging \u2014 unless staging has 4 million users, in which case, yes, it was prod."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
