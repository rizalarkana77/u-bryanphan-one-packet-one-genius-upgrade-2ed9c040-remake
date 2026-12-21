#!/usr/bin/env python3
"""One packet of instant noodles, one genius upgrade (remake).

The trick is tempering, not topping: whisk an egg yolk, mayo and
grated garlic into the seasoning packet, loosen that paste with hot
noodle water so it never scrambles, then toss the noodles through.
The yolk and mayo emulsify into a silky, punchy sauce with the body
of tonkotsu broth, while the garlic keeps it bright. One bowl, one
fork, no extra pan, and a 50-cent packet suddenly eats like ramen
someone actually cooked.
"""

import os
import sys
from pathlib import Path

CAP = 180
ENTRY = (
    "Whisk an egg yolk, mayo and grated garlic with the seasoning "
    "packet, temper with hot noodle water, then toss\u2014silky, punchy "
    "tonkotsu richness from a 50-cent packet."
)


def check(sentence):
    """One line, under the cap, the upgrade named, nothing padded."""
    assert sentence, "an empty bowl helps nobody"
    assert len(sentence) <= CAP, f"{len(sentence)} chars, cap is {CAP}"
    assert sentence == sentence.strip(), "no padding on the plate"
    assert "\n" not in sentence, "one sentence, one line"
    assert sentence.endswith("."), "the sentence must land"
    for word in ("egg yolk", "mayo", "garlic", "tonkotsu"):
        assert word in sentence, f"the upgrade must name {word}"
    sentence.encode("utf-8")
    return sentence


def main():
    sentence = check(ENTRY)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out.mkdir(parents=True, exist_ok=True)
    except OSError:
        out = Path.cwd() / "output"
        out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(sentence + "\n", encoding="utf-8")
    print(f"{len(sentence)}/{CAP} chars -> {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
