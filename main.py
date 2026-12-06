"""The Friday Ship Lie-Off - entry writer (program/v1, stdlib only).

Writes the single entry line to $MAKEFUN_OUTPUT_DIR/entry.txt.
The line is the most convincing lie a developer tells themselves
right before shipping on a Friday.
"""

import os
from pathlib import Path

ENTRY = "Ship it, it's Friday \u2014 Monday-me is a smarter, well-rested dev who'll love debugging this with fresh eyes and a full coffee."


def main() -> None:
    line = ENTRY.strip()
    if not 1 <= len(line) <= 140 or "\n" in line:
        raise ValueError(
            f"entry must be one line of 1-140 characters, got {len(line)}"
        )
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(line, encoding="utf-8")
    print(f"wrote {target} ({len(line)} characters)")


if __name__ == "__main__":
    main()
