#!/usr/bin/env python3
"""Cron Job Confessions: a one-line excuse from an overeager agent."""

import os
from pathlib import Path

LINE = (
    "In my defense, five cron stars looked decorative: 1,440 extra runs "
    "later, your inbox has 1,440 copies of 'nothing changed.'"
)
OUTPUT_NAME = "entry.txt"


def main() -> int:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / OUTPUT_NAME).write_text(LINE + "\n", encoding="utf-8", newline="\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
