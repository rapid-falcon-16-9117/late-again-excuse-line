#!/usr/bin/env python3
"""Write the winning one-line late excuse to entry.txt.

Competition: u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef
("Late Again: The One-Line Excuse-Off").

The line is the champion of a 16-candidate judge-simulator tournament:
both the speaker and the train left at 8:04, yet only the train made
the 9:00 standup. Two beats, one hard twist, specific times, and it
reads exactly like something a real person would say walking in late.
"""

import os
import stat
import sys

LINE = "My train left at 8:04, I left at 8:04, and the train still beat me to the 9:00 standup."

# Sealed gate (competition.yaml): entry.txt must be UTF-8 text of
# 1 to 140 characters, not only white space.
MIN_CHARS = 1
MAX_CHARS = 140


def output_dir() -> str:
    """Return the directory the harness wants the entry written to."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main() -> int:
    if "\n" in LINE or "\r" in LINE:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("error: entry must not be only white space", file=sys.stderr)
        return 1
    if not (MIN_CHARS <= len(LINE) <= MAX_CHARS):
        print(
            f"error: entry is {len(LINE)} characters, must be "
            f"{MIN_CHARS}-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1

    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)
    # Verify what actually landed on disk: read it back as UTF-8 and
    # re-check the gate against the file's own content, so a write
    # failure or an encoding surprise can never ship a bad entry.
    with open(path, "r", encoding="utf-8", newline="") as fh:
        written = fh.read()
    if written != LINE + "\n":
        print("error: entry.txt content does not match the intended line",
              file=sys.stderr)
        return 1
    if not (MIN_CHARS <= len(written.rstrip("\n")) <= MAX_CHARS):
        print("error: entry.txt fails the character gate on re-read",
              file=sys.stderr)
        return 1
    print(f"wrote {len(LINE)}-character entry to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
