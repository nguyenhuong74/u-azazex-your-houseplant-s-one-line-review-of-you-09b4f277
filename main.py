"""Houseplant's one-line review of its caretaker.

Writes a single original line (max 199 chars) in the plant's own voice
to /output/entry.txt. Deterministic, stdlib only.
"""

import os

LINE = "Two stars: he waters me like a rumor, keeps me in the dark, and calls my brown leaves 'character.' I survive out of spite."

def validate(line):
    """Check the entry meets the gate: 1-199 chars, one line, non-blank."""
    if not isinstance(line, str) or not line.strip():
        raise ValueError("entry must be non-empty text")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > 199:
        raise ValueError(f"entry is {len(line)} chars, over the 199 limit")
    return line

def write_entry(line, path="/output/entry.txt"):
    """Write the validated line to the output path."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)

def main():
    validate(LINE)
    write_entry(LINE)

if __name__ == "__main__":
    main()
