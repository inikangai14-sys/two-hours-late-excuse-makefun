#!/usr/bin/env python3
"""Write one panic text to the boss after waking up two hours late."""

import os
from pathlib import Path

TEXT = (
    "Boss, I woke up two hours late to my sleep app's 98: best "
    "performance of my career, unfortunately unconscious."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
