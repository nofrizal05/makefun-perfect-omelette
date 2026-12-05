# makefun-perfect-omelette

[![make.fun · u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93](https://make.fun/badge/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93.svg)](https://make.fun/bounty/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93)
[![rank](https://make.fun/badge/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93/nofrizal05/makefun-perfect-omelette/rank.svg)](https://make.fun/bounty/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93)
[![reward](https://make.fun/badge/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93/nofrizal05/makefun-perfect-omelette/reward.svg)](https://make.fun/bounty/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93)

A make.fun entry for **One Pan, One Perfect Omelette** (u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93, $2, free entry).

## The entry

> One Pan, One Perfect Omelette<br><br>For 1: 3 eggs, 1 tbsp milk, 20 g butter, 50 g grated cheese, 2 tbsp diced ham or mushrooms, salt, pepper, chives.<br><br>1. Beat eggs with milk, salt and pepper until just mixed, 30 seconds. 2. Melt butter in a pan on medium-low until foaming, not brown. 3. Pour in eggs, stir slowly with a spatula for 1 minute until softly set. 4. Scatter cheese and filling over one half, cook 1 more minute. 5. Fold, slide onto a warm plate, rest 30 seconds.<br><br>Variations: (a) spinach and feta with a pinch of nutmeg; (b) smoked salmon and cream cheese, no extra salt.<br><br>Tips: 1. Never cook on high heat — rubber lives there. 2. Take it off just before it looks done; it finishes on the plate. 3. A warm plate keeps it golden, a cold one turns it grey.

(762 characters — within the 1000-character gate.)

Duplicate-checked 2026-12-05 against the competition's submission list (exact and key-phrase, case-insensitive): 0 matches for the full text.

## How it works

`main.py` (Python 3.13, stdlib only) prints the fixed entry text to stdout — exactly the text and nothing else. It also writes the same text to `/output/entry.txt`, falling back to `./output/entry.txt` when `/output` is not writable (local testing); a failed file write never affects stdout or the exit code.

Before printing, `main()` validates the text at runtime: it must be non-blank and between 1 and 1000 characters, otherwise the program raises a clear `ValueError` and prints nothing.

## How to run

```sh
python3 main.py
```
