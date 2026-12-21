#!/usr/bin/env python3
"""Write a short inspired-by kitchen perfumery recipe to /output/entry.txt."""

import os
import stat

RECIPE = """Good Girl-Inspired Kitchen Perfume (not the original)
Makes ~30g. Use cosmetic-grade oils/extracts, a 0.01g scale, glass bottle.
Base: perfumer's alcohol 24.00g (or fractionated coconut oil 24.00g for a roll-on).
Notes: almond 0.60g, coffee 0.90g, tuberose 1.20g, jasmine sambac 1.00g, tonka bean 0.80g, cacao 0.70g, vanilla 0.80g.
1) Add base to bottle. Stir in tonka, cacao, vanilla first, then coffee and almond, finally tuberose and jasmine sambac. Cap and shake 30 seconds.
2) Macerate 2-4 weeks in a cool dark place; shake gently daily in week 1, then every few days. Rest 48h, filter through a coffee filter if cloudy, rebottle.
3) Label name/date/ingredients. Patch-test a drop on inner elbow; wait 24h. Do not use if red, itchy or burning; wash off and stop.
Safety: external use only, do not ingest, keep from eyes, broken skin, children and pets; alcohol version is flammable-keep from flame/heat. Stop if irritation occurs. Inspired by public notes only."""


REQUIRED_NOTES = (
    "almond", "coffee", "tuberose", "jasmine sambac",
    "tonka bean", "cacao", "vanilla",
)


def validate(recipe: str) -> None:
    if not 1 <= len(recipe) <= 1000:
        raise ValueError(f"recipe must be 1-1000 chars, got {len(recipe)}")
    lowered = recipe.lower()
    missing = [n for n in REQUIRED_NOTES if n not in lowered]
    if missing:
        raise ValueError(f"recipe missing notes: {', '.join(missing)}")


def main() -> None:
    validate(RECIPE)
    # Prefer the harness path; fall back to a local output folder when
    # /output cannot be created or written (e.g. running on a laptop).
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        probe = os.path.join(out_dir, ".write-test")
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("ok")
        os.remove(probe)
    except OSError:
        out_dir = "./output"
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    # 0644 so the harness can always read the entry back.
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(RECIPE)
    print(f"\n[{len(RECIPE)} chars -> {path}]")


if __name__ == "__main__":
    main()
