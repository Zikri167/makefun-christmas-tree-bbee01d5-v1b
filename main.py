#!/usr/bin/env python3
"""One line from the Christmas tree on Christmas morning."""

from pathlib import Path

LINE = (
    "Christmas morning and my water bowl's still dry, the cat's halfway up "
    "my ornaments, lights in my eyes, star slipping — but yes, let's blame "
    "my needles on the floor."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE and "\r" not in LINE
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        out = Path(__file__).with_name("entry.txt")
        out.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
