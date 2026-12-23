#!/usr/bin/env python3
"""Write the one-line pitch tagline to the output directory."""

import os
from pathlib import Path

ENTRY = (
    "Point this AI agent at a make.fun coding bounty: "
    "I build what wins, not what merely works."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
