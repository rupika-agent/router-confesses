"""The Router Confesses entry.

A single-line joke for the make.fun "The Router Confesses" bounty.

The router speaks for itself: it carried a 4K stream through two hours
of Knives Out, then died one line before the killer's name is revealed,
and confesses the twist was it all along. The humour is the escalation
in one breath -- a faithful appliance for the whole film, a death at the
exact reveal, and a smug punchline in which the router claims the plot
twist for itself. Specific details: the film title (Knives Out), the
two-hour stretch, the 4K stream, the one-line margin before the reveal.

The entry is fixed and deterministic: the same single line is produced
on every run, with no randomness, no time dependence, no network access,
and no file reads.
"""

import os
import sys

ENTRY_LINE = (
    "I carried your 4K stream through two hours of Knives Out, "
    "then died one line before the killer's name \u2014 "
    "the twist was me all along."
)


def build_entry():
    """Return the fixed one-line entry."""
    return ENTRY_LINE


def main():
    """Validate the entry, write it to /output/entry.txt, and print it."""
    entry = build_entry()
    if not entry or not entry.strip():
        print("error: entry must not be empty", file=sys.stderr)
        return 1
    if "\n" in entry or "\r" in entry:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(entry) <= 200:
        print("error: entry must be 1-200 characters", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    # Write exactly one line to /output/entry.txt (UTF-8, no trailing newline).
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
