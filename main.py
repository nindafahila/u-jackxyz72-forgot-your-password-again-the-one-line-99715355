#!/usr/bin/env python3
"""Forgot your password again: the cat's birthday defence.

The password was built on a birthday nobody actually knows --
the cat came from a shelter, so the date was always a shared
guess, and only one of the two guessers can be locked out. The
excuse is assembled below, checked against the 140-character
gate, and written to entry.txt deterministically.
"""

import os
import sys
from pathlib import Path

LIMIT = 140
SETUP = "It's based on my cat's birthday, but I adopted him from a shelter, "
PAYOFF = "so honestly we're both guessing and only one of us is locked out."


def build_excuse() -> str:
    """Combine the shelter setup with the locked-out payoff."""
    return SETUP + PAYOFF


def validate(excuse: str) -> str:
    """Pass the excuse through the length and one-line checks."""
    if not 1 <= len(excuse) <= LIMIT:
        raise ValueError(f"excuse length {len(excuse)} outside 1..{LIMIT}")
    if "\n" in excuse or "\r" in excuse:
        raise ValueError("excuse must remain a single line")
    return excuse


def deliver(excuse: str) -> Path:
    """Write entry.txt into the output folder."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_bytes(excuse.encode("utf-8"))
    target.chmod(0o644)
    return target


def main() -> int:
    excuse = validate(build_excuse())
    target = deliver(excuse)
    print(f"cat-birthday excuse saved to {target} ({len(excuse)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
