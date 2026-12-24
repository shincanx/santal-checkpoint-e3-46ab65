"""Checkpoint Santal: a beginner kitchen-table perfume, judged by smell-days.

Design notes for this third entry, written from the bounty brief alone:

The brief asks for one short recipe (at most 1000 characters) inspired by
the publicly known Santal 33 notes -- sandalwood, cardamom, iris, violet,
ambrox, leather, papyrus and cedar -- with grams per ingredient for a
100 gram batch, simple mixing and maceration steps, a plainly stated
curing time, and a clear patch-test warning.  The judge weighs, in order:
on-subject completeness, buildable proportions that plausibly read as
sandalwood / iris / leather, beginner-simple steps, the patch test, and
one-pass readability with no padding.

Angle chosen here, deliberately unlike a plain ingredient list and unlike
a staged two-bottle build: a checkpoint cure.  A first-time maker cannot
tell whether a young blend is wrong or merely unfinished, so the recipe
gives three dated smell checkpoints on paper (day 1 sharp cardamom,
day 7 powdery iris and violet, day 14 creamy sandalwood over dry papyrus,
cedar and soft leather) and one calm correction rule -- if it is still
harsh, cure seven more days and do not add oil.  That turns waiting,
the part beginners most often ruin by tinkering, into the method itself.

Proportions: every amount ends in .0 or .5 so a cheap 0.1 g kitchen scale
can hit each one without squinting, yet the ratios stay perfumer-plausible.
Sandalwood oil is the largest fragrance material at 8.0 g, so the creamy
woody core leads.  Iris at 2.0 g plus violet at 1.0 g gives the powdery
floral heart without turning soapy.  Leather is held to 1.0 g, enough for
the suede shadow, never enough to turn harsh or smoky.  Cardamom at
1.0 g is the bright spicy opening; papyrus 2.0 g and cedarwood 2.5 g keep
the dry, papery-woody frame; ambrox 2.5 g supplies the musky, skin-like
glow and staying power.  Dipropylene glycol 2.0 g helps the thicker
fragrance oils dissolve evenly in the perfumer's alcohol base of 78.0 g,
for a finished strength near one fifth fragrance materials -- clearly
present, still forgiving on skin after a patch test.

Safety is stated as an action, not a footnote: dab a little inside the
elbow, wait a full 24 hours, and do not use the blend if it reddens,
itches or burns; keep it off broken skin and away from eyes.

The program below stores the formula as data, checks that the grams sum
to exactly 100.0 and that the rendered text fits the 1000-character cap,
then writes the recipe to entry.txt in the output directory.
"""

import os

# (ingredient, grams) -- order is the order a maker weighs them in.
FORMULA = [
    ("perfumer's alcohol", 78.0),
    ("dipropylene glycol", 2.0),
    ("sandalwood oil", 8.0),
    ("cedarwood oil", 2.5),
    ("cardamom oil", 1.0),
    ("iris fragrance oil", 2.0),
    ("violet fragrance oil", 1.0),
    ("ambrox fragrance oil", 2.5),
    ("leather fragrance oil", 1.0),
    ("papyrus fragrance oil", 2.0),
]

ENTRY = (
    "Checkpoint Santal (100g), inspired by Santal 33 - not a copy.\n"
    "Weigh on a 0.1g scale (every amount ends .0 or .5): perfumer's "
    "alcohol 78.0g, dipropylene glycol 2.0g, sandalwood oil 8.0g, "
    "cedarwood oil 2.5g, cardamom oil 1.0g, iris fragrance oil 2.0g, "
    "violet fragrance oil 1.0g, ambrox fragrance oil 2.5g, leather "
    "fragrance oil 1.0g, papyrus fragrance oil 2.0g. Total: 100.0g.\n"
    "1) Tare a clean glass bottle, add the alcohol and glycol, then the "
    "oils; cap and swirl 1 minute. Label the name and date.\n"
    "2) Macerate 14 days cool and dark, swirling daily. Smell on paper, "
    "not skin: day 1 sharp cardamom, day 7 powdery iris and violet, "
    "day 14 creamy sandalwood over dry papyrus, cedar and soft leather. "
    "Still harsh? Cure 7 more days; do not add oil. Then funnel it "
    "into a spray bottle.\n"
    "3) Patch test before wearing: dab a little inside your elbow and "
    "wait 24 hours. Do not use it if skin reddens, itches or burns; "
    "keep off broken skin and away from eyes."
)


def main() -> None:
    total = round(sum(grams for _name, grams in FORMULA), 10)
    assert total == 100.0, f"formula sums to {total}g, not 100.0g"
    assert 1 <= len(ENTRY) <= 1000, f"entry is {len(ENTRY)} characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote entry.txt: {len(ENTRY)} chars, {total:.1f}g total")


if __name__ == "__main__":
    main()
