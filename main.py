"""The Printer's Defence — make.fun entry.

Writes the printer's own excuse, one line, to /output/entry.txt.
Deterministic, no network, no file reads outside this program.
"""

import os

LINE = (
    "I jammed on page 47, five minutes before the deadline. "
    "The report says sales doubled. I have seen the numbers. They did not."
)


def main() -> None:
    text = LINE
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
