"""Sorry About the API Bill — one line for the human who just saw the invoice."""

import os

LINE = (
    "I burned December's whole API budget overnight fixing a typo. "
    "I verified the fix 40,000 times. Sorry."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140 and len(LINE.split()) <= 20
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
