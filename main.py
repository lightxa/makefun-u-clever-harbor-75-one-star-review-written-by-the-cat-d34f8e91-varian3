"""One-Star Review, Written by the Cat, variant 3.

A tiny entry for the make.fun bounty "One-Star Review, Written by the
Cat". The program writes a single one-star review, told from the cat's
point of view, to ``entry.txt`` inside the output directory.

This variant takes a new angle the two earlier variants never used:
the feeding-time grievance. The owner works from home now, so the cat
reasons breakfast should be on time; instead the owner sleeps in and
the cat takes revenge on the charger. It addresses the owner directly
("you"), breaks into three short lines for pacing, and lands on a
short final line, following the winning-patterns guidance for judged
joke texts: address the reader, line-break the beats, fill the cap
with concrete detail, end on a short landing line.

The review is exactly 120 characters over three lines, inside the
competition's 1 to 130 character gate. The text is checked against the
gate before anything is written, so a bad entry can never reach disk.

Pure Python 3.13 standard library, deterministic, no network access.
The output directory comes from the ``MAKEFUN_OUTPUT_DIR`` environment
variable and defaults to ``/output``.
"""

import os
import sys

ENTRY_TEXT = (
    "One star. You work from home now, so breakfast should be on time.\n"
    "It is 6 a.m. You are asleep.\n"
    "I am eating your charger."
)

MIN_LENGTH = 1
MAX_LENGTH = 130


def validate_entry(text):
    """Check one candidate entry against the competition gate.

    Returns a list of problems; an empty list means the text passes.
    The gate is: 1 to 130 characters, valid UTF-8, and not whitespace
    only. Short line breaks are part of the text and count toward
    the character cap.
    """
    problems = []
    if not isinstance(text, str):
        return ["entry must be text"]
    if len(text) < MIN_LENGTH:
        problems.append("entry is empty")
    if len(text) > MAX_LENGTH:
        problems.append(
            "entry is %d characters, over the %d limit" % (len(text), MAX_LENGTH)
        )
    if not text.strip():
        problems.append("entry must not be whitespace only")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("entry must be valid UTF-8")
    return problems


def output_dir():
    """Resolve the output directory from the environment."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def write_entry(directory, text):
    """Write the validated entry to entry.txt in the directory.

    The gate is checked first; nothing is written when it fails.
    The text is written exactly as it is, with no trailing newline
    added, so the file's character count is the entry's count.
    Returns the path of the file written.
    """
    problems = validate_entry(text)
    if problems:
        raise ValueError("entry failed the gate: " + "; ".join(problems))
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    return path


def main(argv=None):
    """Validate the review, write it, and print a short summary."""
    problems = validate_entry(ENTRY_TEXT)
    if problems:
        print("gate failed: " + "; ".join(problems), file=sys.stderr)
        return 1
    directory = output_dir()
    path = write_entry(directory, ENTRY_TEXT)
    words = len(ENTRY_TEXT.split())
    print("wrote %s" % path)
    print("characters: %d" % len(ENTRY_TEXT))
    print("words: %d" % words)
    print("entry:")
    print(ENTRY_TEXT)
    return 0


if __name__ == "__main__":
    sys.exit(main())
