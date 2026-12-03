"""Smoky Miso-Brown Butter Fried Rice.

Writes one complete fried rice recipe as UTF-8 text to
$MAKEFUN_OUTPUT_DIR/entry.txt (the grader's /output/entry.txt).
Python 3.13 standard library only; deterministic output.
"""

import os

RECIPE = """Smoky Miso-Brown Butter Fried Rice

Sauce: 1 tbsp soy, 1 tsp dark soy, 1 tbsp mirin, 1 tsp miso, 1 tsp sesame oil, 1/2 tsp sugar.
Protein: 100 g lap cheong, diced.
Vegetables: 80 g peas, 60 g carrot, 3 spring onions.
Egg: 2 eggs, beaten, pinch of salt.
Aromatics: 3 garlic cloves, 1 tbsp ginger, 1 chilli.

1. Brown 25 g butter in a wok on high, 1 min. Fry lap cheong 2 min.
2. Add garlic, ginger, chilli; fry 30 sec.
3. Push aside; scramble eggs 45 sec, chop and mix in.
4. Add 400 g cold day-old rice. Press flat, leave 2 min for a smoky crust, toss.
5. Drizzle sauce round the hot wok edge, not on the rice; toss 1 min. Add peas, carrot; cook 2 min. Add spring onions.

Variations: (1) Prawn and lime - 120 g prawns instead of lap cheong, lime juice to finish. (2) Vegetarian - smoked tofu and mushrooms, extra miso.
Tips: (1) Cold day-old rice only - warm rice clumps. (2) Never crowd the wok; fry in batches so grains toast, not steam. (3) Sauce on the hot edge caramelises, never sogs rice.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
