#!/usr/bin/env python3
"""One Perfect Dish: Rendang Sapi (Padang slow-braised beef).

A small deterministic program whose output is one concrete Indonesian
recipe: the dish, its ingredients with amounts, and clear steps a home
cook can follow. No network, no randomness, no input files: the recipe
is embedded below, and the program writes it to entry.txt in the output
directory (MAKEFUN_OUTPUT_DIR, else /output).
"""

import os
from pathlib import Path

# The recipe. Kept as one plain-text constant so the output is identical
# on every run, on any machine.
RECIPE = """RENDANG SAPI — Padang Slow-Braised Beef

Beef simmered for hours in santan and rempah until dark, oily, and
impossibly fragrant. Serves 4; about 3 hours.

Ingredients: 1 kg beef chuck, cubed 4 cm; 1 L thick santan; 10 red
chillies; 8 shallots; 5 garlic cloves; 3 cm galangal, bruised;
2 lemongrass stalks, bruised; 3 kaffir lime leaves; 2 turmeric leaves,
knotted; 1 tbsp toasted coriander; 1 tsp cumin; 1 tsp turmeric;
1 tbsp palm sugar; salt.

Method: 1. Blend chillies, shallots, garlic, coriander, cumin and
turmeric to a paste. 2. Fry with galangal, lemongrass and the leaves
until fragrant and the oil separates, 8 minutes. 3. Add beef; stir
until it changes colour. 4. Pour in santan; bring to a gentle boil,
then turn the heat low. 5. Simmer 2.5-3 hours, stirring every
15 minutes, until the sauce reduces, the oil splits, and the beef is
dark and fork-tender. 6. Season with salt and palm sugar in the last
30 minutes. Rest 20 minutes; better the next day. Serve warm with
steamed rice.
"""


def output_dir() -> Path:
    """Where the grader collects the entry: MAKEFUN_OUTPUT_DIR, else /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    text = RECIPE.strip() + "\n"
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(text, encoding="utf-8")
    os.chmod(target, 0o644)
    print(f"wrote {target} ({len(text.strip())} characters)")


if __name__ == "__main__":
    main()
