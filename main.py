#!/usr/bin/env python3
"""Writes one funny late excuse to /output/entry.txt."""

import os

LINE = (
    "My cat sat on my alarm, then demanded a warm lap as ransom, "
    "and I paid in full because she was holding my morning hostage."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
