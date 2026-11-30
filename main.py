"""One Word for Monday: propose a single word to replace Monday.

The chosen word is "Munday": an old spelling of Monday that still reads
as a proper name, sounds the same as the day it replaces, and drops into
any sentence where Monday would go ("See you on Munday").

Standard library only. The program writes the word to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""

import os

WORD = "Munday"


def validate_entry(text):
    """Check the entry against the bounty gate before writing it out."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(text) > 20:
        raise ValueError("entry must be at most 20 characters")
    if any(char.isspace() for char in text):
        raise ValueError("entry must be a single word with no spaces")
    return text


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(validate_entry(WORD))


if __name__ == "__main__":
    main()
