"""A worn-out wallet leaves its one-line Yelp review of its owner."""

import os

ENTRY = (
    "★★☆☆☆ Payday cash moved in Friday; by Sunday a $64 'emergency' "
    "LED strip and a meditation app unopened since March had moved "
    "everyone out — I keep one receipt for emotional support."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
