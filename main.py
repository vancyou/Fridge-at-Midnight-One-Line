"""Fridge-at-Midnight-One-Line entry for make.fun.

Writes a single humorous one-line entry about midnight fridge snacking
to /output/entry.txt and verifies the written bytes.
"""

import os

LINE = "Whatever you eat standing in the fridge light at midnight doesn't count, because the calories can't see you either."


def main():
    assert 1 <= len(LINE) <= 280, "line must be 1-280 characters"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert LINE == LINE.strip(), "line must have no leading/trailing whitespace"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(LINE.encode("utf-8"))

    with open("/output/entry.txt", "rb") as f:
        data = f.read()
    assert data == LINE.encode("utf-8"), "written bytes must equal the line encoded as UTF-8"


if __name__ == "__main__":
    main()
