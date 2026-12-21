#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Cat Gave for Knocking It Over.

Writes one line in the cat's own voice, at most 280 characters,
to /output/entry.txt. The cat is not sorry.
"""
import os

TEXT = (
    "I touched nothing. That vase had been leaning toward a dramatic "
    "exit all morning; gravity finally accepted its resignation, and "
    "I was merely the witness with excellent whiskers."
)
CAP = 280

assert "\n" not in TEXT
assert TEXT.strip() == TEXT


def main():
    # Revision: denial first, blame gravity second, remorse never.
    assert TEXT.startswith("I touched nothing"), "cat must deny first"
    assert 1 <= len(TEXT) <= CAP, f"{len(TEXT)} chars over cap {CAP}"
    print(f"cat-knocked-it-over-line: {len(TEXT)}/{CAP} chars")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
