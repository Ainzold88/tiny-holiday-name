"""Pocket Archaeology Day — a tiny holiday entry for make.fun.

Writes the one-line holiday text to ``/output/entry.txt`` by default, or
to ``$MAKEFUN_OUTPUT_DIR/entry.txt`` when that environment variable is
set (used for local testing without touching the real output path).
"""

import os
from pathlib import Path

# The entry text: a name plus a small, doable ritual. Kept to a single
# line and well under the 140-character gate.
ENTRY_TEXT = (
    "Pocket Archaeology Day: empty one coat pocket, line up its three "
    "oldest receipts, and thank them for proving you were somewhere once."
)

# Gate constants, verified against the kit's RULES.txt.
MAX_CHARS = 140
OUTPUT_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_DIR_ENV = "MAKEFUN_OUTPUT_DIR"


def output_path() -> Path:
    """Return where the entry file should be written."""
    output_dir = os.environ.get(OUTPUT_DIR_ENV) or DEFAULT_OUTPUT_DIR
    return Path(output_dir) / OUTPUT_FILENAME


def main() -> None:
    """Validate the entry text and write it to the output file."""
    text = ENTRY_TEXT.strip()
    if "\n" in text or "\r" in text:
        raise ValueError("Entry text must be a single line.")
    if not text:
        raise ValueError("Entry text must not be empty.")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"Entry text is {len(text)} characters; limit is {MAX_CHARS}."
        )

    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
