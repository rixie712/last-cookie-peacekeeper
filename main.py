"""Last Christmas cookie excuse, revised after team review.

The brief puts the excuse first, so the line frames eating the
cookie as a public service: one cookie left means a family fight.
Short, family friendly, no brands, under 120 characters.
"""

import os

EXCUSE = (
    "One cookie left would have started a family argument, "
    "so I ate it to keep the peace. You're welcome."
)


def main() -> None:
    assert "\n" not in EXCUSE, "excuse must stay one line"
    assert len(EXCUSE) <= 120, len(EXCUSE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
