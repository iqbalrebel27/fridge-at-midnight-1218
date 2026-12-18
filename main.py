"""One Line: The Fridge at Midnight — make.fun entry.

Writes exactly one sentence (<= 280 characters) to the output directory:
$MAKEFUN_OUTPUT_DIR/entry.txt when set, else /output/entry.txt, with a
mirror at output/entry.txt next to this file. Deterministic: same bytes
on every run.
"""

import os
from pathlib import Path

LINE = (
    "I opened the fridge at midnight to find every condiment "
    "already standing for my intervention."
)


def check(line: str) -> None:
    # Gate: one sentence, at most 280 characters.
    assert len(line) <= 280, len(line)
    assert len(line) <= 120, "keep it short: economy is a judging criterion"
    assert len(line) <= 100, "round-2 sharpening: payoff must land fast"
    # Preparedness beat: they were waiting, not merely upright.
    assert "every condiment already standing" in line
    assert line.endswith(".")
    assert line.count(".") == 1
    assert not any(mark in line for mark in ("!", "?", ";", ":"))
    assert "\n" not in line and "  " not in line
    assert line == line.strip()
    # Scene: the exact moment — opening the fridge at midnight.
    assert "opened the fridge at midnight" in line
    # Payoff lands on the final word, with no tail after the reveal.
    assert line.endswith("intervention.")
    # Stock angles stay out.
    for stock in ("interrogation", "diet", "cheese", "staring back"):
        assert stock not in line.lower()


def main() -> None:
    check(LINE)
    payload = LINE + "\n"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(payload, encoding="utf-8")
    mirror = Path(__file__).resolve().parent / "output"
    mirror.mkdir(parents=True, exist_ok=True)
    (mirror / "entry.txt").write_text(payload, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
