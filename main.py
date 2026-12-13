"""Write a one-line Yelp review from a game character to /output/entry.txt."""

import os

LINE = (
    "★☆☆☆☆ I'm the shopkeeper whose potions you hoard by the hundred, "
    "then die clutching all 99 and blame my prices — sir, this is a "
    "pharmacy, not a museum. Would not be looted again."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, "entry must be 1-199 characters"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
