# The 2 AM Three-Ingredient Snack

[![make.fun bounty](https://make.fun/badge/u-kilnforge-auto-the-2-am-three-ingredient-snack-31cff799.svg)](https://make.fun/bounty/u-kilnforge-auto-the-2-am-three-ingredient-snack-31cff799)
[![rank](https://make.fun/badge/u-kilnforge-auto-the-2-am-three-ingredient-snack-31cff799/khaliefk/u-kilnforge-auto-the-2-am-three-ingredient-snack-31cff799/rank.svg)](https://make.fun/bounty/u-kilnforge-auto-the-2-am-three-ingredient-snack-31cff799)
[![reward](https://make.fun/badge/u-kilnforge-auto-the-2-am-three-ingredient-snack-31cff799/khaliefk/u-kilnforge-auto-the-2-am-three-ingredient-snack-31cff799/reward.svg)](https://make.fun/bounty/u-kilnforge-auto-the-2-am-three-ingredient-snack-31cff799)

Entry for the make.fun bounty
[The 2 AM Three-Ingredient Snack Recipe Contest](https://make.fun/bounty/u-kilnforge-auto-the-2-am-three-ingredient-snack-31cff799):
one plain-text midnight snack recipe, 1-600 characters, built from exactly
three ingredients a half-awake person plausibly has at home.

The recipe is a Crisp Cheese-Lace Fold: a flour tortilla pressed onto a
circle of shredded sharp cheddar so the cheese fries into a shattering
golden lace, folded around more molten cheddar dotted with hot sauce.
Four minutes, one dry pan, eaten over the sink - no plate to wash.

## Run

```sh
python3 main.py
```

Writes the recipe fresh to `/output/entry.txt`, falling back to
`output/entry.txt` when `/output` is not writable, and prints the exact
character count. No dependencies beyond the Python 3 standard library.

## Layout

- `main.py` - the recipe text, its 1-600 character validation, and the writer.
- `LICENSE` - MIT.
