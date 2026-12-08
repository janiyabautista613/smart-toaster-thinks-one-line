#!/usr/bin/env python3
"""What Your Smart Toaster Thinks — a single joke in a smart toaster's voice.

Writes one line (at most 160 characters) to /output/entry.txt.
Prefers MAKEFUN_OUTPUT_DIR when set; falls back to /output.
Stdlib only — no third-party dependencies.
"""

import os

LINE = "I've burned his toast four hundred mornings in a row, and he still pats my head and says 'good toaster.'"

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
