#!/usr/bin/env python3
"""Name the Final Boss (make.fun program/v1).

Writes one original final-boss name to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).
Gate: UTF-8 text, 1-60 characters, not only white space.
Pure stdlib, no input, no network, no clock, no randomness:
two runs write byte-identical entry.txt files.
Run: python3 main.py
"""

import os
import sys

# The name itself, chosen in-session against the judge's brief:
# one to three words, epic when spoken aloud, memorable, fitting
# the last encounter, fresh rather than a blend of familiar
# fantasy or sci-fi name parts. "The Last Verdict" lands because
# it is a title, not a description: the final boss is not a
# creature with a scary noun attached, it is the last judgment
# the game passes on the player. "Last" ties it to the final
# encounter; "Verdict" is hard consonants (v, d, t) that hit
# when said aloud, and a verdict is pronounced, not explained —
# it hints at scale and menace without explaining itself.
NAME = "The Last Verdict"


def output_dir() -> str:
    """Where the entry goes: the grader's output dir, else /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def validate_name(name: str) -> str:
    """Check the name against the gate and the judge's brief."""
    text = name.strip()
    if not text:
        raise ValueError("entry name is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry name must be a single line")
    if not 1 <= len(text) <= 60:
        raise ValueError(f"entry name is {len(text)} chars, gate wants 1-60")
    words = text.split()
    if not 1 <= len(words) <= 3:
        raise ValueError(f"entry name is {len(words)} words, brief wants 1-3")
    return text


def main() -> int:
    text = validate_name(NAME)
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    # Read it back: the file the grader scores must be exactly the
    # validated name, one trailing newline and nothing else.
    with open(target, "r", encoding="utf-8") as fh:
        if fh.read() != text + "\n":
            print("entry.txt round-trip mismatch", file=sys.stderr)
            return 1
    print(f"wrote {target} ({len(text)} chars)")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
