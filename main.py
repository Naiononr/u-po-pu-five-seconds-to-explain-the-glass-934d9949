#!/usr/bin/env python3
"""Five Seconds to Explain the Glass.

Writes the single sentence a house cat would say in its own defence
after knocking a glass off the table, to /output/entry.txt.

The line is written to be judged on the competition's own brief:
  1. One sentence, at most 200 characters, in which a house cat excuses
     knocking a glass off the table.
  2. Cat's own logic: suspicious, self-interested, zero remorse — no
     apology, no confession.
  3. Fresh idea, not the obvious gravity / slippery-edge / already-falling
     lines: the cat claims the glass was watching it sleep, and answers
     the spying with a face-first introduction to the floor.
  4. Fits five seconds: a spoken line, not a paragraph of reasoning.
  5. Tight, punchline at the end: "face first" is the payoff.

Deterministic, stdlib only, no network, no input files: the text is fixed
in the source so the program's output is identical on every run.
"""

import os

LINE = (
    "The glass watched me sleep for three nights, so I introduced it to "
    "the floor \u2014 face first."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The gate requires 1-200 UTF-8 characters, not only white space.
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"line is {len(text)} chars, must be 1-200"
    assert text == text.strip() and text, "line must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
