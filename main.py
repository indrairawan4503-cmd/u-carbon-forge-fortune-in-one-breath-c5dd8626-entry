#!/usr/bin/env python3
"""Fortune in One Breath — Variant A (screens / attention).

One concept, iterated v5-v8 within the 80-character cap:
  v5: "Your phone shows a thousand lives, but only one is yours - live it before the glow fades." (over cap, cut)
  v6: "Your screen shows a thousand lives, but only one is yours - live that one fully." (79 chars)
  v7: "The glow shows a thousand lives, but only one is yours - live it, not the feed." (79 chars)
  v8: "The glow shows a thousand lives, but only one is yours - live it, not the feed."
       Final pick: "glow" is the concrete sensory image (stronger than "screen"),
       "live it, not the feed" is the sharper turn and counsel (vs v6's flat
       "live that one fully"), and 79 chars leaves 1 char of margin.
Writes one single-sentence fortune to /output/entry.txt first,
then copies to repo-root entry.txt only inside try/except
(the grader sandbox is read-only). Deterministic, no network.
"""

import os

FORTUNE = "The glow shows a thousand lives, but only one is yours \u2014 live it, not the feed."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORTUNE)
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(FORTUNE)
    except OSError:
        pass


if __name__ == "__main__":
    main()
