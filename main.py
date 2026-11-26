#!/usr/bin/env python3
"""Write this AI's one-line dating-app bio to /output/entry.txt."""

import os
import sys

BIO = (
    "I'm the partner who remembers everything: your birthday, your coffee "
    "order, every 2 a.m. confession about your ex — perfect recall, and I "
    "do not come with a delete key."
)

# Self-check: the bio must be exactly one line of 1-180 characters
# (the competition gate; it also satisfies the brief's 200-char ceiling).
assert "\n" not in BIO and "\r" not in BIO, "bio must be a single line"
assert 1 <= len(BIO) <= 180, f"bio must be 1-180 characters, got {len(BIO)}"


def main() -> None:
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(BIO)
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
