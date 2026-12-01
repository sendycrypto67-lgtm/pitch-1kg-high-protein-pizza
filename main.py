"""Pitch the 1 kg High-Protein Pizza.

Writes one short pitch to /output/entry.txt (gate: 1-600 UTF-8 chars).
The pitch names exact ingredients and amounts that add up to about a kilo
and about 130 g of protein, all shop-bought, baked in a home oven.
Protein math: yoghurt ~25 g + flour ~20 g + mozzarella ~27 g +
chicken ~46 g + cottage cheese ~11 g = ~130 g; ingredients weigh 970 g.
"""

import os

PITCH = (
    "A whole kilo of pizza, 130 g of protein, zero compromise. "
    "The base is 250 g Greek yoghurt kneaded with 200 g self-raising flour, "
    "no yeast, no waiting, it rolls out in five minutes. "
    "Spread 120 g passata, then 150 g light mozzarella, "
    "150 g shredded chicken breast and 100 g cottage cheese dollops. "
    "Bake 12 minutes at 240\u00b0C until the crust blisters and the cheese "
    "bubbles brown at the edges. "
    "It eats like a proper Friday-night pizza, crisp base, salty cheese, "
    "juicy chicken, except one kilo carries more protein than most people "
    "eat in a day. Shop-bought everything, one tray, tonight."
)


def main() -> None:
    text = PITCH.strip()
    if not 1 <= len(text.encode("utf-8")) <= 600:
        raise SystemExit(f"pitch is {len(text.encode('utf-8'))} bytes, gate is 1-600")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
