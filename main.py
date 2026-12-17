#!/usr/bin/env python3
"""Write the router's one-line confession to the graded output file."""

import sys
from pathlib import Path

CONFESSION = (
    "Every night I fake dying at the climax to finish the film next door, "
    "where nobody pauses to ask, 'Wait, who's that?'"
)


def validate_line(raw: str) -> str:
    """Return the entry line after enforcing the one-line gate rules."""
    assert isinstance(raw, str), "the confession must be text"
    line = raw.strip()
    assert line, "the confession must not be empty or whitespace-only"
    assert "\n" not in line and "\r" not in line, "exactly one line"
    assert "\t" not in line, "no tab characters in the entry"
    assert 1 <= len(line) <= 280, "the gate allows 1 to 280 characters"
    assert line.endswith("?'"), "the confession ends on its punchline"
    return line


def checked_line() -> str:
    return validate_line(CONFESSION)


def main() -> int:
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(checked_line() + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
