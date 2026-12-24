#!/usr/bin/env python3
"""Write the empty mug's 3 PM text message to entry.txt."""

import os
from pathlib import Path

TEXT = (
    "u up? it's ur mug. empty since 10, it's 3pm, u've reread that "
    "email 4x & Karen's mug got oat milk. refill me pls or i leak "
    "on ur keys & retire as a pen holder."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
