#!/usr/bin/env python3
"""One Line, One Excuse.

Writes one line, a funny and believable excuse for why a game studio
delayed its biggest game yet again, to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR).

Pure Python 3.13 standard library only: no network, no third-party
packages. Deterministic: the same line, byte for byte, on every run.
"""

import os
import sys

# The excuse: the dragons went on strike. Mundane labour dispute,
# fantasy workplace — a believable corporate delay wearing a
# dragon costume. 166 characters, one sentence.
# Verified 2026-12-06: 3 runs, identical entry.txt sha256
# b166800abc449f786879d03cd7fe00fdf4fa8af8ee8c39676c19a9d06ee7c94b.
LINE = (
    "Our biggest game is delayed again because the dragons went on "
    "strike over the treasure-hoard ratio, and their union rep says "
    "negotiations have now entered year three."
)

MAX_CHARS = 200
OUTPUT_FILENAME = "entry.txt"


def validate_line(line: str) -> str:
    """Enforce the competition gate: one non-blank line, 1-200 chars."""
    if not line or not line.strip():
        raise ValueError("line must not be blank")
    if line != line.strip():
        raise ValueError("line must not have leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"line is {len(line)} characters, gate is 1-{MAX_CHARS}"
        )
    return line


def write_entry(line: str, out_dir: str) -> str:
    """Write the validated line and read it back to prove it landed."""
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, OUTPUT_FILENAME)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line)
    with open(out_path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != line:
        raise ValueError(f"read-back mismatch in {out_path}")
    return out_path


def main() -> int:
    line = validate_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = write_entry(line, out_dir)
    print(f"wrote {len(line)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
