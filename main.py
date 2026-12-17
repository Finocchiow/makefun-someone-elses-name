#!/usr/bin/env python3
"""Write one dependency excuse line to /output/entry.txt.

The joke is blame, not bloat: the dependency is hired as a scapegoat
whose name can appear in the stack trace at 3 a.m.
"""
import os
from pathlib import Path

LINE = (
    "I don't need its code. I need someone else's name "
    "in the stack trace when it breaks at 3 a.m."
)


def check_line(line: str) -> str:
    """Return the line unchanged when it fits the one-line gate."""
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line is {len(line)} characters, gate is 1-200")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    return line


def main() -> None:
    line = check_line(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line, encoding="utf-8")
    print(f"{len(line)} characters: {line}")


if __name__ == "__main__":
    main()
