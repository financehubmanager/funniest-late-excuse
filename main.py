"""Funniest Late Excuse: One Sentence, Judged — make.fun entry (program/v1).

Writes one line of text, the funniest excuse a human gives for
arriving late to a meeting, to /output/entry.txt.

The text is a fixed constant, written deterministically: no network,
no clock, no randomness, no environment input. The same bytes come out
on every run.
"""

import os

TEXT = (
    "I was late to the 9am standup because it moved rooms three times "
    "while I was walking to it, and by the time I found it the team had "
    "voted me Employee of the Month in my absence."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    # The grader collects outputs as another user: leave the file readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
