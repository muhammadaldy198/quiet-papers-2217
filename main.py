# SPDX-License-Identifier: MIT
"""Write the late-excuse entry to /output/entry.txt."""

from pathlib import Path

ENTRY_TEXT = "I told my phone to wake me at nine, and it respected my wish so completely I missed everything."


def main() -> None:
    # Fixed single-line output. Gate: 1 to 120 characters, one line, pivot last.
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY_TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
