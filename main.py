"""Copy the release note into the competition output directory."""

import os
from pathlib import Path


def main():
    # The grader may launch this script from a different working directory.
    source = Path(__file__).resolve().parent / "line.txt"
    directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    directory.mkdir(parents=True, exist_ok=True)
    entry = directory / "entry.txt"
    # Binary I/O preserves the author's exact UTF-8 text and final newline.
    entry.write_bytes(source.read_bytes())
    entry.chmod(0o644)


if __name__ == "__main__":
    main()
