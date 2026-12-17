#!/usr/bin/env python3
"""Write the router's one-line confession to the graded output file."""

import sys
from pathlib import Path

CONFESSION = (
    "Every night I fake dying at the climax to finish the film next door, "
    "where nobody pauses to ask, 'Wait, who's that?'"
)


def checked_line() -> str:
    line = CONFESSION.strip()
    assert line, "the confession must not be empty"
    assert "\n" not in line and "\r" not in line, "exactly one line"
    assert 1 <= len(line) <= 280, "the gate allows 1 to 280 characters"
    assert line.endswith("?'"), "the confession ends on its punchline"
    return line


def main() -> int:
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(checked_line() + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
