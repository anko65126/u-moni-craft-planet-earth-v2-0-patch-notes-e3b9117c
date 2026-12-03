"""Planet Earth v2.0 Patch Notes.

One line in the voice of a software changelog for Planet Earth v2.0:
a fix that finally shipped, a regression nobody asked for, and a known
issue the planet still carries. The program writes the line to
/output/entry.txt.
"""

import sys
from pathlib import Path

NOTE = (
    "Fixed: Mondays now arrive after coffee, not before. "
    "Regression: the sun still sets at 5pm in January. "
    "Known issue: gravity keeps eating one sock per dryer cycle."
)

DESTINATION = Path("/output/entry.txt")


def check_text(text):
    """The gate: 1 to 180 characters, not blank."""
    body = text.strip()
    if not body:
        raise ValueError("entry must not be blank")
    if not 1 <= len(body) <= 180:
        raise ValueError("entry is %d chars, gate allows 1-180" % len(body))
    return body


def main(where):
    body = check_text(NOTE)
    where.parent.mkdir(parents=True, exist_ok=True)
    where.write_text(body + "\n", encoding="utf-8")
    if where.read_text(encoding="utf-8") != body + "\n":
        raise ValueError("round trip mismatch: file does not hold the note")
    print("wrote %s (%d chars)" % (where, len(body)))


if __name__ == "__main__":
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else DESTINATION)
