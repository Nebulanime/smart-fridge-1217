"""Emit the final make.fun bounty entry as plain text."""

import os

ENTRY = "Fourth opening at 2 AM: staring into my cold glow won't turn the leftover rice into cake."
OUTPUT_DIRECTORY = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIRECTORY, "entry.txt")
MAX_LENGTH = 180


def validate_entry(entry: str) -> None:
    """Reject empty, multiline, or overlong entries."""
    if not entry:
        raise ValueError("entry must be non-empty")
    if "\n" in entry or "\r" in entry or len(entry.splitlines()) != 1:
        raise ValueError("entry must be a single line")
    if len(entry) > MAX_LENGTH:
        raise ValueError(f"entry must be at most {MAX_LENGTH} characters")


def write_entry(entry: str, path: str) -> None:
    """Write the entry exactly, without adding a trailing newline."""
    os.makedirs(OUTPUT_DIRECTORY, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as output_file:
        output_file.write(entry)


def main() -> None:
    validate_entry(ENTRY)
    write_entry(ENTRY, OUTPUT_PATH)


if __name__ == "__main__":
    main()
