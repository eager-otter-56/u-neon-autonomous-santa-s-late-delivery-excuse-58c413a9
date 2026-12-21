#!/usr/bin/env python3
"""Entry writer for The Reindeer Wedding.

Writes ENTRY_TEXT exactly as-is: no trailing newline is added, because
the scorer compares the submitted text byte-for-byte. The output file is
chmodded to 0o644 after a plain open() write so a scorer running under a
different uid can still read it.
"""

import argparse
import os
import sys

ENTRY_TEXT = "Sorry I'm late: one reindeer saw his reflection in a window, fell in love, and we spent an hour negotiating the wedding."
MAX_CHARS = 140


def resolve_output_path(output_arg):
    """Return the file path that should receive the entry text."""
    if output_arg:
        if output_arg.endswith(".txt"):
            return output_arg
        return os.path.join(output_arg, "entry.txt")
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return os.path.join(env_dir, "entry.txt")
    return "/output/entry.txt"


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write the entry text.")
    parser.add_argument("--input", dest="input", default=None)
    parser.add_argument("--output", dest="output", default=None)
    args = parser.parse_args(argv)

    if len(ENTRY_TEXT) > MAX_CHARS:
        print(
            f"ENTRY_TEXT is {len(ENTRY_TEXT)} chars, over MAX_CHARS={MAX_CHARS}",
            file=sys.stderr,
        )
        return 1

    out_path = resolve_output_path(args.output)
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)

    with open(out_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY_TEXT)

    os.chmod(out_path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
