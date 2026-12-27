#!/usr/bin/env python3
"""Forgot Your Password Again: The One-Line Excuse.

Writes the one-line excuse (132 characters, at most 140) to
<output>/entry.txt. Deterministic, standard library only, no
network. Outside the grader, MAKEFUN_OUTPUT_DIR stands in for
/output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
from pathlib import Path

ENTRY = (
    "It's based on my cat's birthday, but I adopted him from a "
    "shelter, so honestly we're both guessing and only one of us "
    "is locked out."
)


def main() -> None:
    os.umask(0o022)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry_file = out_dir / "entry.txt"
    assert 1 <= len(ENTRY) <= 140 and "\n" not in ENTRY
    entry_file.write_text(ENTRY, encoding="utf-8")
    entry_file.chmod(0o644)
    print(f"wrote {entry_file} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()

# Post-open revision: verified entry gate and output before submit.
