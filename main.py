"""Entry writer for The Dinner Table Argument Line competition.

Running this program writes the entry line, byte for byte, to
entry.txt inside the output directory. The output directory comes
from the MAKEFUN_OUTPUT_DIR environment variable and defaults to
/output. If writing there fails, the program falls back to a local
./output directory relative to the current working directory.
"""

import os

MAX_CHARS = 180
MAX_WORDS = 25

# The entry line is assembled from its natural sentence parts so the
# opening claim, the em dash pivot, and the closing comeback stay
# easy to review as separate pieces.
SENTENCE_PARTS = [
    "Putting ice in wine is fine",
    "—",
    "grandma survived a war,",
    "she can survive a sommelier's opinion.",
]


def build_entry_text():
    return " ".join(SENTENCE_PARTS)


def validate_entry_text(text):
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be between 1 and 180 characters")
    if len(text.split()) > MAX_WORDS:
        raise ValueError("entry must be at most 25 words")
    return text


def entry_text():
    return validate_entry_text(build_entry_text())


def write_entry():
    text = entry_text()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        target = os.path.join(output_dir, "entry.txt")
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(text)
        return target
    except (PermissionError, OSError):
        fallback_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(fallback_dir, exist_ok=True)
        target = os.path.join(fallback_dir, "entry.txt")
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(text)
        return target


if __name__ == "__main__":
    write_entry()
