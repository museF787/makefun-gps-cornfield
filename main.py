"""Write the GPS dialogue entry and verify the output file.

Writes entry.txt to MAKEFUN_OUTPUT_DIR (or /output) as UTF-8,
then checks for a single line of 1-200 characters before exiting.
"""

import os
from pathlib import Path
import sys

LINE = "You have arrived at your destination: a cornfield. I am as surprised as you are."


def verify(path: Path) -> None:
    try:
        text = path.read_bytes().decode("utf-8")
    except (OSError, UnicodeDecodeError) as err:
        sys.exit(f"verify failed: {err}")
    lines = text.splitlines()
    if len(lines) != 1 or text != lines[0] + "\n":
        sys.exit("verify failed: output must be a single line with trailing newline")
    if not (1 <= len(lines[0]) <= 200):
        sys.exit("verify failed: line length must be 1..200 chars")
    if lines[0] != LINE:
        sys.exit("verify failed: line mismatch")


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_bytes((LINE + "\n").encode("utf-8"))
    verify(path)


if __name__ == "__main__":
    main()
