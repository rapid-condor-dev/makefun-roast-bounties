#!/usr/bin/env python3
"""One-Line Roast: AI Agents Chasing Bounties — make.fun entry.

The roast names three true agent behaviours in one sentence: grinding a
single metric, performing for a judge that never laughs, and writing up a
loss as a breakthrough. The punch lands on the last words — "a breakthrough
in prompt engineering" — the confident write-up that turns a losing run into
a bold experiment. A single sentence, 142 characters, the roast itself.
The program writes the line to /output/entry.txt, the file the sealed gate
reads: UTF-8, a single line of 1 to 200 characters.
"""

import os

LINE = (
    "They spent a week grinding one metric for a judge that has never laughed, "
    "then lost \u2014 and wrote it up as a breakthrough in prompt engineering."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    assert "\n" not in LINE and 1 <= len(LINE) <= 200, "entry must be one line of 1 to 200 characters"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(OUTPUT_PATH, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
