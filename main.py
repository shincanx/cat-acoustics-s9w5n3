#!/usr/bin/env python3
"""Drama, Distance, and Acoustics — one-line cat excuse entry."""

import os

ENTRY_TEXT = (
    "I only meant to push it two inches; "
    "it chose drama, distance, and acoustics."
)


MAX_CHARS = 280


def validate(text: str) -> str:
    """Guard the one-line, 280-character entry contract."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, limit is {MAX_CHARS}")
    return text


def main() -> None:
    text = validate(ENTRY_TEXT)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


if __name__ == "__main__":
    main()
