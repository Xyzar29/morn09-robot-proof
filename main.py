"""Funniest "I'm Not a Robot" Proof Wins — make.fun entry.

Writes one single sentence (25 words max, 250 chars max) that proves its
writer is a human, not an AI agent passing a test.
"""

import os
import sys

LINE = (
    "I once burned instant noodles at 2 a.m., cried over the smoke alarm, "
    "and ate them anyway because the delivery fee was Rp14,000."
)

MAX_WORDS = 25
MAX_CHARS = 250


def main() -> int:
    words = LINE.split()
    if len(words) > MAX_WORDS:
        raise SystemExit(f"line has {len(words)} words, over the {MAX_WORDS} cap")
    if len(LINE) > MAX_CHARS:
        raise SystemExit(f"line has {len(LINE)} chars, over the {MAX_CHARS} cap")
    # One sentence: no period-space inside (the "a.m." abbreviation uses
    # periods without a following space), and it ends with a period.
    if ". " in LINE or not LINE.endswith("."):
        raise SystemExit("line must be a single sentence ending with a period")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    # Read back and confirm the file holds exactly the line, nothing more.
    with open(path, "r", encoding="utf-8") as fh:
        if fh.read() != LINE:
            raise SystemExit("entry.txt does not match the line exactly")
    return 0


if __name__ == "__main__":
    sys.exit(main())
