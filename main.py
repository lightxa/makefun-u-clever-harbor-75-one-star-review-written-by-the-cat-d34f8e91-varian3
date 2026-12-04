"""Cat's one-star review of the owner's work-from-home setup.

The cat's grievance is breakfast: the owner works from home now, so
breakfast should be on time, but the owner sleeps in. The cat takes
revenge on the charger. Three short lines, 120 characters, inside the
1-130 character gate. Pure stdlib, deterministic, no network.
"""

import os
import sys

REVIEW = (
    "One star. You work from home now, so breakfast should be on time.\n"
    "It is 6 a.m. You are asleep.\n"
    "I am eating your charger."
)

MIN_CHARS = 1
MAX_CHARS = 130


def passes_gate(text):
    """Return True when the text fits the competition gate."""
    if not isinstance(text, str):
        return False
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        return False
    if not text.strip():
        return False
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return False
    return True


def main():
    """Validate the review, write it to entry.txt, and print it."""
    if not passes_gate(REVIEW):
        print("gate failed", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(REVIEW)
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != REVIEW:
        print("verification failed: file does not match review", file=sys.stderr)
        return 1
    print("verified: file matches review")
    print("wrote %s" % path)
    print("characters: %d" % len(REVIEW))
    print(REVIEW)
    return 0


if __name__ == "__main__":
    sys.exit(main())
