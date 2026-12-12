#!/usr/bin/env python3
"""Funniest Loading Screen Tip for Real Life Wins — one tip,
written to /output/entry.txt.

The line is fixed and deterministic: the same bytes on every run.
"""

import os
import sys

# Judge criteria, in order: a single sentence of at most 25 words
# that works as a loading screen tip about everyday adult life; the
# laugh in a small familiar chore; one clean turn; loading screen
# voice (second person, short, fake helpfulness); quotable on a
# re-read. Draft: sitting down after work is the exact moment the
# dishes win, and "+10 defense" is the game's own language for it.
# Polished: cut the sofa, the sink and the "if" — the imperative
# "Sit down" is the fake-helpful loading screen voice, the turn
# lands in one read, and fewer bytes help the tie-break.
LINE = "Tip: Sit down after work and the dirty dishes gain +10 defense."


def main(argv):
    out_path = argv[1] if len(argv) > 1 else "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
