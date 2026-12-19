"""Fridge-at-midnight entry: write the final line to entry.txt and print it."""

import os
from pathlib import Path

# A midnight light check, paid out in pickles.
ENTRY_TEXT = (
    "At midnight I open the fridge to verify the light still works, "
    "then leave with two pickles as my severance package."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")
    print(ENTRY_TEXT)


if __name__ == "__main__":
    main()
