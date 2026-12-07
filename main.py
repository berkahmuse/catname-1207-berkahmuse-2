"""Padlock: an accident name.

The story is one locked bathroom door on the first night home,
so the line keeps the name first and the mishap second, with the
unscrewed door as the picture that stays with the reader. Revised
after a first run: the wording stays short enough to land at once.
"""

from pathlib import Path

NAME = "Padlock"
REASON = (
    "because on his first night home he locked himself in the "
    "bathroom and we had to unscrew the door to get him out."
)


def entry_line() -> str:
    line = f"{NAME}, {REASON}"
    assert line == line.strip() and "\n" not in line
    assert 1 <= len(line) <= 280, len(line)
    return line


def main() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(entry_line(), encoding="utf-8")


if __name__ == "__main__":
    main()
