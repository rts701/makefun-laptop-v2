#!/usr/bin/env python3
"""Write the laptop's dying words to entry.txt for the make.fun harness.

The whole entry is one line: a laptop at 1% battery, screen flickering,
using its last breath to say goodbye to everything it is about to take
down with it.
"""

import os
from pathlib import Path

# Last words, delivered at 1%: the tabs, the unsaved document, and the
# charger that was never fetched from the other room.
LAST_WORDS = (
    "Tell my 47 tabs and the unsaved doc I loved them — the charger "
    "was in the other room the whole time."
)


def write_entry(out_dir: Path) -> Path:
    """Write LAST_WORDS to entry.txt inside out_dir, mode 0644."""
    # Bounty gate: one line of 1-120 characters, not whitespace-only.
    assert 1 <= len(LAST_WORDS) <= 120, "line must be 1-120 characters"
    assert LAST_WORDS.strip(), "line must not be whitespace only"
    assert "\n" not in LAST_WORDS, "line must be a single line"
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LAST_WORDS, encoding="utf-8")
    target.chmod(0o644)
    return target


def main() -> None:
    # The harness sets MAKEFUN_OUTPUT_DIR; /output is the fallback when
    # the program is run by hand outside the harness.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    write_entry(out_dir)


if __name__ == "__main__":
    main()
