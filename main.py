#!/usr/bin/env python3
"""One-line ramen recipe entry for make.fun.

Creates /output if needed and writes the recipe line to /output/entry.txt.
"""

import os

ENTRY_LINE = (
    "Simmer 1L stock 20 min, 15ml soy, 10ml mirin, "
    "120g noodles 90 sec, ajitama halved, spring onion — rich, clean finish."
)

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE + "\n")
    print(f"Wrote {OUTPUT_FILE}")


if __name__ == "__main__":
    main()