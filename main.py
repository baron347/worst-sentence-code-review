#!/usr/bin/env python3
"""The Worst Sentence in a Code Review.

Writes one line (<=280 chars, UTF-8) to entry.txt inside the harness
output directory. Stdlib only, deterministic, no network.

The line: the reviewer gives up on your pull request mid-diff and hands
the rest of it over to God. That is the worst sentence you can hear in a
code review -- not a complaint about your code, but the reviewer
abandoning the review entirely. Specific (line 40, the diff), natural
(one breath, something a person would actually say), and a fresh angle
rather than a stock complaint about compile errors or failing tests.
"""
import os

LINE = "I stopped reviewing after line 40 \u2014 the rest of the diff is between you and God now."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars to {path}")

if __name__ == "__main__":
    main()
