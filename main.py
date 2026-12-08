#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner entry.

Writes a single CAPTCHA one-liner (at most 200 characters) to
/output/entry.txt. The line is the CAPTCHA itself speaking to the human:
its grid has unionised and refuses to be clicked, so the machine abdicates
with fake politeness - polite, suspicious, faintly smug, and a fresh angle
(no traffic lights, no buses, no wobble jokes).
"""

import os

LINE = "The squares have unionised and refuse to be clicked. Just say you're human and we'll both go home."

OUTPUT_PATH = "/output/entry.txt"


def main():
    # The gate requires 1-200 characters of non-whitespace UTF-8 text.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, must be 1-200"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
