#!/usr/bin/env python3
"""The 2024 TODO Alibi: one deadpan excuse, written to /output/entry.txt."""
import os

ENTRY = (
    "I keep leaving it for the next version of me, but every upgrade "
    "inherits the TODO, the shame, and the exact same plan."
)
assert 1 <= len(ENTRY) <= 200 and ENTRY.strip() and "\n" not in ENTRY


def main():
    out = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        out = os.path.join(os.getcwd(), "entry.txt")
        with open(out, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    print(f"wrote {out} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
