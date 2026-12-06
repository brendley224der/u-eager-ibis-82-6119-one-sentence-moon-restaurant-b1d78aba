#!/usr/bin/env python3
"""One-Sentence Moon Restaurant Review — make.fun entry program.

Pure standard library. Writes the single review sentence to
/output/entry.txt (overridable with the OUTPUT_DIR env var for local runs).

The sentence (239 characters, one sentence, one breath):

    Come for the Earthrise, skip the food: the regolith risotto tastes
    like a vacuum-sealed parking lot, the waiter drifted off mid-order
    and never returned, and the $12,000 bill for recycled water feels
    fair — no table on Earth has this view.

Revision history (drafted, then genuinely revised before submitting):
  v1 (279 chars — over the 240-char gate):
      "The regolith risotto arrives grey, gritty, and genuinely lunar,
      the service is slow because the waiter keeps drifting away, and
      the bill — $12,000 for a glass of recycled water — still can't
      ruin the best table in the solar system, so go, but bring your
      own salt and a spacesuit."
      Problem: too long, three loosely joined clauses, no clear verdict.
  v2 (239 chars — final):
      Opens with the verdict ("Come for the Earthrise, skip the food"),
      keeps one fresh comic idea (the waiter drifting off in low
      gravity), a concrete dish, the absurd bill, and closes on the
      recommendation — the view, not the food.
"""

import os

SENTENCE = (
    "Come for the Earthrise, skip the food: the regolith risotto tastes "
    "like a vacuum-sealed parking lot, the waiter drifted off mid-order "
    "and never returned, and the $12,000 bill for recycled water feels "
    "fair \u2014 no table on Earth has this view."
)


def main() -> None:
    text = SENTENCE.strip()
    if not 1 <= len(text) <= 240:
        raise SystemExit("sentence is %d characters, must be 1-240" % len(text))
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
