#!/usr/bin/env python3
"""The Funniest Excuse You Overslept With — one-line entry.

Writes a single original excuse for oversleeping to entry.txt in the
output directory. Deterministic: the same fixed text on every run,
no randomness, no clock, no network, standard library only.
"""

import os

EXCUSE = (
    "My alarm rang at 7, but my blanket filed an injunction "
    "and half-asleep me granted a three-hour stay."
)


def main() -> None:
    # Self-check the gate before writing: one line of UTF-8 text,
    # 1-120 characters including the trailing newline, never blank.
    text = EXCUSE + "\n"
    assert 1 <= len(text) <= 120, "entry.txt must be 1-120 characters"
    assert EXCUSE.strip() and "\n" not in EXCUSE, "exactly one line"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    # The grader reads outputs as another user: keep the file
    # world-readable. Only the file is chmodded, never the directory.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
