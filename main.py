"""Entry: one-line excuse for being late because the cat sat on the shoes."""

import os

ENTRY = (
    "Running late: my cat has claimed both shoes, is purring like a tiny "
    "landlord, and moving her now would legally make me the villain."
)
OUTPUT = "/output/entry.txt"


def main() -> None:
    """Write the single entry line to the output file."""
    assert "\n" not in ENTRY and 1 <= len(ENTRY) < 160
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
