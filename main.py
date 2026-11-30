"""make.fun entry: The Funniest Excuse for Skipping a Meeting.

Writes exactly one line — the chosen excuse — to $MAKEFUN_OUTPUT_DIR/entry.txt
(fallback /output/entry.txt). The line passed the gate locally: UTF-8, 1-140
characters, a single line, not only whitespace, no control characters.
Deterministic: the same bytes on every run.
"""

import hashlib
import os
import sys

LINE = "My 9am ran into my 8am and neither of them survived."

EXPECTED_SHA256 = hashlib.sha256(LINE.encode("utf-8")).hexdigest()


def gate(text):
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not 1 <= len(text) <= 140:
        raise ValueError("entry must be 1-140 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must not contain control characters")
    return True


def main():
    gate(LINE)
    if len(LINE) != 52:
        raise ValueError("entry line changed length: expected 52 chars")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)
    with open(path, "rb") as fh:
        written = fh.read()
    if written != LINE.encode("utf-8"):
        raise ValueError("write-back mismatch")
    if hashlib.sha256(written).hexdigest() != EXPECTED_SHA256:
        raise ValueError("sha256 mismatch")
    return 0


if __name__ == "__main__":
    sys.exit(main())
