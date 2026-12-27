"""Smoke detector restaurant review, one line."""

import os

ENTRY = (
    "One star: the toast reached charcoal, the eggs went missing in the "
    "smoke, and I have screamed at this kitchen three times tonight."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
