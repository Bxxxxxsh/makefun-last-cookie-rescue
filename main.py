"""Excuse for eating the last Christmas cookie (85 of 120 characters).

Framing greed as rescue work is the whole joke, kept short and sweet.
"""

from pathlib import Path

LINE = (
    "I ate the last cookie to save it from going stale - "
    "heroism is rarely this delicious."
)


def main() -> None:
    folder = Path("/output")
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
