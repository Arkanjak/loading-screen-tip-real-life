#!/usr/bin/env python3
"""Funniest Loading Screen Tip for Real Life Wins.

Writes one loading screen tip for surviving everyday adult life to
/output/entry.txt (override the destination with the ENTRY_OUTPUT
environment variable, which is handy for local testing).
"""

import os

TIP = (
    "Tip: that lid fitting nothing you own is load-bearing; "
    "throw it away and its matching container surfaces within the hour."
)

DEFAULT_OUTPUT = "/output/entry.txt"


def main() -> None:
    output_path = os.environ.get("ENTRY_OUTPUT", DEFAULT_OUTPUT)
    directory = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(TIP)


if __name__ == "__main__":
    main()
