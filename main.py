"""Write the doomsday prediction to /output/entry.txt."""

import os

LINE = (
    "The world ends October 10, 2027: the ten days October skipped in 1582 "
    "come back at once — everyone wakes ten days older, nobody gets a "
    "weekend, and all ten are Mondays."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, "entry must fit the 200-character gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
