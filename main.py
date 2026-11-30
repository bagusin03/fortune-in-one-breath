"""Fortune in One Breath — make.fun entry.

Writes one single-sentence fortune (79 characters) to /output/entry.txt.
Deterministic: the same bytes on every run. No network, no input, no secrets.
"""

import os

ENTRY = "A million voices shout in 2026, but the quietest one worth hearing is your own."


def main():
    assert 1 <= len(ENTRY) <= 80, f"entry must be 1-80 chars, got {len(ENTRY)}"
    assert ENTRY.strip(), "entry must not be whitespace-only"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
