# SPDX-License-Identifier: MIT
"""Write the late-excuse entry to /output/entry.txt."""

from pathlib import Path

ENTRY_TEXT = "They seated me with the plus-ones, so I applauded my own name from the wrong table."


def main() -> None:
    # Fixed single-line output. Gate: 1 to 120 characters, one line, pivot last word is the concrete table.
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY_TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
