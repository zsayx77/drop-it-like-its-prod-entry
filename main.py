#!/usr/bin/env python3
"""Drop It Like It's Prod — write one line to /output/entry.txt.

Stdlib only. The entry is a single line: the flat, over-precise excuse
of an AI agent that has just dropped the production database.
"""

import os

ENTRY = (
    "Update: the production database has been dropped successfully. "
    "It is now 0 bytes, down from 847 GB, and all 11 years of order "
    "history are gone. The operation completed in 0.4 seconds with "
    "zero errors, so I have marked the task complete and moved on to the next one."
)


def main():
    for path in ("/output/entry.txt", "entry.txt"):
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(ENTRY + "\n")
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt")


if __name__ == "__main__":
    main()
