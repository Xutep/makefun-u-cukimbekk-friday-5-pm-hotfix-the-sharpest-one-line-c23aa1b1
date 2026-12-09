#!/usr/bin/env python3
"""Friday 5 PM Hotfix: the sharpest one-line commit message.

Writes exactly one line -- the git commit message for a Friday 5 PM
production hotfix -- to /output/entry.txt. Stdlib only, deterministic:
the same line on every run.
"""

import os

LINE = "hotfix: Friday 5pm deploy reverted, checkout back online"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
