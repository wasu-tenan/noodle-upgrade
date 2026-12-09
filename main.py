"""One Instant Noodle Pack, One Genius Upgrade.

Writes the single best instant-noodle upgrade -- one plain-text sentence,
at most 180 characters -- to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).

The upgrade: one heaped spoon of Kewpie mayonnaise whisked into the hot
broth. It is a real, widely used home-cook move: the emulsion turns the
thin instant broth creamy and rich, the way a tonkotsu broth coats the
noodles, for the price of a spoonful from a jar in the fridge.

Six candidate sentences were compared pairwise against the judge brief
(deliciousness, practicality, vivid detail, single-best focus). The
winner above beat the 6-minute-30-second egg, the Lao Gan Ma chili crisp,
the 15-gram parmesan, the melted cheese slice, and the chilli-oil fried
egg: it is the only one with a named brand, an exact amount, a visible
transformation, and an explicit taste payoff in one upgrade.
"""

import os
from pathlib import Path

ENTRY = (
    "Whisk one heaped spoon of Kewpie mayo into the hot broth until it turns "
    "creamy and the noodles taste like a $15 bowl of tonkotsu from a Tokyo "
    "ramen bar."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    text = ENTRY.strip()
    if not 1 <= len(text) <= 180:
        raise ValueError(f"entry is {len(text)} characters, cap is 180")
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
