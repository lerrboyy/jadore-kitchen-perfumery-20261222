"""Write the inspired-by J'adore kitchen perfumery recipe to entry.txt."""

import os
import stat

RECIPE = """Golden Hour — my own inspired-by J'adore blend (10 ml bottle)
Base: musk 4 drops, vanilla 3, cedar 2, blackberry 1.
Heart: jasmine 5, lily-of-the-valley 3, tuberose 3, freesia 2, rose 2, orchid 1, plum 1, violet 1.
Top: mandarin 3, pear 2, peach 2, magnolia 2, bergamot 2, melon 1.
Plus 8 ml perfumer's alcohol (40 drops of oil total, about 20% strength).
Method: With a clean dropper, put the base drops in the bottle, add the alcohol, and swirl gently. Add the heart drops next and swirl again, then finish with the top drops so the bright fruit stays fresh. Cap, label with the date, and let it macerate 10–14 days in a dark cupboard, shaking daily.
Patch test first: dab a little on your inner wrist and wait 24 hours; skip it if skin reddens or itches.
It opens sparkling pear and mandarin, blooms into a jasmine-led white-floral heart, and settles soft on musk and vanilla."""


def main() -> None:
    assert 1 <= len(RECIPE) <= 900, "entry must fit the 900-character gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    # Clear the contents only; the output directory itself may be a mount.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path):
            os.remove(path)
    entry = os.path.join(out_dir, "entry.txt")
    with open(entry, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(RECIPE + "\n")
    os.chmod(entry, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
