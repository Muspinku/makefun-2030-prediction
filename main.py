"""Write one wholesome, believable 2030 prediction (at most 160 characters).

Beats: one sigh at an empty shelf, a fridge that over-orders by sixteen,
a quiet food-bank donation to cover the excess, and Mom judging both
the owner and the appliance. Specific numbers, a warm deed, and a
family punchline in a single tight line.
"""

import os

ENTRY = (
    "In 2030, I'll sigh at one empty yogurt shelf; my fridge will order "
    "17 more, then quietly send 16 to a food bank before Mom judges us both."
)


def main():
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert ENTRY.strip() == ENTRY and "\n" not in ENTRY
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
