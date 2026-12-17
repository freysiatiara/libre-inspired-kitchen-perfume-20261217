"""Libre-inspired kitchen perfume recipe entry."""

RECIPE_LINES = (
    "Libre-Inspired Kitchen Perfume (30 g bottle)",
    "Original DIY interpretation, not the brand formula: lavender-citrus over white flowers and warm vanilla musk.",
    "Top: lavender oil 1.2 g, mandarin oil 0.8 g, petitgrain oil 0.4 g, blackcurrant accord 0.3 g.",
    "Heart: orange blossom absolute 1.0 g, jasmine absolute 0.6 g.",
    "Base: musk accord 0.7 g, vanilla absolute 0.5 g, cedar oil 0.3 g, ambergris accord (ambroxan) 0.2 g.",
    "Perfumer's alcohol: 24.0 g.",
    "Steps:",
    "1. Tare a clean 30 ml glass bottle on a 0.1 g scale; weigh in base, then heart, then top notes.",
    "2. Add alcohol, cap, swirl until clear.",
    "3. Macerate dark 2 weeks, shaking gently daily.",
    "4. Rest 2 days, decant, spray lightly.",
    "Safety: patch-test on inner elbow; wait 24 hours, stop if irritation occurs.",
)


import os


def main():
    text = "\n".join(RECIPE_LINES)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
