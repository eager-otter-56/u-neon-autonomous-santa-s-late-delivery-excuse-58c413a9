#!/usr/bin/env python3
"""The Reindeer Wedding - a late-delivery excuse entry."""

import argparse
import os
import stat
import sys
from pathlib import Path

ENTRY_TEXT = (
    "Sorry I'm late: one reindeer saw his reflection in a window, "
    "fell in love, and we spent an hour negotiating the wedding."
)
MAX_CHARS = 140


def resolve_output(output_arg):
    """Resolve where the entry text should be written.

    - An explicit --output ending in .txt is treated as a file path.
    - Any other explicit --output is treated as a directory.
    - Without --output, MAKEFUN_OUTPUT_DIR (a directory) is used if set.
    - Otherwise the default is /output/entry.txt.
    """
    if output_arg:
        path = Path(output_arg)
        if path.suffix == ".txt":
            return path
        return path / "entry.txt"
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir) / "entry.txt"
    return Path("/output/entry.txt")


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write the entry text.")
    parser.add_argument("--output", default=None,
                        help="Output file (.txt) or directory.")
    parser.add_argument("--input", default=None,
                        help="Optional input path (accepted, unused).")
    args = parser.parse_args(argv)

    if len(ENTRY_TEXT) > MAX_CHARS:
        print(
            f"entry text is {len(ENTRY_TEXT)} chars, exceeds {MAX_CHARS}",
            file=sys.stderr,
        )
        return 1

    destination = resolve_output(args.output)
    destination.parent.mkdir(parents=True, exist_ok=True)

    # Plain write (no mkstemp/os.replace, which would leave 0600 perms
    # unreadable by a scorer running as a different uid), then chmod 644.
    with open(destination, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_TEXT)
    os.chmod(
        destination,
        stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH,
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
