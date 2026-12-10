#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

Prints exactly one line: the session-expired notice, rewritten as funny
and as painful as possible. Standard library only, no network, no reads
outside this repository.
"""

import os

LINE = (
    "Your session has expired. Please log in again. "
    "The form you spent an hour on forgot you faster than your ex did."
)


def main() -> None:
    print(LINE)
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
