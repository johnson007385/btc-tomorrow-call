"""Write tomorrow's BTC call to /output/entry.txt.

The call commits to one direction and target, names the catalyst
(short covering above the rebound high), and gives an exact,
checkable invalidation level. Deterministic: no randomness,
wall-clock, or network access.
"""

import os

ENTRY = (
    "Tomorrow BTC pushes through $47,684 to $47,920, as dip buyers "
    "who defended $46,286 trigger short covering above the rebound "
    "high toward the $48,168 ceiling. The call is dead on a "
    "one-hour close below $47,276, the 24-hour VWAP."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 400
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
