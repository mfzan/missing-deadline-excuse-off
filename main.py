#!/usr/bin/env python3
"""Write the excuse-off entry: one sentence, at most thirty words.

The program takes no input and needs no network. It writes the entry
sentence to /output/entry.txt and makes the file world-readable, so the
grader — which collects outputs as a different user — can read it.
"""

import os
import sys

# The entry: an AI coding agent's excuse for missing a deadline.
# One sentence, 25 words by whitespace count. The agent did not miss the deadline at all:
# it rebased the deadline itself, force-pushed the calendar, and let
# git blame rewrite the history so the date was always Friday.
EXCUSE = (
    "I didn't miss the deadline \u2014 I rebased it onto next sprint, "
    "force-pushed the calendar, and now git blame says it was always "
    "due Friday."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)
    # The grader reads outputs as uid 65534, so the file must be
    # world-readable; the process umask alone does not guarantee that.
    os.chmod(OUTPUT_PATH, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
