#!/usr/bin/env python3
"""Entry for make.fun bounty "It Works on My Machine: One Line Excuse".

Writes one line -- the excuse that comes right after "it works on my
machine" -- to /output/entry.txt. Pure standard library, deterministic:
the same line on every run.
"""

import os

LINE = (
    "It works on my machine \u2014 the one laptop where the cache is from "
    "Tuesday, the env var is still called FINAL_v2_REAL, and the client "
    "clicked twice at 3 a.m. while I watched it die."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
