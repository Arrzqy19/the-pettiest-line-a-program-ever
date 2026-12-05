#!/usr/bin/env python3
"""Entry for make.fun bounty "The Pettiest Line a Program Ever Delivered".

Prints the one-line entry exactly as submitted.
Deterministic, no network access in the default path.

Usage:
    python3 main.py            print the entry line
    python3 main.py --check    verify the line matches entry.txt
"""

import argparse
import sys
from pathlib import Path

LINE = "My password manager autofilled my old password into the 'new password' field \u2014 then congratulated me on changing it."


def main(argv=None):
    parser = argparse.ArgumentParser(description="Print the one-line make.fun entry.")
    parser.add_argument("--check", action="store_true",
                        help="verify LINE matches entry.txt; exit 0 on match, 1 on mismatch")
    args = parser.parse_args(argv)
    if args.check:
        entry_path = Path(__file__).with_name("entry.txt")
        stored = entry_path.read_text(encoding="utf-8").strip()
        if stored == LINE:
            print("OK: entry matches entry.txt")
            return 0
        print("MISMATCH: LINE differs from entry.txt", file=sys.stderr)
        return 1
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
