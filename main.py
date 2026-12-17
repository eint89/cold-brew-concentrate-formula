#!/usr/bin/env python3
"""Write one cold brew concentrate recipe to /output/entry.txt."""
import os

ENTRY = (
    "Mix 100g coarse coffee (sea-salt) + 500g filtered water (1:5) "
    "in a jar. Stir, cover, steep 16h at 20°C. "
    "Paper-strain; never squeeze grounds—bitter fines. "
    "Dilute 1:2 with water/ice."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
