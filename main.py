#!/usr/bin/env python3
"""Weak Wi-Fi, Strong Coffee — an out-of-office one-liner.

Writes one short auto-reply line to /output/entry.txt: a warm, dry,
genuinely settable away message. The voice is a person who judges a place
by its Wi-Fi and its coffee — weak signal, strong brew, back on Monday
brighter than they left.

The line (109 characters, inside the 1-120 gate):
    Out of office until Monday, recharging where the Wi-Fi is weak and
    the coffee is strong. Back soon, brighter.
"""

from pathlib import Path

LINE = (
    "Out of office until Monday, recharging where the Wi-Fi is weak "
    "and the coffee is strong. Back soon, brighter."
)

OUTPUT_PATH = Path("/output") / "entry.txt"


def build_line() -> str:
    """Collapse the source line to single spaces and check the gate.

    The gate needs 1-120 UTF-8 characters, not only whitespace, and the
    judge reads a single line — so no newline may survive in the text.
    """
    line = " ".join(LINE.split())
    assert 1 <= len(line) <= 120, f"line is {len(line)} chars, gate is 1-120"
    assert line.strip(), "line must not be only whitespace"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    return line


def main() -> None:
    line = build_line()
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line, encoding="utf-8")
    print(f"wrote {len(line)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
