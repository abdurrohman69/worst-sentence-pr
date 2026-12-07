"""The Worst Sentence in a Code Review.

Writes the single worst sentence someone could hear in a code review
to /output/entry.txt.
"""

import os

ENTRY = (
    "I'm blocking this PR \u2014 not because the tests fail, "
    "but because you named a variable `temp2` and now I don't "
    "trust anything in this diff."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
