#!/usr/bin/env python3
"""Funniest Cat Voicemail Greeting.

Writes one voicemail greeting, recorded by a cat, to /output/entry.txt.

The greeting is a single line of at most 120 characters. It is written as
a constant: the program is fully deterministic (two runs write the same
bytes), uses only the standard library, and never depends on the current
working directory -- the output path is absolute.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

# Miso the cat, recording her voicemail greeting.
# Why this line: it is unmistakably a cat's voicemail ("Leave a message
# after the meow"), the joke is specific to cats (knocking a glass off
# the table -- the brief's own example), the cat speaks in first person
# with attitude, and the punch ("I won't listen, I'm a cat") lands fast
# when read aloud. 118 characters and 118 bytes, within the 120 limit
# on either count, so no byte-vs-character ambiguity at the gate.
GREETING = (
    "You've reached Miso. I'm knocking your glass off the table. "
    "Leave a message after the meow. I won't listen, I'm a cat."
)


def main() -> None:
    text = GREETING
    assert 1 <= len(text) <= 120, f"greeting is {len(text)} chars, must be 1-120"
    assert text.strip(), "greeting must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
