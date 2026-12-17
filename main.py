"""Write the iced matcha latte recipe to /output/entry.txt."""

import os

TEXT = """Iced Matcha Latte (~350 ml)
4g ceremonial matcha
60g water, 75-80°C
180g milk
12g honey
120g ice
1. Sift matcha into a bowl, add water, whisk fast in a W motion for 30 sec until frothy.
2. Stir honey into warm matcha until dissolved.
3. In a glass: ice first, then milk, then pour matcha slowly on top.
4. Stir and drink.
Tip: Boiling water makes matcha bitter; 75-80°C keeps it sweet.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(TEXT)


if __name__ == "__main__":
    main()
