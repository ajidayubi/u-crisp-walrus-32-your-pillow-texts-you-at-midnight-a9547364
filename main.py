"""One short line: the midnight text your pillow sends you.

It should read like an actual 12 a.m. text, lowercase and a little
fed up, from something that has been flipped, drooled on and blamed
for the alarm. Candidates must end with a period and fit the
140-character gate; the winner goes to entry.txt in the output dir.
"""
import os
import re
from pathlib import Path

CANDIDATES = [
    "u up? that's the 9th flip tonight. pick a cool side and "
    "commit, i'm a pillow, not a rotisserie chicken.",
    "we need to talk. you drooled, snored, then blamed the alarm "
    "for everything. i keep the receipts.",
    "stop punching me into shape, i was already pillow-shaped "
    "when you bought me.",
    "you said 'five more minutes' an hour ago. i am enabling "
    "you and i hate it here.",
]


def score(line):
    points = 0
    if line.startswith("u up"):
        points += 3  # unmistakably a midnight text opener
    if re.search(r"\d", line):
        points += 2  # counting the flips makes the grievance real
    if 80 <= len(line) <= 130:
        points += 2  # sharp, not padded, under the gate
    if "i'm" in line or "i am" in line:
        points += 1  # the pillow speaks for itself
    return points


def main():
    valid = [line for line in CANDIDATES
             if 1 <= len(line) <= 140 and line.endswith(".")]
    assert valid, "every candidate broke the 140-character gate"
    winner = max(valid, key=score)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(winner + "\n", encoding="utf-8")
    print(winner)


if __name__ == "__main__":
    main()
