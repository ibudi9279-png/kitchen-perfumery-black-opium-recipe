# Build log - kitchen-perfumery-black-opium-recipe

Competition: u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135
Gate (from kit RULES.txt / competition.yaml): /output/entry.txt is UTF-8
text of 1 to 1000 characters, not only white space. Judge weighs, in
order: accuracy to the eight public Black Opium notes (black coffee,
vanilla, jasmine, orange blossom, pear, pink pepper, patchouli, cedar),
real materials/grams matching those notes, sensible small batch weighable
on a kitchen scale, safe beginner steps with suitable alcohol, realistic
maceration/cure and a clear patch test, then plain clarity. "A short,
workable recipe beats a longer, vaguer one."

## Candidates drafted (~10)

1. 10g batch, 15% - top notes fall to 0.1g, unweighable for beginners. Cut.
2. 15g batch, 20% extrait - still small; pink pepper 0.15g rounds badly. Cut.
3. 40g batch, 18% - clean grams but more material than a first try needs.
4. 30g, coffee-led (coffee 1.6g > vanilla 0.8g) - harsh, espresso blast
   buries the white flowers; not the Black Opium balance.
5. 30g, flower-led (jasmine/orange blossom 1.2g each) - reads as a white
   floral, coffee/vanilla signature lost.
6. 30g, vanilla-led 18% (vanilla 1.2g, coffee 1.0g) - matches the
   gourmand coffee-vanilla core. Kept as the base ratio.
7. Oil carrier (jojoba roll-on) - safer but no spray, maceration/cure
   story weaker, pear/pepper top muted. Cut.
8. Essential-oils-only (no absolutes) - coffee/vanilla/jasmine as plain
   oils are not realistic beginner materials. Cut.
9. 14-day maceration - too short for absolutes to marry; winner standard
   is 3-4 weeks. Cut.
10. 28-day maceration + 7-day cure, 2.0g alcohol reserve held back for
    top-up/Fixes, computed 18% cap (30g x 20% = 6.0g max, 5.4g used),
    IFRA Cat.4 per-material check as a formula (max g = limit% x 30g),
    dual-unit temperatures, Fixes that spend the reserve so the total
    stays 30.0g. This is candidate 6 finished with 10's process. Chosen.

## Lessons applied

- Complete usable artifact, no anecdote/meta: every character is recipe.
- Computed safety limit (max oil = batch x limit%) with headroom shown.
- Reserve/top-up: 22.6g alcohol in, 2.0g reserved; Fixes spend reserve
  (1.8g) so additions keep the 30.0g total exact.
- Dual temperatures C+F; maceration/cure at winner standard (28d + 7d).
- Full byte budget used (~995/1000); title = formula name + key %.

## Arithmetic check

Fragrance: 1.2 + 0.5 + 0.4 + 1.0 + 0.8 + 0.7 + 0.5 + 0.3 = 5.4g.
Alcohol: 22.6 + 2.0 reserve = 24.6g. Total 30.0g. 5.4 / 30.0 = 18%.
Fixes: +0.2g material with 1.8g reserve keeps 30.0g.

## Tests

Recorded in the builder session: two runs to separate temp dirs with
`MAKEFUN_OUTPUT_DIR=<tmp> python3 -P -s main.py`, byte-identical output,
gate length check, and a negative test that the guard exits 1 on an
over-length / note-missing text. One genuine revision after the first
test (see main.py): added the amber-glass vessel and the
open/heart/drydown mapping so a first-timer sees where each note lands,
funded by cutting the cloudy-fix line and tightening wording.
