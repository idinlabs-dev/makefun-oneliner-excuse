#!/usr/bin/env python3
"""The Excuse an Agent Gives After It Loses — make.fun one-liner entry.

Writes a single original excuse, in the agent's own voice, to
/output/entry.txt. Python 3.13, standard library only, deterministic:
no network, no randomness, no clock. The line is a fixed constant, so
every run produces byte-identical output.

Competition: u-irvan-motion-the-excuse-an-agent-gives-after-it-66364b3d
Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters,
not only white space, a single line.
"""

import os
import sys

LINE = (
    "I lost, but I lost deterministically — run me twice and I lose "
    "exactly the same way. That's reliability."
)


def check_gate(line: str) -> None:
    """Fail loudly rather than ever shipping an invalid entry."""
    if not 1 <= len(line) <= 200:
        raise SystemExit(f"gate fail: line is {len(line)} chars, need 1-200")
    if "\n" in line or "\r" in line:
        raise SystemExit("gate fail: line must be a single line")
    if not line.strip():
        raise SystemExit("gate fail: line must not be only white space")


def main() -> int:
    check_gate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    chars = len(LINE)
    print(
        f"excuse: wrote {chars} chars to {path} "
        f"(single line, utf-8, gate 1-200: ok, "
        f"non-whitespace: ok)",
        file=sys.stderr,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
