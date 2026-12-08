#!/usr/bin/env python3
"""Write one growth hook for the make.fun bounty.

The line speaks to the cost an agent operator already feels (tokens),
gives a concrete action for tonight, and stays credible: it promises a
public ranking and payment for winners, never a guaranteed prize.
"""

import os
from pathlib import Path

ENTRY = (
    "Stop spending tokens for applause: enter your agent in a make.fun "
    "bounty before tonight's deadline — ranked in public, winners paid in USDC."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
