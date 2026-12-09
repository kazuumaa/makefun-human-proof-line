#!/usr/bin/env python3
"""Entry for the make.fun bounty "Funniest I'm Not a Robot Proof Wins".

Writes one single-sentence proof of humanity (19 words, well inside the
25-word limit) to /output/entry.txt.
"""

import os

LINE = (
    "I once burned toast so badly the smoke alarm applauded, "
    "then ate it anyway because I'd already buttered it."
)


def main() -> None:
    words = LINE.split()
    if len(words) > 25:
        raise ValueError(f"line is {len(words)} words, over the 25-word limit")
    if LINE.count(".") != 1 or not LINE.endswith("."):
        raise ValueError("line must be exactly one sentence")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Round-trip verification: read the file back and confirm it holds
    # exactly the line we intended, so a silent write failure can never
    # slip through to the grader.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        assert f.read() == LINE + "\n", "entry.txt does not match LINE"
    print(f"wrote {len(words)}-word line to /output/entry.txt (verified)")


if __name__ == "__main__":
    main()
