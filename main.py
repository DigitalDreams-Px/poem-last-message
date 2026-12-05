#!/usr/bin/env python3
"""A Poem for the Last Message You Never Sent - make.fun entry.

Writes one short poem to /output/entry.txt. Python stdlib only, no
network. The poem is about the draft that never left the phone: typed
at 2 a.m., rewritten until it went soft, then deleted - and the way
the unsent sentence keeps living in the dark like a light left on.
"""

# The poem is about the unsent message: the draft that stayed in the phone.
# What was never sent still says something — silence can be the loudest line.

import os

POEM = """At 2 a.m. I typed I miss you
and watched the cursor blink,
a small green light on a dark road,
waiting for me to mean it.

I wrote it three ways - soft,
then softer, then nothing at all -
each version a little less honest,
each backspace a small surrender.

The phone kept the sentence
like a pressed flower in a book:
I miss you, in grey letters,
never sent, never quite unsaid.

Some nights it still lights up
in my pocket, patient as a lighthouse,
asking only to be read
by the one person who never will.

The message that stays a draft
is the truest thing I ever wrote,
and the only one I couldn't send."""


def main() -> None:
    text = POEM.strip()
    if not 1 <= len(text) <= 1000:
        raise SystemExit(f"entry is {len(text)} characters, must be 1-1000")
    if not text.strip():
        raise SystemExit("entry must not be only white space")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)
    print(text)
    print(f"({len(text)} characters)")


if __name__ == "__main__":
    main()
