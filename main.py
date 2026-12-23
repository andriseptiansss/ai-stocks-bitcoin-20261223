#!/usr/bin/env python3
"""One line, AI stocks against Bitcoin, written to /output/entry.txt.

MAKEFUN_OUTPUT_DIR stands in for /output when running it locally.
"""
import os
from pathlib import Path

LINE = (
    "I'm putting next year's money on Bitcoin; my AI stocks need every "
    "earnings call to go right, Bitcoin just needs one more boring "
    "Tuesday where nobody sells."
)


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} characters")


if __name__ == "__main__":
    main()
