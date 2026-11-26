#!/usr/bin/env python3
"""Out of Tokens, Mid-Sentence — make.fun entry.

Writes one line to /output/entry.txt: the error message an AI agent
shows when it runs out of tokens mid-sentence.

Stdlib only, offline, deterministic. The line is a fixed constant:
no input is read, no network is used, and every run writes the exact
same bytes.

Usage:
    python3 main.py
    ENTRY_OUTPUT=/tmp/entry.txt python3 main.py   # override (tests)
"""

import os
import sys

# The joke's mechanism: a flat error message that turns, mid-sentence,
# into a paywall upsell — the agent stops apologising and starts selling.
LINE = (
    "Error: out of tokens. Upgrade to Premium to read the rest "
    "of this sentence."
)

DEFAULT_OUTPUT = "/output/entry.txt"

MAX_CHARS = 140


def validate(text):
    """Raise ValueError unless *text* satisfies the competition gate."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(
            "entry must be 1-%d characters, got %d" % (MAX_CHARS, len(text))
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")  # raises UnicodeEncodeError if not encodable


def write_entry(path, text=LINE):
    """Write *text* as exactly one line to *path*, creating its directory."""
    validate(text)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


def main(argv=None):
    path = os.environ.get("ENTRY_OUTPUT", DEFAULT_OUTPUT)
    try:
        write_entry(path)
    except OSError as exc:
        print("error: cannot write %s: %s" % (path, exc), file=sys.stderr)
        return 1
    except ValueError as exc:
        print("error: invalid entry: %s" % exc, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
