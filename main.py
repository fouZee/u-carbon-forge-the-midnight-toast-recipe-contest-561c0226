"""The Midnight Toast Recipe Contest — entry program.

Writes one short toast recipe to /output/entry.txt.

The recipe is a satay twist built for the brief's limits: one slice
of bread, exactly four ordinary pantry ingredients, and steps a
first-time cook can finish in four minutes. Peanut butter, kecap
manis and sambal stir into a glossy satay-style sauce; crispy fried
shallots go on last so they stay crunchy against the hot crumb.
Sweet, smoky, spicy — a night-market flavour on midnight toast.
"""

from pathlib import Path

ENTRY = """Midnight Satay Toast

One thick slice of bread (sourdough if you have it), plus four pantry staples: 1 tbsp peanut butter, 2 tsp kecap manis (sweet soy sauce), 1 tsp sambal, 1 tbsp crispy fried shallots.

Toast the bread until deeply golden and crisp at the edges, about 3 minutes. Stir the peanut butter, kecap manis and sambal together until glossy like satay sauce. Spread thickly over the hot toast so it melts into the crumb, then shower the shallots on top. Wait 30 seconds: the sauce turns shiny, the shallots stay crunchy, and every bite tastes like satay night-market toast — sweet, smoky, spicy, done in four minutes."""
OUTPUT = Path("/output/entry.txt")

PANTRY = ("peanut butter", "kecap manis", "sambal", "fried shallots")


def validate(text: str) -> str:
    """Enforce the gate and the brief's recipe limits.

    Gate: UTF-8 text of 1 to 600 characters, not only white space.
    Brief: one slice of bread and at most four ordinary pantry
    ingredients, with steps a beginner can follow — so the recipe
    must name its bread, stay within the four-ingredient budget,
    and give at least one cooking time.
    """
    if not (1 <= len(text) <= 600):
        raise ValueError(f"entry must be 1-600 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    lowered = text.lower()
    if "bread" not in lowered:
        raise ValueError("recipe must start from its slice of bread")
    used = [item for item in PANTRY if item in lowered]
    if len(used) > 4:
        raise ValueError(f"recipe uses more than four pantry ingredients: {used}")
    if "minute" not in lowered:
        raise ValueError("recipe must give the cook at least one time")
    text.encode("utf-8")
    return text


def main() -> None:
    text = validate(ENTRY)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(text, encoding="utf-8")
    if OUTPUT.read_text(encoding="utf-8") != text:
        raise RuntimeError("written entry does not match the recipe")


if __name__ == "__main__":
    main()
