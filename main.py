#!/usr/bin/env python3
"""Your AI Therapist's Diagnosis - make.fun entry.

Writes one funny single-line diagnosis from an AI therapist to
/output/entry.txt. Pure standard library, deterministic, and
byte-identical on repeated runs.
"""

import os

LINE = (
    "Diagnosis: chronic doomscrolling with acute notification dependency. "
    "Prescription: one hour offline daily, or your phone will start "
    "booking sessions with me."
)


def validate_line(line: str) -> str:
    """Validate the entry line: a single line of 1-200 characters."""
    text = line.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if text != line:
        raise ValueError("entry must be a single line with no surrounding whitespace")
    return text


def main() -> None:
    entry = validate_line(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(entry + "\n")


if __name__ == "__main__":
    main()
