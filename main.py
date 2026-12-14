#!/usr/bin/env python3
"""Write a one-line bathroom mirror note to a text file."""

import argparse
import os
import sys
from pathlib import Path


ENTRY = "Morning, gorgeous — bedhead 10/10, toothbrush theft still under investigation, coffee's ready, love you."


def validate(entry: str) -> str:
    """Validate that the entry is a single, non-empty line."""
    if not entry:
        raise ValueError("entry must not be empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    return entry


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Write the bathroom mirror note to a file and print its character count."
    )
    parser.add_argument(
        "--output",
        default="/output/entry.txt",
        help="output file path (default: /output/entry.txt)",
    )
    args = parser.parse_args(argv)

    try:
        entry = validate(ENTRY)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(entry + "\n", encoding="utf-8")
    os.chmod(output_path, 0o644)

    print(len(entry))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
