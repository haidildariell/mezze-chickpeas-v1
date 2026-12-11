"""Mezze Chickpeas — one-line 3-ingredient recipe entry.

Writes exactly one line (under the 160-character limit) to
/output/entry.txt, falling back to ./entry.txt when /output
is not writable.
"""

import os

ENTRY = "Chickpeas, yogurt, chili crisp: fry untouched 8 minutes till crackling, spoon over cold yogurt, drizzle chili oil—hot, cold, creamy, mezze luxury."
MAX_CHARS = 160


def validated_line():
    """Return the entry with a trailing newline, checked first."""
    if not ENTRY.strip():
        raise ValueError("entry must not be empty")
    if len(ENTRY) >= MAX_CHARS:
        raise ValueError("entry must stay under 160 characters")
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    return ENTRY + "\n"


def write_entry(line):
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(line)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as fh:
            fh.write(line)


def main():
    write_entry(validated_line())


if __name__ == "__main__":
    main()
