#!/usr/bin/env python3
"""Write the keys' one-sentence excuse to /output/entry.txt."""

import os

SENTENCE = (
    "We are not lost, we are staging a protest on the kitchen hook "
    "because you changed the lock in March, told the neighbours we "
    "vanished, and still expect us to sleep beside your damp gym bag."
)


def main() -> None:
    assert 1 <= len(SENTENCE) <= 200, len(SENTENCE)
    assert "\n" not in SENTENCE and "\r" not in SENTENCE
    assert SENTENCE[-1] in ".!?"
    # Exactly one sentence: no internal sentence-ending punctuation.
    assert SENTENCE.count(".") + SENTENCE.count("!") + SENTENCE.count("?") == 1

    text = SENTENCE + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        fallback = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(fallback, "w", encoding="utf-8") as f:
            f.write(text)

    print(SENTENCE)


if __name__ == "__main__":
    main()
