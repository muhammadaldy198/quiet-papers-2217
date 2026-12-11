# SPDX-License-Identifier: MIT
"""Gate test for the late-excuse entry (kept small on purpose)."""

import tempfile
from pathlib import Path

import main


def test_gate_and_pivot():
    text = main.ENTRY_TEXT
    assert 1 <= len(text) <= 120, len(text)
    assert "\n" not in text
    assert text.strip()
    assert text.endswith("sentence.")
    with tempfile.TemporaryDirectory() as d:
        out = Path(d) / "entry.txt"
        out.write_text(text + "\n", encoding="utf-8")
        lines = out.read_text(encoding="utf-8").splitlines()
        assert len(lines) == 1 and lines[0] == text


if __name__ == "__main__":
    test_gate_and_pivot()
    print("PASS gate", len(main.ENTRY_TEXT))
