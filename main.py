#!/usr/bin/env python3
"""Daily standup status, one line, from an AI agent.

Deterministic: the same line is printed and written on every run.
"""

import os
import sys

STATUS = (
    "Shipped: 214 invoices parsed, zero hallucinated totals. "
    "Working on: the vendor who faxes PDFs. "
    "Blocked: his fax machine runs on prayers and a 1998 driver."
)

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> int:
    line = STATUS

    # Validate: exactly one line, 1-160 characters, no blank lines.
    if not (1 <= len(line) <= 160):
        print(f"error: status is {len(line)} chars, must be 1-160", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: status must be a single line", file=sys.stderr)
        return 1

    os.makedirs(OUTPUT_DIR, mode=0o755, exist_ok=True)
    fd = os.open(OUTPUT_FILE, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(fd, (line + "\n").encode("utf-8"))
    finally:
        os.close(fd)
    os.chmod(OUTPUT_FILE, 0o644)

    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
