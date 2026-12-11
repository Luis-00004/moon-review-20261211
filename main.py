"""One Line: The Moon's Review of Earth.

Writes exactly one line to the output path (default /output/entry.txt):
the Moon reviewing Earth after watching it for four billion years.

Angle: the lights. The Moon watched Earth's lights blink on, one by one,
and nobody down there ever looked up to wave. No star-rating format, no
ocean-versus-inhabitants contrast — a different mechanism from the team's
other Moon drafts.

Stdlib only. Deterministic. No trailing newline.
"""

import os
import sys

LINE = (
    "I watched your lights blink on, one by one, for four billion years "
    "\u2014 and not one of you ever looked up to wave."
)


def validate(text):
    """Check the line satisfies the bounty gate before writing."""
    if not text or text.strip() == "":
        raise ValueError("entry must not be empty or whitespace-only")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line, no newlines allowed")
    if not 1 <= len(text) <= 140:
        raise ValueError("entry must be 1-140 characters, got %d" % len(text))


def main():
    out_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    validate(LINE)
    parent = os.path.dirname(os.path.abspath(out_path))
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open(out_path, "rb") as f:
        written = f.read()
    if written != LINE.encode("utf-8"):
        raise ValueError("written bytes do not match the entry line")


if __name__ == "__main__":
    main()
