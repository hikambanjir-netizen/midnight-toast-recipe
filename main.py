"""Midnight Chilli-Honey Peanut Toast.

One slice of bread, three pantry staples, five minutes past midnight.
Writes the recipe to $MAKEFUN_OUTPUT_DIR/entry.txt (pure stdlib).
"""

import os

RECIPE = (
    "Midnight Chilli-Honey Peanut Toast\n"
    "\n"
    "Toast one thick slice of white bread until the edges turn golden and "
    "crisp. While it is still hot, spread on 1 tablespoon of crunchy peanut "
    "butter so it melts into every crumb. Drizzle 1 teaspoon of honey in "
    "slow ribbons, then scatter a pinch of chilli flakes over the top. "
    "Sweet, salty, with a slow warm hum on the last bite. Eat it standing "
    "up, over the sink, at midnight."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
