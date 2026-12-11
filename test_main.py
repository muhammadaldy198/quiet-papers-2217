import re
import subprocess
import sys
from pathlib import Path

text = Path("main.py").read_text(encoding="utf-8")
match = re.search(r'ENTRY_TEXT = "([^"]+)"', text)
assert match, "ENTRY_TEXT missing"
line = match.group(1)

# Gate: exactly one line, 1..120 chars, pivot last.
assert "\n" not in line
assert 1 <= len(line) <= 120, len(line)
assert line.endswith("everything.")
assert line.count(".") == 1

# Mechanism bans (redo7): no redo6 on-my-way-text/sentence flip, no hat/winner
# object-race skeleton, no setup-object pivot. Word-level, not substring.
words = re.findall(r"[a-z']+", line.lower())
for banned in ("sentence", "hat", "win", "texted", "message"):
    assert banned not in words, banned
assert "on my way" not in line.lower()

# Lone joke shape: one breath, single comma hinge before the turn.
assert line.count(",") == 1

# Length anchor: redo7 survivor locked at 95 chars, under the 120 gate.
assert len(line) == 95
assert len(line.encode("utf-8")) == 95

# Running the program writes exactly the shipped line to /output/entry.txt.
subprocess.run([sys.executable, "main.py"], check=True)
out = Path("/output/entry.txt").read_text(encoding="utf-8")
assert out == line + "\n", repr(out)
assert out.count("\n") == 1

print(f"PASS gate {len(line)} chars: {line}")
