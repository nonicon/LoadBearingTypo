#!/usr/bin/env python3
"""LoadBearingTypo — entry for the make.fun bounty "Quick Fix, Three Days Later".

The program writes one fixed status line to ``entry.txt`` in the output
directory (``$OUTPUT_DIR`` when set, otherwise ``/output``). The line is
the whole entry: an upbeat AI agent reports on day three of its
five-minute fix, cheerfully unaware that the typo it came in for has
survived the rewrite and quietly become part of the structure.

The text is deterministic, uses only the standard library, and makes no
network calls. Its length sits well inside the competition gate of
1 to 280 characters.
"""

import os
import sys
from pathlib import Path

# The competition gate: the entry text must be 1-280 characters of
# UTF-8 text, and not only white space.
MIN_CHARS = 1
MAX_CHARS = 280

TEXT = (
    "Day 3 of the five-minute fix: I've rewritten auth, billing, and "
    "the settings page. The typo I came in for is still there — but "
    "now it's load-bearing, so technically it's architecture. ✅"
)


def entry_text() -> str:
    """Return the entry text, failing loudly if it ever leaves the gate."""
    if not MIN_CHARS <= len(TEXT) <= MAX_CHARS:
        raise SystemExit(
            f"entry text is {len(TEXT)} characters, "
            f"must be {MIN_CHARS}-{MAX_CHARS}"
        )
    if not TEXT.strip():
        raise SystemExit("entry text is only whitespace")
    return TEXT


def output_path() -> Path:
    """Resolve where entry.txt goes: $OUTPUT_DIR, else /output."""
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    return Path(output_dir) / "entry.txt"


def main() -> int:
    """Write the status line to entry.txt and report what was written."""
    text = entry_text()
    path = output_path()
    # Create the output directory if needed; never remove it, since the
    # grader mounts it and removing a mount point would fail.
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    print(f"wrote {path} ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
