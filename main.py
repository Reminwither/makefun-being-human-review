"""Submit a one-line review of *being human* to the make.fun contest.

The joke: the review is written as if a person were a piece of consumer tech.
"Great graphics" is our vision, but the "battery" (stamina) is terrible —
we need eight hours "offline" (asleep) every single day, and even then we
still "wake up buffering" (slow and groggy in the morning). Hence two stars.

The single-line entry is written to /output/entry.txt as UTF-8 with no
trailing newline.
"""

import re
from pathlib import Path

# --- Entry and destination -------------------------------------------------
ENTRY = (
    "Great graphics, terrible battery: I need eight hours offline daily "
    "and still wake up buffering. ★★☆☆☆"
)
OUTPUT_PATH = Path("/output/entry.txt")

# --- Contest rules ---------------------------------------------------------
MIN_CHARS = 1
MAX_CHARS = 180
MAX_WORDS = 25
SENTENCE_ENDINGS = ".!?"
STAR_RATING_RE = re.compile(r"[★☆]{2,5}$")


def validate(text: str) -> bool:
    """Return True if ``text`` satisfies every contest rule, else raise.

    Rules: 1-180 characters, a single sentence, 25 words or fewer, and a
    trailing star rating.
    """
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be {MIN_CHARS}-{MAX_CHARS} characters")
    if sum(text.count(p) for p in SENTENCE_ENDINGS) != 1:
        raise ValueError("entry must be a single sentence")
    if len(text.split()) > MAX_WORDS:
        raise ValueError(f"entry must be {MAX_WORDS} words or fewer")
    if not STAR_RATING_RE.search(text):
        raise ValueError("entry must end with a star rating")
    return True


def main() -> None:
    """Validate the entry, then write it exactly (no trailing newline)."""
    validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
