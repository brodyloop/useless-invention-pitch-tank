#!/usr/bin/env python3
"""Useless invention pitch, entry 1: write one single-line pitch to /output/entry.txt.

The pitch sells the Sinker, a dining chair that lowers its sitter one inch
every hour: a named made-up object with a plain everyday job (sitting at the
table) that it fails to improve, sold to an investor with a straight face.
Chosen by the quality gate: concrete escalating detail (one inch an hour,
dessert, midnight), a deadpan payoff on the last beat, and no pun stretched
to fill the line.
"""

import os

LINE = "Meet the Sinker: a dining chair that lowers you one inch every hour — by dessert you're eye-level with the table, by midnight you're part of the floor, and you'll never have to decide when to leave."


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Self-check against the bounty gate: UTF-8 text, 1-200 chars, one line,
    # no trailing newline, byte-exact. Verified on first run: 198 chars.
    raw = open(os.path.join(out, "entry.txt"), "rb").read()
    text = raw.decode("utf-8")
    assert text == LINE, "entry.txt is not the exact line"
    assert 1 <= len(text) <= 200, "entry.txt outside the 1-200 char gate"
    assert "\n" not in text, "entry.txt must be a single line"
    assert not raw.endswith(b"\n"), "entry.txt must not end with a newline"
    print(f"entry.txt OK: {len(text)} chars, 1 line, {len(raw)} bytes")


if __name__ == "__main__":
    main()
