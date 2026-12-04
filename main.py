"""Fridge Raid Breakfast entry writer.

Writes a single 10-minute, high-protein student breakfast recipe
to /output/entry.txt (override with the OUTPUT environment variable
or the first command-line argument).
"""

import os
import sys
from pathlib import Path

DEFAULT_OUTPUT = "/output/entry.txt"

RECIPE = """Crispy Soy-Egg Oat Pancake, Cool Yogurt Top
Serves 1 | 9 minutes | one pan
Ingredients:
40g rolled oats
2 eggs
80g Greek yogurt (40g for batter, 40g to top)
50g frozen peas and sweetcorn
20g grated cheddar
1 tsp soy sauce, 1/2 tsp smoked paprika, pinch of chilli flakes and black pepper
1 tsp oil
1 spring onion, sliced
Steps:
1. Whisk eggs, 40g yogurt, soy sauce and spices. Stir in oats, frozen veg and half the onion; rest 1 minute.
2. Heat oil in a pan on medium. Add the mix, flatten to 1cm and cook 3 minutes until the base is crisp and golden.
3. Flip, scatter on cheddar and cook 2 minutes until just set and the cheese melts.
4. Top with the remaining yogurt, onion and a pinch more chilli. Eat hot: crisp base, soft centre, cool tangy top.
Protein: about 33g per serving (eggs 12g + yogurt 8g + cheddar 5g + oats 5g + veg 3g)"""


def resolve_output_path() -> Path:
    if len(sys.argv) > 1 and sys.argv[1].strip():
        return Path(sys.argv[1])
    override = os.environ.get("OUTPUT", "").strip()
    if override:
        return Path(override)
    return Path(DEFAULT_OUTPUT)


def check_recipe(text: str) -> None:
    """Guard the bounty gate: UTF-8 text, 1-1000 chars, not blank."""
    encoded = text.encode("utf-8")
    decoded = encoded.decode("utf-8")
    assert decoded == text, "recipe must round-trip as UTF-8"
    assert 1 <= len(text) <= 1000, f"recipe is {len(text)} chars, need 1-1000"
    assert text.strip(), "recipe must not be whitespace only"
    for marker in ("Ingredients:", "Steps:", "Protein:"):
        assert marker in text, f"recipe is missing {marker!r}"


def main() -> None:
    check_recipe(RECIPE)
    target = resolve_output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(RECIPE, encoding="utf-8")
    print(f"Wrote {len(RECIPE)} characters to {target}")


if __name__ == "__main__":
    main()
