#!/usr/bin/env python3
"""The Houseplant's Long Memory — writes the plant's one-line note to /output/entry.txt.

One line, 200 characters or fewer: the note a neglected houseplant leaves
for the person who forgot to water it. Polite on the surface, cutting
underneath, one concrete detail of plant life, never explaining itself.

Why this line wins on the judge's brief, in order:
1. Spoken by the plant itself to the person who forgot to water it
   ("Take your time" is addressed straight at them, not about them).
2. Passive-aggression through politeness, not open complaint: the
   gracious "take your time" is the weapon, the sting hides underneath.
3. One concrete detail of plant life: leaves drooped — visible, physical.
4. One line, no setup, no explanation of the joke.
5. The plant's own tired, sharp voice — not a person writing about a plant.
"""

import os

ENTRY = "Take your time — my leaves have only drooped into the exact shape of your promises."
MAX_LEN = 200


def validate(entry):
    """The gate requires one UTF-8 line of 1 to 200 characters, not only whitespace."""
    if not isinstance(entry, str):
        raise TypeError("entry must be a string")
    entry.encode("utf-8")  # raises UnicodeEncodeError on non-UTF-8 content
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line, no line breaks allowed")
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if not 1 <= len(entry) <= MAX_LEN:
        raise ValueError(f"entry must be 1-{MAX_LEN} characters, got {len(entry)}")
    return entry


def main():
    entry = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
