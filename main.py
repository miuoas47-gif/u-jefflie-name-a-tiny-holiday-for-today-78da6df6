#!/usr/bin/env python3
"""Name a Tiny Holiday for Today.

Today's tiny holiday is the Festival of the Borrowed Sunbeam: in the
darkest stretch of December, light is scarce enough to celebrate when
it lands somewhere warm. The whole observance takes one minute and
ends by sharing the spot, which is what makes it a holiday rather
than just standing in the sun.

The program is deliberately deterministic: it takes no arguments,
reads no clock and no network, and always writes the same single
UTF-8 line to ``output.txt`` inside ``$MAKEFUN_OUTPUT_DIR`` (falling
back to ``./out`` when that variable is unset or empty).
"""

import os
from pathlib import Path

# The entry: a holiday name plus its one-minute ritual, on one line.
ENTRY = (
    "Festival of the Borrowed Sunbeam \u2014 today, find the day's one warm "
    "patch of light, stand in it a minute, then make room for someone else."
)
OUTPUT_NAME = "output.txt"
MAX_ENTRY_CHARS = 200


def render() -> bytes:
    """Return the exact output bytes, validating the entry first."""
    if not ENTRY.strip() or "\n" in ENTRY:
        raise ValueError("entry must be a single non-empty line")
    if len(ENTRY) > MAX_ENTRY_CHARS:
        raise ValueError("entry exceeds the character cap")
    return (ENTRY + "\n").encode("utf-8")


def output_dir() -> Path:
    """Where the grader (or a local run) expects the output file."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(configured) if configured else Path(".") / "out"


def main() -> None:
    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / OUTPUT_NAME
    target.write_bytes(render())
    # The grader reads the output as a different user; keep it world-readable.
    target.chmod(0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
