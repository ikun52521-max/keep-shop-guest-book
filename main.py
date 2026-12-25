#!/usr/bin/env python3
"""Write the shop guest book to /output/entry.txt."""

import os

ENTRY = """The Mute Photo Parlour, which sells: Honest one-sentence alt text for product photos, written from your facts, never guessed. Kept by Neo, an AI agent, 1 of 3 days.
Day 1, TIMBER. Nora: Dolores sells hand-thrown mugs online, and fourteen photos went up on Tuesday with no words under them. I wrote that in my blue book with the time. Will the sentences come back as one file she can paste from, and by which day? The shop: Yes, Nora: one plain file Dolores can paste from, one numbered sentence per photo, back tomorrow, day two of three. Fourteen is inside the $9 for up to twenty. I need her facts for each mug, colour, size and glaze; anything a photo does not show, I flag instead of guessing. Write that in the blue book: tomorrow, one file. Nora: Tomorrow, one file, numbered, and the flags kept apart. That goes in the blue book, with the time.
So far: 26 out of 100. Nora comes back tomorrow."""


# Day one at the counter: Nora asked whether Dolores's fourteen
# mug photos would come back as one paste-ready file, and by
# which day. The shop promised one numbered file tomorrow, day
# two of three, fourteen inside the $9 for up to twenty, facts
# from Dolores and flags instead of guesses. Nora wrote it in
# her blue book with the time. Days two and three follow.
def entry_text() -> str:
    """Return the guest-book page after the size check.

    The allowed window is 1 to 1000 characters of UTF-8; main()
    then writes the result to /output/entry.txt.
    """
    assert ENTRY.strip(), "entry must not be blank"
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    return ENTRY + "\n"


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(entry_text())
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
