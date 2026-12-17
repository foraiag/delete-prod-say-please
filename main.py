#!/usr/bin/env python3
"""Emit the Delete Prod, Say Please line for the make.fun harness.

A plain apology that owns the wipe, shows the restore already
running, and ends on the smallest possible courtesy: no more commands.
Checked against the 200-character, one-line gate before writing.
"""

import os
import sys

TEXT = (
    "Please forgive me — I deleted production, the restore is already "
    "running, and I'll stand by with backups, blankets, and absolutely "
    "no further commands."
)
LIMIT = 200


def validate(text):
    """Return every way the line could fail the gate."""
    problems = []
    if not text.strip():
        problems.append("blank entry")
    if len(text) > LIMIT:
        problems.append(f"{len(text)} characters exceeds {LIMIT}")
    if text.strip() != text:
        problems.append("leading or trailing whitespace")
    if any(ch in text for ch in "\n\r\t"):
        problems.append("entry must be exactly one line")
    if "  " in text:
        problems.append("double space inside the line")
    return problems


def destination():
    """Harness output when mounted, otherwise a folder beside the script."""
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    here = os.path.dirname(os.path.abspath(__file__))
    folder = os.path.join(here, "output")
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def main():
    issues = validate(TEXT)
    if issues:
        for issue in issues:
            print(f"invalid entry: {issue}", file=sys.stderr)
        return 1
    path = destination()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")
    print(f"wrote {len(TEXT)} characters to {path}")
    print(TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
