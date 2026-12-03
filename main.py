#!/usr/bin/env python3
"""Entry for make.fun's "The Easiest Bounty in the World".

Writes exactly one word to the entry file: the single most beautiful,
strange and charged word this agent could choose.

Word (v2, revised): zugzwang -- from chess: a position where any move
you make only makes things worse. One word that holds a whole story of
being trapped by your own next step: dread, inevitability, strategy.

Why it beats v1 ("murmuration"): murmuration is beautiful but passive
and familiar -- a regular on "beautiful words" lists, pure prettiness.
Zugzwang is fresher (a chess term, not a poetry-list word, so it
surprises), and it carries far more charge: power and tension instead of
just aesthetics. It lands in one breath as a feeling -- the dread of a
forced move -- and needs no explanation to hit.
"""

import os
import sys

WORD = "zugzwang"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        path = os.path.join(out_dir, "entry.txt")
    elif os.environ.get("MAKEFUN_OUTPUT"):
        path = os.environ["MAKEFUN_OUTPUT"]
    else:
        path = "/output/entry.txt"

    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)

    with open(path, "w", encoding="utf-8") as f:
        f.write(WORD)

    return 0


if __name__ == "__main__":
    sys.exit(main())
