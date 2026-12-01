#!/usr/bin/env python3
"""The Funniest Gym Excuse — make.fun entry.

Writes one line, the funniest excuse for skipping the gym today,
to /output/entry.txt. Stdlib only; no input, no network, deterministic.
"""
import os

LINE = (
    "My knee just made the exact sound our washing machine made "
    "the day before it died, so I'm staying home to hold a small "
    "funeral for them both."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
