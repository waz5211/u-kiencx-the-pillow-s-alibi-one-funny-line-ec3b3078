"""The Pillow's Alibi: write one funny line to the output file."""

import os
from pathlib import Path

LINE = (
    "Your Honor, I tried waking him at seven, but he flipped me to "
    "the cold side and promoted me from pillow to snooze button."
)

assert 1 <= len(LINE) <= 160


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
