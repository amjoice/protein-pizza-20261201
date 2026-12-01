"""Entry for make.fun bounty: Pitch the 1 kg High-Protein Pizza.

Writes one short pitch text to /output/entry.txt.
Gate: UTF-8 text, 1 to 600 characters, not only white space.
Standard library only, deterministic, no network.
"""

import os

ENTRY_TEXT = (
    "Bake a whole kilo that still eats like pizza night: 400g dough (250g "
    "strong flour + 25g whey isolate, water, yeast, salt) stretched thin and "
    "blistered crisp, 100g 0% Greek-yogurt garlic sauce, 200g mozzarella, "
    "200g seasoned chicken breast, 70g peppers and red onion, 30g parmesan. "
    "The protein adds up: dough ~47g, sauce ~10g, mozzarella ~44g, chicken "
    "~62g, parmesan ~11g - about 175g per pizza, 22g a slice. Top it, bake "
    "11-12 minutes on a preheated tray at your oven's hottest, rest 2 "
    "minutes. Tangy sauce, juicy chicken, real cheese pull, chewy-crisp "
    "crust: gym food you actually crave."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY_TEXT.strip()
    if not text:
        raise SystemExit("entry text is empty")
    if len(text) > 600:
        raise SystemExit(f"entry text too long: {len(text)} characters (max 600)")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
