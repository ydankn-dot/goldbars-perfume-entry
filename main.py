"""Madam Moiselle perfume, DIY inspired-by recipe.

Writes one short recipe to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Stdlib only, deterministic, no clock, no network, no randomness.
"""

import os

NOTES = [
    ("orange", 8),
    ("mandarin", 6),
    ("bergamot", 5),
    ("orange blossom", 4),
    ("Turkish rose", 5),
    ("jasmine", 4),
    ("ylang-ylang", 3),
    ("mimosa", 2),
    ("patchouli", 3),
    ("white musk", 2),
    ("vanilla", 2),
    ("vetiver", 2),
    ("tonka", 1),
    ("opoponax", 1),
]

TEXT = (
    "Madam Moiselle: 100ml alcohol + "
    + ", ".join(f"{name} {drops}" for name, drops in NOTES)
    + " drops. Macerate 4wk, shake, filter. "
    "Patch-test; don't ingest; no flame."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
