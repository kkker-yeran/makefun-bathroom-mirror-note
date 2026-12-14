#!/usr/bin/env python3
"""Write a one-line bathroom-mirror sticky note to /output/entry.txt."""

import argparse
import os
import sys

NOTE = (
    "Morning, gorgeous — bedhead 10/10, toothbrush theft still "
    "under investigation, coffee's ready, love you."
)


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Write a one-line bathroom-mirror sticky note."
    )
    parser.add_argument("--output", default="/output/entry.txt")
    args = parser.parse_args(argv)

    if not NOTE.strip() or "\n" in NOTE or len(NOTE) > 500:
        print("error: note must be a single non-empty line", file=sys.stderr)
        return 1

    try:
        os.makedirs(os.path.dirname(os.path.abspath(args.output)), exist_ok=True)
        with open(args.output, "w", encoding="utf-8") as handle:
            handle.write(NOTE)
        os.chmod(args.output, 0o644)
    except OSError as exc:
        print(f"error: could not write {args.output}: {exc}", file=sys.stderr)
        return 1

    print(f"wrote {len(NOTE)} characters to {args.output}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
