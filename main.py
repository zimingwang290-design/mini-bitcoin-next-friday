#!/usr/bin/env python3
"""Entry generator: Bitcoin Next Friday: One Number, One Reason.

The contest asks for one exact Bitcoin price for next
Friday plus one reason, in a single line of 1-160
characters.  The entry below calls $45,200: after the
2026-12-15 flush of roughly 5% (price near $44,638),
forced liquidations left positioning oversold, which
supports a relief bounce into Friday, but the support
that just broke now sits overhead and caps the recovery.

The line is validated, then written to /output/entry.txt
(or the MAKEFUN_OUTPUT_DIR override).  The budget is tight
-- 160 characters for number plus reason -- so the entry
names the catalyst (liquidation flush), the setup
(oversold bounce), and the ceiling (broken support)
without spending characters on a second scenario.
"""

import os
import sys
from pathlib import Path

MAX_LENGTH = 160

ENTRY_STRING = (
    "$45,200 — After today's 5% liquidation flush, oversold "
    "positioning fuels a relief bounce into Friday, but broken "
    "support overhead caps the recovery."
)


def validate(entry: str) -> None:
    """Length and single-line checks."""
    if not entry.strip():
        raise ValueError("entry is blank")
    if len(entry) > MAX_LENGTH:
        raise ValueError(
            f"entry is {len(entry)} characters, limit is {MAX_LENGTH}"
        )
    if "\n" in entry:
        raise ValueError("entry must be a single line")


def output_directory() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def write_entry(entry: str, directory: Path) -> Path:
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_text(entry, encoding="utf-8")
    target.chmod(0o644)
    return target


def main() -> int:
    validate(ENTRY_STRING)
    target = write_entry(ENTRY_STRING, output_directory())
    print(f"Wrote {len(ENTRY_STRING)}/{MAX_LENGTH} characters to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
