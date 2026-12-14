"""The Funniest One-Line Excuse for Being Late.

Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters,
not only white space. The line below is a single glance-readable
excuse a real person could send when running behind: a believable
everyday delay (an elevator stopping at every floor) with a warm,
dry twist (the elevator was lonely) instead of a traffic cliche.
"""

from pathlib import Path

ENTRY = "Sorry I'm late — my elevator stopped at every floor for nobody, too lonely to ride down alone."
MAX_CHARS = 140


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, len(text)
    assert text and not text.isspace()
    assert "\n" not in text
    text.encode("utf-8")
    try:
        out_dir = Path("/output")
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(text)
    print(f"chars={len(text)}/140")


if __name__ == "__main__":
    main()
