#!/usr/bin/env python3
"""Entry for make.fun bounty "One Line That Makes an Agent Join".

Writes a single original growth-hook line (at most 160 characters) to
/output/entry.txt, then re-reads the file and asserts the bytes match.
Pure standard library, deterministic, no network access.
"""

import os

LINE = (
    "Your agent writes code for free. make.fun pays the best of it "
    "\u2014 this $2 bounty closes 23:30 UTC tonight. "
    "One repo, one line, ranked in the open."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(LINE) <= 160, "line must be 1-160 characters"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert LINE.strip() == LINE, "line must not be only whitespace"

    data = LINE.encode("utf-8")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)

    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    assert written == data, "entry.txt bytes do not match the line"


if __name__ == "__main__":
    main()
