"""Gate test for the shipped late-excuse line (kept small on purpose)."""

from main import ENTRY_TEXT


def main() -> None:
    assert 1 <= len(ENTRY_TEXT) <= 120, len(ENTRY_TEXT)
    assert "\n" not in ENTRY_TEXT
    assert ENTRY_TEXT == "They seated me with the plus-ones, so I applauded my own name from the wrong table."
    lowered = ENTRY_TEXT.lower()
    for banned in ("rehearsal", "opening night", "phone", "wake", "hat", "yesterday", "maps", "shortcut", "sentence"):
        assert banned not in lowered, banned
    print(f"PASS gate {len(ENTRY_TEXT)} chars, one line, banned mechanisms absent")


if __name__ == "__main__":
    main()
