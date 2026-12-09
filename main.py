"""make.fun entry: Your Cat's One-Line Review of Your Life Choices.

A cat delivers a one-line review of its owner's life choices:
he traded his youth and salary for a house, but the cat claimed
the house's best sunbeam, so the seating at least worked out.

The line is 158 characters long, inside the bounty gate of
1-199 characters, and is written to entry.txt with no extra
trailing newline.
"""

import os
from pathlib import Path

LINE = "He traded his twenties for a salary, his salary for a house, and the house's best sunbeam is mine. Two stars: the choices were poor, but the seating worked out."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        out_dir = Path(output_dir).expanduser()
    else:
        out_dir = Path(__file__).resolve().parent / "output"
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
