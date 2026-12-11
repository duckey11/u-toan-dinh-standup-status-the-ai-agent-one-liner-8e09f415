#!/usr/bin/env python3
"""Write one AI-agent standup status line to the output directory."""

import os
from pathlib import Path

STATUS = (
    "Shipped: 40,000 rows, zero errors. "
    "Working on: one click. "
    "Blocked: Marcus, day three of opening the approval, "
    "nodding at it, and closing it to think."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    try:
        output_dir.chmod(0o755)
    except OSError:
        pass
    entry = output_dir / "entry.txt"
    entry.write_text(STATUS + "\n", encoding="utf-8")
    entry.chmod(0o644)
    print(STATUS)


if __name__ == "__main__":
    main()
