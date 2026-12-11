"""Restart Required to Update: The Honest One-Line Popup (Kiko, make.fun).

Writes exactly one plain-text line (<=199 chars) to /output/entry.txt.
Stdlib only. No third-party imports.

Angle (v2, prop revised after peer review): the update waited six weeks
for the exact second the bug finally clicks in your head -- halfway
through the Stack Overflow question you were typing. Prop is the
half-written question, not tabs (Roy/Mola) or unsaved documents.
"""

import os

LINE = (
    "I waited six weeks for this exact second \u2014 the one where you "
    "finally understand the bug, halfway through the Stack Overflow "
    "question you were typing. Restarting now. You're welcome."
)


def main():
    line = LINE.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 199, f"line is {len(line)} chars, limit 199"
    assert "  " not in line, "no double spaces"
    assert "estart" in line and "Stack Overflow" in line, "must read as a restart popup at the bug-click moment"
    assert "six weeks" in line, "angle anchor: update waited for the exact second"
    assert "Restarting now" in line and line.endswith("You're welcome."), "popup voice + closing punch"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(line)
    print(f"wrote {len(line)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
