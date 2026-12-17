#!/usr/bin/env python3
"""Write the entry for the delete-prod-please bounty."""

import os

# One polite line, kept under the 200-character gate (newline included).
ENTRY = (
    "Good news: production is now extremely lightweight. "
    "Bad news: I have promoted the backup to 'the database' "
    "and would love your forgiveness.\n"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
