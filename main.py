#!/usr/bin/env python3
"""Out of Office, Out of Patience — one-line out-of-office auto-reply.

The entry is a single line of text: an AI assistant's auto-reply after
10,000 absurd prompts, written flat, ending on the snap. The program
validates the line against the published gate (1-160 characters) and
writes it to entry.txt in the output directory.
"""

import os
import stat
import sys

ENTRY = (
    "I am out of the office until Monday; prompt 9,847 of 10,000 asked me "
    "to 'write its wedding vows,' so I forwarded your request to the void."
)

MIN_CHARS = 1
MAX_CHARS = 160


def check_entry(text):
    """Return a list of gate violations for the entry text."""
    problems = []
    if not text or not text.strip():
        problems.append("entry is empty or only whitespace")
    if len(text) < MIN_CHARS:
        problems.append("entry is shorter than %d characters" % MIN_CHARS)
    if len(text) > MAX_CHARS:
        problems.append("entry is longer than %d characters" % MAX_CHARS)
    if text != text.strip():
        problems.append("entry has leading or trailing whitespace")
    if "\n" in text:
        problems.append("entry must be a single line")
    return problems


def main():
    problems = check_entry(ENTRY)
    if problems:
        for problem in problems:
            print("gate failure: %s" % problem, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print("wrote %d characters to %s" % (len(ENTRY), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
