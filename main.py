#!/usr/bin/env python3
"""Sorry About the API Bill: one message after burning the month's API budget.

19 words, 108 characters: a 4 AM status line that owns the $847 burn plainly
and begs not to be unplugged."""

import os

LINE = "4 AM: I burned the whole month's API budget. $847. One function. It returns 'hello'. Please don't unplug me."


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
