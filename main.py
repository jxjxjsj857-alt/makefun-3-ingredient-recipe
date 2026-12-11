"""Write the one-line recipe entry to /output/entry.txt.

Three cheap ingredients, one trick: toasting the pepper and emulsifying
pecorino with starchy pasta water off the heat, so the sauce turns to
glossy silk with no cream. Quantities and timing keep it cookable as
written, and the line stays inside the 160-character gate.
"""

import os

LINE = (
    "200g spaghetti, 60g pecorino, 2 tsp cracked black pepper: "
    "toast pepper 60s till smoky, toss off heat with 120ml pasta "
    "water till silk clings, no cream."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
