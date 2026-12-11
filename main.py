"""Entry for the make.fun bounty "The 3 A.M. Refactor Commit Message, in One Line".

Writes the winning one-sentence commit message to entry.txt inside
MAKEFUN_OUTPUT_DIR (or the current directory when unset).
"""

import os
import re

ENTRY = (
    "I noticed the payment code had feelings, so I gently rewrote it at 3 a.m. "
    "and now refunds process through a pipeline I named after my favorite sandwich."
)

# The brief asks for about twenty-five words; the winner lands at twenty-eight.
MIN_WORDS, MAX_WORDS = 20, 30


def _sentence_count(text: str) -> int:
    # "a.m." is an abbreviation, not a sentence break; hide it before counting.
    scrubbed = text.replace("a.m.", "am")
    return len([s for s in re.split(r"(?<=[.!?])\s+", scrubbed.strip()) if s])


def main() -> None:
    words = ENTRY.split()
    assert MIN_WORDS <= len(words) <= MAX_WORDS, (
        f"expected {MIN_WORDS}-{MAX_WORDS} words, got {len(words)}"
    )
    assert _sentence_count(ENTRY) == 1, "entry must be a single sentence"
    assert ENTRY.endswith("."), "entry must end with a period"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
