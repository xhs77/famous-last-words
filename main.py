"""Emit the Famous Last Words entry line for the grader."""

from pathlib import Path

MAX_CHARS = 140


def load_line() -> str:
    source = Path(__file__).with_name("entry.txt")
    line = source.read_text(encoding="utf-8").strip()
    if not line:
        raise ValueError("entry line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must stay on one line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over {MAX_CHARS}")
    return line


def emit(line: str) -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line, encoding="utf-8")


def main() -> None:
    emit(load_line())


if __name__ == "__main__":
    main()
