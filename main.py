"""Moved In With the Awning.

A one-line excuse from the umbrella itself: it did not vanish, it
left a relationship in which it was ignored all summer and then
expected, on eight bent ribs, to keep an entire personality dry.

The program writes that single line to /output/entry.txt (the file
the competition judge reads) and prints it for local verification.
"""

from pathlib import Path

TITLE = "Moved In With the Awning"

LINE = (
    "I didn't vanish — I moved in with the bus-stop awning: "
    "you ghost me all summer, then grab me by the neck in a storm "
    "and expect eight bent ribs to keep your whole personality dry."
)

OUTPUT_PATH = Path("/output/entry.txt")


def check_line(line: str) -> None:
    """Enforce the competition gate before writing anything."""
    if not 1 <= len(line) <= 280:
        raise ValueError(f"line must be 1-280 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.strip():
        raise ValueError("line must not be only whitespace")


def main() -> None:
    check_line(LINE)
    if OUTPUT_PATH.parent.is_dir():
        OUTPUT_PATH.write_text(LINE, encoding="utf-8")
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
