#!/usr/bin/env python3
"""The Reindeer Wedding — text micro entry.

Writes a single short entry text to the resolved output path.
"""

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
    """Resolve where entry.txt should be written.

    - If --output ends with .txt, it is the file itself.
    - Else if --output is given, it is a directory; write entry.txt inside.
    - Else fall back to MAKEFUN_OUTPUT_DIR (a directory).
    - Else default to /output/entry.txt.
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
                        help="Input path (accepted for interface compatibility; unused).")
    args = parser.parse_args(argv)

    if len(ENTRY_TEXT) > MAX_CHARS:
        print(
            f"error: entry text is {len(ENTRY_TEXT)} chars, "
            f"exceeds limit of {MAX_CHARS}",
            file=sys.stderr,
        )
        return 1

    out_path = resolve_output(args.output)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    # Plain write (never mkstemp + replace, which leaves 0600 perms
    # unreadable by a scorer running as a different uid).
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_TEXT)

    os.chmod(out_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)

    print(f"wrote {len(ENTRY_TEXT)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
