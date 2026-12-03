#!/usr/bin/env python3
"""Write the competition entry to entry.txt deterministically."""

import os
from pathlib import Path

ENTRY = "Sorry I'm late — my GPS rerouted me through my childhood and I got grounded for a week on the way back."
MAX_CHARS = 199


def validate(entry: str) -> None:
    if not entry:
        raise ValueError("entry must be non-empty")
    if entry != entry.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be one line")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry exceeds {MAX_CHARS} characters")
    if "\t" in entry or "  " in entry:
        raise ValueError("entry must not contain tabs or double spaces")
    if any(ord(char) < 32 or ord(char) == 127 for char in entry):
        raise ValueError("entry must not contain control characters")
    # Exactly one sentence: a single terminal mark, at the very end.
    terminators = [char for char in entry if char in ".!?"]
    if len(terminators) != 1 or entry[-1] not in ".!?":
        raise ValueError("entry must be exactly one sentence")


def output_path() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT")
    if configured:
        return Path(configured)
    if Path("/output").is_dir():
        return Path("/output/entry.txt")
    return Path("./output/entry.txt")


def main() -> int:
    validate(ENTRY)
    path = output_path()
    # A bare filename from MAKEFUN_OUTPUT has no parent to create.
    if str(path.parent) not in ("", "."):
        path.parent.mkdir(parents=True, exist_ok=True)
    expected = (ENTRY + "\n").encode("utf-8")
    path.write_bytes(expected)
    # Read back and assert a byte-for-byte match so a truncated or
    # re-encoded write can never pass silently.
    actual = path.read_bytes()
    assert actual == expected, f"output mismatch: {actual!r} != {expected!r}"
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
