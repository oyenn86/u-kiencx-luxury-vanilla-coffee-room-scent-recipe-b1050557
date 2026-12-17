"""Luxury Vanilla Coffee Room Scent Recipe.

Writes a short English room-scent recipe (<=800 characters) to
/output/entry.txt. Only ordinary kitchen ingredients, exact amounts,
simple steps, and a scent description. Room scent only: nothing goes
on skin, and there is no flammable solvent anywhere in it -- the
vanilla comes from vanilla sugar and a split pod, not an extract.

Design notes, so the balance is deliberate rather than lucky:

- Coffee is the base note, so it gets the largest amount, but the
  beans are only lightly crushed: whole-bean aroma reads roasted and
  expensive, while ground coffee would turn bitter and dusty.
- Vanilla sugar sweetens the steam without syrup; the split pod adds
  the creamy, almost custard depth that makes it smell "luxury"
  instead of merely sweet.
- Cocoa is kept to a teaspoon -- enough for a dark, truffle-like
  undertone, not enough to make the room smell like a bakery.
- One strip of orange peel is the lift. Without it, coffee plus
  vanilla can sit heavy; the peel keeps the top of the scent bright.
- A pinch of salt is the quiet trick: it rounds off bitterness in
  the steam the same way it does in a cup.
- Gentle heat, never a rolling boil, because boiling scorches the
  beans and the scent turns ashy within minutes.
"""

import os

RECIPE = (
    "Velvet Espresso Room Scent (room only, never on skin)\n"
    "You need: 500 ml water, 3 tbsp whole coffee beans lightly crushed, "
    "2 tsp vanilla sugar, 1/2 vanilla pod split lengthwise, 1 tsp cocoa "
    "powder, 1 strip of orange peel (no pith), 1 pinch of fine salt.\n"
    "Method: Put everything in a small saucepan. Heat until steaming, "
    "never boiling, then hold on the lowest heat for 20 minutes, topping "
    "up with hot water if it drops below halfway. Switch off and leave "
    "the pan uncovered in the room, out of reach of children and pets; "
    "re-warm for 10 minutes to revive it. Discard after one day.\n"
    "The scent: warm roasted coffee softened by creamy vanilla, a dark "
    "cocoa undertone and a bright whisper of orange -- like the first "
    "sip of a vanilla latte in a quiet hotel lounge."
)


def main() -> None:
    assert 1 <= len(RECIPE) <= 800, len(RECIPE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(RECIPE + "\n")
    print(RECIPE)
    print(f"({len(RECIPE)} characters)")


if __name__ == "__main__":
    main()
