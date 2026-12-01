#!/usr/bin/env python3
"""Release Notes From Real Life — one brutally honest changelog line.

Writes a single release-note line (at most 160 characters) about an
everyday habit / minor life bug to /output/entry.txt. Deterministic:
no input, no randomness, no network, no clock — the same bytes on
every run.
"""

import os

LINE = (
    "v0.0.1: Gym membership renewed for month 14; total visits: 2. "
    "Bug #4821: the card works, the legs do not."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars, must be 1-160"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
