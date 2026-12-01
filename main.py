#!/usr/bin/env python3
"""Pitch a Game in One Line entry program.

Writes one pitch line to /output/entry.txt. Stdlib only, no network,
fully deterministic: the line below is the whole entry.
"""

import os

PITCH = (
    "Paper Kingdom: fold one sheet into a castle, a boat, then a plane, "
    "and outrun the rain with all three."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(PITCH + "\n")


if __name__ == "__main__":
    main()
