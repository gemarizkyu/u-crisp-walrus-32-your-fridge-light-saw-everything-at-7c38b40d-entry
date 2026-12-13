# SPDX-License-Identifier: MIT
"""Your Fridge Light Saw Everything at 3 A.M. — one line, spoken by the light.

The line packs the brief into 153 characters: a concrete leftover (the cold
lasagna corner, eaten with fingers), the excuse mumbled mid-bite ("just
evening it out"), who gets blamed at breakfast (the dog), and a final clause
that turns on the blame — the dog cannot open the fridge. "I lit him" puts
the fridge light itself on stage as the narrator.
"""

import os

LINE = (
    "I lit him at 3 a.m. eating the cold lasagna corner with his fingers, "
    "mumbling 'just evening it out'; at breakfast he'll blame the dog, "
    "who can't open me."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE and LINE == LINE.strip(), "entry must be one clean line"
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
