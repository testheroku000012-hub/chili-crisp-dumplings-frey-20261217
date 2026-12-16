"""Write the 2 AM three-ingredient snack recipe to /output/entry.txt.

Chili-crisp dumplings: frozen dumplings air-fried until the edges blister,
then tossed sizzling-hot with chili crisp and soy sauce. Exactly three
ingredients, one bowl, no pan.
"""

import os

ENTRY = (
    "Chili-Crisp Dumplings (3 ingredients): 8 frozen dumplings, 1 tablespoon chili crisp, "
    "1 teaspoon soy sauce. Air-fry the dumplings at 200°C for 8 hands-off minutes, until the edges blister and crisp. "
    "Tip them, still sizzling, into a bowl and toss with the chili crisp and soy sauce so the chili oil coats every skin. "
    "Juicy middles, crunchy edges, salty heat in every bite — one bowl, no pan, eaten straight from the counter."
)


def main() -> None:
    # Gate: entry.txt must be UTF-8 text of 1 to 600 characters.
    assert 1 <= len(ENTRY) <= 600, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
