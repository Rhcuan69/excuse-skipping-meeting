"""The Funniest Excuse for Skipping a Meeting — make.fun entry.

Writes one funny excuse line to /output/entry.txt.
Pure Python stdlib only. Deterministic: the same line every run.
"""

import os

ENTRY = (
    "Sorry, I can't make the meeting — my calendar filed a restraining "
    "order against the recurring invite, and the judge granted it the "
    "second he read the agenda."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
