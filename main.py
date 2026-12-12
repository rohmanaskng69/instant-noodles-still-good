#!/usr/bin/env python3
"""One star from inside the packet.

This entry is a single pack of instant noodles leaving a Yelp review
of the person who boiled it at 2:15 in the morning, nine months after
its expiry date, tearing the seasoning packet open with his teeth.
The packet's verdict is deadpan: one of the two of them is still
good, and it is not the one holding the fork.

The program writes that one line to entry.txt in the output
directory. Deterministic output, no network, no secrets.
"""

import os

LINE = (
    "★☆☆☆☆ I expired in March. At 2:15 in December he tore my "
    "seasoning packet with his teeth and said, 'Still good.' "
    "Sir, one of us isn't."
)


def check_gate(line: str) -> None:
    """Gate: UTF-8 text of 1-199 characters, one line, star rating."""
    assert 1 <= len(line) <= 199, f"line is {len(line)} chars, gate is 1-199"
    assert "\n" not in line, "entry must be a single line"
    assert line.strip(), "entry must not be only whitespace"
    assert "★" in line, "entry must carry its star rating"


def main() -> None:
    check_gate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    os.chmod(path, 0o644)
    # Read back so a truncated or re-encoded write fails here,
    # not at grading time.
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == LINE, "entry.txt is not byte-identical to LINE"
    check_gate(written)


if __name__ == "__main__":
    main()
