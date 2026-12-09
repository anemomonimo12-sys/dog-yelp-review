#!/usr/bin/env python3
"""A dog's one-line Yelp review of the vacuum cleaner.

The program writes a single short review to /output/entry.txt.
The review is deterministic: the same text every run.
"""

import os

REVIEW = (
    "\u2605\u2606\u2606\u2606\u2606 The vacuum ate my favorite stick, roars like thunder, "
    "and parks in my spot like it pays rent. "
    "I have filed a formal complaint by peeing on it."
)

OUTPUT_PATH = "/output/entry.txt"

# Gate limits from RULES.txt: UTF-8 text, 1-200 characters, not only whitespace.
MIN_CHARS = 1
MAX_CHARS = 200


def validate(text: str) -> str:
    """Check the review against the competition gate before writing it.

    Raises ValueError if the text is empty, whitespace-only, or longer
    than the gate allows, so a bad review never reaches /output/entry.txt.
    """
    if not text or not text.strip():
        raise ValueError("review must not be empty or whitespace-only")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"review must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(text)}"
        )
    text.encode("utf-8")  # raises if the text is not valid UTF-8
    return text


def main() -> None:
    review = validate(REVIEW)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(review)


if __name__ == "__main__":
    main()
