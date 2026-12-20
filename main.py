"""One-line dog text: 11 minutes alone, one shoe relocated, chicken due."""

import os

ENTRY = (
    "emergency: you left 11 minutes ago and the house is empty forever. "
    "i moved your shoe to the garden for morale. bring chicken, "
    "i'll explain nothing."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert ENTRY.strip() and "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
