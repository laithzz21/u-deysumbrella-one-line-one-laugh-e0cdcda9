#!/usr/bin/env python3
"""One-line joke entry for make.fun bounty u-deysumbrella-one-line-one-laugh-e0cdcda9.

The entry line is printed to stdout and also written to the output
location chosen by the make.fun harness, so the grader can read it.
"""

import os
from pathlib import Path

ENTRY_LINE = "My Wi-Fi died for five minutes, so I talked to my family. Nice people. Terrible connection."

# The bounty caps entries at 140 characters; keep the line well under it.
assert len(ENTRY_LINE) <= 140, "entry line exceeds the 140-character cap"


def resolve_output_path() -> Path:
    """Pick where the entry text goes, without touching the repo."""
    explicit = os.environ.get("MAKEFUN_OUTPUT")
    if explicit:
        return Path(explicit)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return Path(output_dir) / "entry.txt"
    return Path("/tmp/makefun-u-deysumbrella/entry.txt")


def main() -> None:
    # Print first so the line is visible even if writing fails.
    print(ENTRY_LINE, flush=True)
    output_path = resolve_output_path()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY_LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
