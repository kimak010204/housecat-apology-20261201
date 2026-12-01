#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology.

Writes the cat's one-sentence apology to $MAKEFUN_OUTPUT_DIR/entry.txt.

The line is judged against the published brief: one single sentence, from
the cat's point of view, apologising for knocking a full cup of coffee onto
a keyboard, with no genuine regret anywhere in it. It must be funny on the
first read, take the cat's side, use concrete feline logic instead of a
stock cat line, and land the joke in the last few words.

Chosen line: the cat reframes the spill as a favour. The coffee was in
the cat's sunbeam, so the cat "moved" it onto the keyboard (feline logic:
everything on the desk belongs to the cat), claims the coffee wanted to
be there, and closes with entitlement ("you're welcome") plus the
punchline in the final words ("it types faster now").

Gate (competition.yaml): /output/entry.txt must be UTF-8 text of 1 to 200
characters, not only white space. The program asserts that before writing.
"""

import os

# The apology: one sentence, 150 characters, zero genuine regret.
LINE = (
    "Sorry, your coffee was sitting in my sunbeam, so I moved it onto "
    "the keyboard, where it clearly wanted to be \u2014 you're welcome, "
    "it types faster now."
)


def main() -> None:
    line = LINE
    # Gate checks, mirroring the sealed scorer: 1-200 chars, not blank,
    # exactly one line (no newline characters inside the sentence).
    assert isinstance(line, str) and line, "entry must be non-empty text"
    assert 1 <= len(line) <= 200, f"entry is {len(line)} chars, gate is 1-200"
    assert line.strip(), "entry must not be only white space"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    # Exactly one sentence: a single terminal full stop, no other
    # sentence-ending punctuation anywhere in the line.
    assert line.endswith("."), "entry must end with a full stop"
    body = line[:-1]
    assert "." not in body and "!" not in body and "?" not in body, (
        "entry must be exactly one sentence"
    )

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
