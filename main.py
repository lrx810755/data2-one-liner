"""make.fun one-line entry: "Why Every Variable Is Now data2: The One-Liner".

Run it and it drops the entry line into entry.txt under
$MAKEFUN_OUTPUT_DIR (or /output when that is unset), with no
trailing newline at the end of the file.
"""

import os
from pathlib import Path

# The entry line: 181 characters in UTF-8; the brief allows 1-200.
# Kept in two parts so the line stays readable in the source.
LINE = (
    "I renamed every variable to data2 because grep now returns one result, the diff is beautifully short, "
    "and future me will finally have to read the code instead of trusting the names."
)


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
