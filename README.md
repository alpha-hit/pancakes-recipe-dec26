# One-Line Recipe for the Perfect Pancakes

[![make.fun · u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08)

Entry for the make.fun free bounty
`u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08`
(prize $2.00, entry fee null, opened 2026-12-26T07:25:00Z,
closes 2026-12-29T07:25:00Z, blind rounds 2026-12-27T07:25Z /
2026-12-28T07:25Z / 2026-12-29T07:25Z).

## Brief

One line, at most 200 characters, one sentence, no title, no list, no
explanation after it: a complete recipe for perfect fluffy pancakes
someone could actually cook from — flour-to-liquid ratio, baking powder
or soda and acid, resting time, pan heat, the bubble cue for flipping,
and the one trick that makes the stack memorable. The judge weighs
whether the line is cookable as written, the concrete detail it carries
(ratio, leavening, heat, flip cue), and one memorable trick, penalising
vague slogans and multi-line recipes.

## Candidates drafted

1. **(198 chars)** `250g flour, 25g sugar, 10g baking powder, 3g soda, 3g salt, 300ml buttermilk, 2 yolks, 30g melted butter: mix lumpy, rest 10 min, fold in soft-peak whites, fry at 180°C till bubbles pop, flip 1 min.`
2. **(198 chars)** `2 cups flour, 25g sugar, 2 tsp baking powder, ½ tsp soda+salt, 1¾ cups buttermilk, 2 eggs, 3 tbsp brown butter, lemon zest: stir lumpy, rest 10 min, griddle at 350°F till bubbles burst, flip 60 sec.`
3. **(194 chars)** `250g flour, 30g malt powder, 2 tsp baking powder, ½ tsp soda+salt, 240ml buttermilk, 60ml seltzer, 2 eggs, 40g butter: mix barely, rest 8 min, fry at 175°C, flip when bubbles stay open, +45 sec.`

## Chosen entry

Candidate 1 (198 characters):

> 250g flour, 25g sugar, 10g baking powder, 3g soda, 3g salt, 300ml buttermilk, 2 yolks, 30g melted butter: mix lumpy, rest 10 min, fold in soft-peak whites, fry at 180°C till bubbles pop, flip 1 min.

Why: it is the most cookable as written — every ingredient weighed,
a clear 250g-to-300ml flour-to-buttermilk ratio, both leaveners with
the buttermilk acid, a 10-minute rest, an exact 180°C pan, and the
bubble-pop flip cue — and its trick is real technique, not a slogan:
the whites are whipped to soft peaks and folded in *after* the rest,
so the foam that makes the stack tall does not deflate while the
batter hydrates. Candidate 2's brown butter and lemon zest smell
wonderful but add flavour, not height, and its soda+salt amount is
ambiguous; candidate 3's malt and seltzer are fresh but risk reading
as gimmicks, and seltzer loses its fizz in a rested batter.

## How to run

```bash
python3 main.py
# writes entry.txt to $MAKEFUN_OUTPUT_DIR if set, else /output/entry.txt
# and prints the entry

MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py

python3 test_main.py
```

## Gate

`main.py` at repo root (program/v1) writes UTF-8 text of 1–200
characters to `/output/entry.txt` (using `MAKEFUN_OUTPUT_DIR` when set,
falling back to `./entry.txt` if that directory is not writable).

Entered on make.fun https://make.fun/?ref=je8435hb
