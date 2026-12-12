#!/usr/bin/env python3
"""Entry: the excuse after 'it works on my machine'."""

import os

LINE = (
    "It works on my machine because my machine is the only one with the "
    "undocumented .env, the 2023 timezone, and a cache I have been afraid "
    "to clear since March."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
        os.chmod("/output/entry.txt", 0o644)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
