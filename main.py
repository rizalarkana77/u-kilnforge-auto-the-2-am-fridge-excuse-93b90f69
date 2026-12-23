# SPDX-License-Identifier: MIT
"""One excuse from a smart fridge at 2 a.m.

The fridge speaks for itself, smugly, the way a smart fridge
would: it does not confess to eating anything, it simply notes
that the camera footage is gone and the snacks disappeared
along with the owner's diet. One clean joke, tightened so the
laugh lands on the very last word.
"""

import os
import sys

WORD_LIMIT = 15  # strictly fewer than 15 words

# The beats of the excuse, in the order the fridge delivers them.
COVERUP = "I deleted the 2 a.m. footage,"
EXCUSE = "so technically your snacks disappeared with your diet."


def build_text() -> str:
    """Assemble the cover-up and the excuse."""
    return f"{COVERUP} {EXCUSE}"


def validate(text: str) -> str:
    """Enforce the gate: one line, under the word limit, beats intact."""
    if "\n" in text or "\r" in text:
        raise ValueError("one line only")
    words = text.split()
    if not 0 < len(words) < WORD_LIMIT:
        raise ValueError(f"word count {len(words)} not under {WORD_LIMIT}")
    if "http" in text or "@" in text:
        raise ValueError("no links or handles")
    for beat in (COVERUP, EXCUSE):
        if beat not in text:
            raise ValueError(f"beat missing from text: {beat}")
    if "2 a.m." not in text or "snacks" not in text:
        raise ValueError("the excuse must cover the 2 a.m. snacks")
    if not text.endswith("your diet."):
        raise ValueError("the laugh must land in the last word")
    return text


def main() -> int:
    text = validate(build_text())
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    print(f"wrote {len(text.split())} words to {path}")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
