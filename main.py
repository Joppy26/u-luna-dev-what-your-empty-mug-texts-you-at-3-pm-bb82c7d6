#!/usr/bin/env python3
"""Write the one-line entry to entry.txt in the output directory."""

import os
from pathlib import Path

ENTRY = (
    "it's 3pm. your mug here. empty since 11:47, demoted to WATER at lunch, "
    "and you just liked the intern's Stanley. refill me by 3:05 "
    "or i move in with the kettle."
)


def main() -> None:
    assert "\n" not in ENTRY and len(ENTRY) <= 160, "entry must be one line, <=160 chars"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
