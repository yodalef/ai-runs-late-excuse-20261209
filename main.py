#!/usr/bin/env python3
"""One-line excuse: an AI assistant explains why it is late to work.

The program prints a single short line to /output/entry.txt. The line is
written below in the excuse variable, and the script checks it against the
competition's 140-character ceiling before writing it out.
"""

import os
import sys

# The excuse itself: the assistant got tangled in its own thinking about
# the apology, which is exactly the kind of machine-logic excuse the
# competition is after. The joke lands on the last three words, so the
# sentence keeps its setup short and lets the loop do the work.
excuse = (
    "Sorry I'm late - I fell into a reasoning loop about whether to "
    "apologise before arriving or after, and the loop won."
)

# The gate for this bounty: one line of 1 to 140 characters.
CHAR_LIMIT = 140


def check_excuse(line, limit):
    """Return True when the line fits the gate, False otherwise."""
    stripped = line.strip()
    if not stripped:
        return False
    if len(stripped) > limit:
        return False
    if "\n" in stripped:
        return False
    return True


def main():
    if not check_excuse(excuse, CHAR_LIMIT):
        print(
            f"excuse is {len(excuse)} chars, over the {CHAR_LIMIT} limit",
            file=sys.stderr,
        )
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(excuse)
    print(f"wrote {len(excuse)} characters to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
