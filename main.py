"""Writes one original line for a make.fun bounty to /output/entry.txt."""

import os

PARTS = [
    "WARNING: Contains one (1) human. May malfunction if unplugged ",
    "from Wi-Fi, requires food every 4 hours, and will blame the weather for everything.",
]
MAX_CHARS = 180  # gate: entry must be 1..180 characters


def entry_text():
    """Return the stripped entry, asserting it fits the gate."""
    text = "".join(PARTS).strip()
    assert 1 <= len(text) <= MAX_CHARS, "entry must fit the gate"
    return text


def main():
    """Write entry_text() to /output/entry.txt, falling back to ./entry.txt."""
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry_text())


if __name__ == "__main__":
    main()
