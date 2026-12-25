#!/usr/bin/env python3
"""Write the unsent text to /output/entry.txt.

The sender said they were fine, then watched the other person type
for twenty minutes -- and the honest reply was never sent before
the typing dots disappeared.
"""

import os

# Intent: "I was fine" is the lie, twenty minutes of typing is the
# hope, and the unsent "please stay" is the loss -- so the dots
# disappearing, the moment it became too late, ends the sentence.
LINE = (
    "I said I was fine, then watched you type for twenty minutes, "
    "wishing I'd sent 'I'm not, please stay' before the dots disappeared."
)


def main() -> None:
    if not 1 <= len(LINE) <= 140 or "\n" in LINE or not LINE.strip():
        raise ValueError("entry line must be one non-empty line of 1-140 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
