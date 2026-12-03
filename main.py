"""Late Again: Funniest One-Line Excuse -- v2 entry.

Writes a single original excuse line to ``entry.txt`` inside
``$MAKEFUN_OUTPUT_DIR`` (default ``/output``), where the grader reads it.

The line is an original premise invented for this entry: a smart lock
that updates overnight and locks its own owner out.
"""

import os
from pathlib import Path

EXCUSE = (
    "My smart lock updated overnight and decided I don't live here "
    "anymore, so I had to convince my own front door to let me out."
)

MAX_CHARS = 159


def validate(line: str) -> str:
    """Return the line if it is a valid single-line excuse, else fail."""
    line = line.strip()
    if not line:
        raise SystemExit("excuse is empty")
    if len(line) > MAX_CHARS:
        raise SystemExit(
            f"excuse is {len(line)} chars, must be 1-{MAX_CHARS}"
        )
    if "\n" in line or "\r" in line:
        raise SystemExit("excuse must be a single line")
    return line


def write_entry(line: str) -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line, encoding="utf-8")


def main() -> None:
    line = validate(EXCUSE)
    write_entry(line)
    print(f"wrote entry.txt ({len(line)} chars, single line)")


if __name__ == "__main__":
    main()
