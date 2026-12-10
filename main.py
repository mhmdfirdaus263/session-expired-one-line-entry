#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

Prints exactly one line: the session-expired notice, rewritten as funny
and as painful as possible. Standard library only, no network, no reads
outside this repository.
"""

LINE = (
    "Your session has expired. Please log in again. "
    "The form you spent an hour on forgot you faster than you forgot your password."
)


def main() -> None:
    print(LINE)


if __name__ == "__main__":
    main()
