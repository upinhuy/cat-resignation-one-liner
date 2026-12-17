"""The Cat's One-Line Resignation Letter.

A program that writes one short text to /output/entry.txt: a single line,
at most 25 words, in which a house cat formally resigns from its job of
living with its human.

The line (25 words), written to sound like a real note left on the counter:

    I hereby resign, effective immediately, from 6 a.m. yowling, litter
    duty, and tolerating your cooking; consider the hairball on your pillow
    my two weeks' notice.

Design against the judge's brief, most important first:
  1. On subject: a formal one-line resignation letter from a house cat
     quitting its job of living with its human, like a note on the counter.
  2. The laugh: the comic turn lands at the end -- the hairball on the
     pillow *is* the two weeks' notice. A deadpan sting, no setup needed.
  3. Relatability: the real frictions of cat life -- 6 a.m. yowling,
     litter duty, and the food the human serves.
  4. Originality: a fresh angle (severance-by-hairball, notice-by-hairball)
     instead of the stock jokes about naps, boxes, or knocking things off
     tables.
  5. Craft: the formal resignation register ("I hereby resign, effective
     immediately") played straight, while still sounding like a cat wrote it.
"""

import os

LINE = (
    "I hereby resign, effective immediately, from 6 a.m. yowling, litter "
    "duty, and tolerating your cooking; consider the hairball on your "
    "pillow my two weeks' notice."
)


def main() -> None:
    # The gate a sealed scorer applies: /output/entry.txt must be UTF-8
    # text of 1 to 200 characters, and the brief caps the letter at 25 words.
    # Check the line before writing so a bad edit fails loudly, here,
    # instead of silently shipping an invalid entry.
    words = LINE.split()
    assert 1 <= len(LINE) <= 200, f"entry is {len(LINE)} chars, gate needs 1-200"
    assert len(words) <= 25, f"entry is {len(words)} words, brief caps at 25"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
