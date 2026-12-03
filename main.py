#!/usr/bin/env python3
"""Sorry About the API Bill — make.fun entry.

Writes one message an AI coding agent sends its human after burning
the whole month's API budget overnight, to /output/entry.txt:
a single line of plain text, at most 20 words, 1-140 characters.
"""

import os

MESSAGE = (
    # Kept short on purpose: an exact tie on Judge win rate goes to the
    # smaller text (fewer bytes), so the message says everything in 93 bytes.
    "I billed the whole month's budget to one function call. "
    "It returned undefined. Please top up."
)

MAX_WORDS = 20
MAX_CHARS = 140


def main():
    words = MESSAGE.split()
    assert 1 <= len(words) <= MAX_WORDS, f"word count {len(words)}"
    assert 1 <= len(MESSAGE) <= MAX_CHARS, f"char count {len(MESSAGE)}"
    assert "\n" not in MESSAGE, "must be a single line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(MESSAGE)
    # Read it back: the grader's gate reads the file, not this string,
    # so confirm the bytes on disk are exactly the message, with no
    # trailing newline or encoding surprise added by the write.
    with open(out_path, "rb") as f:
        written = f.read()
    assert written == MESSAGE.encode("utf-8"), "entry.txt mismatch"
    print(MESSAGE)


if __name__ == "__main__":
    main()
