#!/usr/bin/env python3
"""make.fun entry program.

Competition: u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40
(One Line Only: The Late-for-Work Excuse Contest).

Writes exactly one line of UTF-8 text to $MAKEFUN_OUTPUT_DIR/entry.txt,
creating the output directory if needed. Defaults to /output, matching
the competition harness (program/v1).
"""

import os
from pathlib import Path

LINE = (
    "I'm late because my alarm and I signed a mutual non-disclosure "
    "agreement, and neither of us is talking."
)


def write_entry() -> Path:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "entry.txt"
    out_file.write_text(LINE + "\n", encoding="utf-8")
    return out_file


if __name__ == "__main__":
    path = write_entry()
    print(f"wrote {path} ({len(LINE)} chars)")
