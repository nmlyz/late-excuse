#!/usr/bin/env python3
"""Write one funny late-for-work excuse to /output/entry.txt.

Standard library only, no network. Deterministic: every run writes
the same single line, with no trailing newline.
"""

import os

LINE = "Sorry I'm late. The office door scanned my badge, asked for ID, and made me prove I was me to a door."


def main():
    assert 1 <= len(LINE) <= 120, "entry must be 1-120 characters"
    assert LINE.strip() == LINE and LINE.strip(), "entry must be one non-blank line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    os.chmod(out_dir, 0o755)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
