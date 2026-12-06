# One-Sentence Moon Restaurant Review

make.fun bounty entry: a program that writes a single-sentence restaurant
review of the Moon, as if the diner had just eaten there.

## The sentence

> Come for the Earthrise, skip the food: the regolith risotto tastes like a
> vacuum-sealed parking lot, the waiter drifted off mid-order and never
> returned, and the $12,000 bill for recycled water feels fair — no table
> on Earth has this view.

239 characters, one sentence: a verdict, a complaint (the food, the
vanished waiter), a recommendation (book the window, skip the food), the
atmosphere (the Earthrise), and the bill.

## Run

```sh
python3 main.py            # writes /output/entry.txt
OUTPUT_DIR=./out python3 main.py   # local run
```

Pure Python standard library, no dependencies. Deterministic: the same
sentence on every run.
