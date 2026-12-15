"""Pear and Orange Blossom Glow: a brighter 30 g first blend.

An original inspired-by recipe from La Vie Est Belle's public notes,
built for a beginner who wants the fruity-floral opening to shine. The
batch is a generous 30 g so no ingredient falls below 0.3 g, and the
alcohol goes in two halves so the heavy base oils dissolve before the
bright top notes ever touch the bottle.
"""

import os
from pathlib import Path

LINES = [
    "Pear & Orange Blossom Glow - an original inspired-by La Vie Est "
    "Belle blend from its public notes, 30g.",
    "Weigh (fragrance oils/accords): blackcurrant 0.9g, pear 0.9g; "
    "iris 0.6g, jasmine 0.9g, orange blossom 0.6g; praline 0.6g, "
    "vanilla 0.6g, patchouli 0.3g, tonka bean 0.6g; perfumer's "
    "alcohol 24.0g. Total 30.0g.",
    "Method: put half the alcohol in an amber spray bottle on a 0.1g "
    "scale. Add patchouli, tonka, praline and vanilla; swirl 1 minute. "
    "Add iris, jasmine and orange blossom, then blackcurrant and pear "
    "last so the bright top stays fresh. Add the remaining alcohol, "
    "cap and shake well.",
    "Macerate 3 weeks in the dark, shaking every other day; test on "
    "paper weekly, never from the bottle.",
    "Patch test first: one spray on the inner wrist, wait 24 hours, "
    "and skip it if your skin reacts.",
]

AMOUNTS = {
    "blackcurrant": 0.9, "pear": 0.9, "iris": 0.6, "jasmine": 0.9,
    "orange blossom": 0.6, "praline": 0.6, "vanilla": 0.6,
    "patchouli": 0.3, "tonka bean": 0.6, "alcohol": 24.0,
}


def build_entry():
    text = "\n".join(LINES)
    total = round(sum(AMOUNTS.values()), 1)
    assert total == 30.0, f"amounts sum to {total}g, not 30.0g"
    assert min(AMOUNTS.values()) >= 0.3, "an amount is too small to weigh"
    assert 1 <= len(text) <= 800, f"entry is {len(text)} characters"
    for note in AMOUNTS:
        if note != "alcohol":
            assert note in text.lower(), f"missing note: {note}"
    assert text.rstrip().lower().startswith("pear")
    assert "patch test" in LINES[-1].lower()
    return text


def main():
    entry = build_entry()
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(entry + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
