"""Kitchen perfumery entry: an inspired-by Black Opium recipe.

Candidate selection: I drafted ten variants (10g/15g/30g/40g batches,
15-20% concentrate, coffee-led vs vanilla-led vs flower-led ratios,
essential-oil-only vs absolutes, oil-carrier vs ethanol, 14-day vs
28-day maceration). I picked the 30.0g, 18% extrait in ethanol because
every one of the eight public notes weighs at least 0.3g (readable on a
0.1g kitchen scale), coffee and vanilla lead as in the original, the
white flowers sit in the heart, pear and pink pepper open, and
patchouli and cedar carry the drydown. The 2.0g alcohol reserve makes
the Fixes section possible without breaking the 30.0g total, and the
safety cap is computed (30g x 20% = 6.0g max oil, 5.4g used) rather
than asserted. Anecdote and meta-commentary were cut so the whole
1000-character budget is usable recipe.
"""

import os
import sys

ENTRY = """Midnight Espresso Bloom - 18% extrait, 30.0g (inspired-by Black Opium)
Weigh 0.1g steps into amber glass, base>heart>top: vanilla absolute 1.2g, patchouli oil 0.5g, cedarwood oil 0.4g; coffee absolute 1.0g, jasmine absolute 0.8g, orange blossom absolute 0.7g; pear accord 0.5g, pink pepper oil 0.3g. Open pear/pepper, heart coffee/vanilla/white flowers, dry patchouli/cedar.
Stir in 22.6g perfumer's alcohol (96% ethanol) in 3 pours; reserve 2.0g top-up. Seal, shake 30s.
Macerate dark, 18-22C/64-72F, 28 days; shake daily week 1, then weekly. Coffee-filter, top up reserve to 30.0g, spray-bottle, cure 7 days.
Safety: 18% cap (30g x 20% max = 6.0g oil; 5.4g used, 0.6g headroom). Check supplier IFRA Cat.4 sheet: max g = limit% x 30g, never exceed. Patch-test 1 drop inner elbow, wait 24h; stop if red/itchy. Off eyes/broken skin, away from flame; label date+ingredients.
Fixes: harsh coffee +0.2g vanilla, use 1.8g reserve, rest 5 days. Too sweet: +0.1g pink pepper, +0.1g cedar, 1.8g reserve."""

REQUIRED = (
    "coffee", "vanilla", "jasmine", "orange blossom", "pear",
    "pink pepper", "patchouli", "cedar", "Patch-test", "Fixes:",
)


def validate(text):
    """Gate guard: 1-1000 characters, not blank, all eight public
    notes plus patch-test and Fixes present. Exits 1 on violation."""
    if not text.strip() or not 1 <= len(text) <= 1000:
        sys.exit(1)
    lowered = text.lower()
    if any(term.lower() not in lowered for term in REQUIRED):
        sys.exit(1)
    return text


def main():
    text = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
