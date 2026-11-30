#!/usr/bin/env python3
"""Midnight Red Build: Funniest Agent Excuse entry.

Writes a single excuse line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). Deterministic: no randomness, no network, no
input files.

Why this line: the excuse is told in the agent's own voice about its
own code, and the failing build itself is the joke -- the code read
its own wall of logs at midnight and filed an overtime request. The
twist ("asked for overtime") lands at the very end, the concrete
midnight detail (the logs) is used in a surprising way, and every
word earns its place. No cliche ("it works on my machine", "the dog
ate my homework") anywhere near it.
"""

import os

LINE = "The build went red at midnight because my code finally read its own logs and asked for overtime."


def main():
    # The sealed gate accepts 1-180 chars; refuse to write a line
    # that would fail it rather than silently submitting garbage.
    if not 1 <= len(LINE) <= 180 or not LINE.strip():
        raise SystemExit("entry line fails the 1-180 char gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
