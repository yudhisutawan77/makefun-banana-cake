#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake.

Builds the complete bounty entry text (<= 1000 characters) and writes it
to the resolved output location. Python 3.13 standard library only, no
network access. The entry text is byte-identical on every run.
"""

import os
import sys
from pathlib import Path

POUND_GRAMS = 454


def _resolve_entry_path() -> Path:
    """ENTRY_OUT (file or dir) -> MAKEFUN_OUTPUT_DIR -> /output/entry.txt
    -> ./entry.txt as a last resort."""
    entry_out = os.environ.get("ENTRY_OUT", "").strip()
    if entry_out:
        candidate = Path(entry_out)
        if candidate.suffix or candidate.is_file():
            return candidate
        return candidate / "entry.txt"
    makefun_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if makefun_dir:
        return Path(makefun_dir) / "entry.txt"
    return Path("/output/entry.txt")


def _header_block() -> str:
    return (
        "ONE POUND BANANA CAKE\n"
        "Moist, tall, full of banana flavour.\n"
    )


def _ingredients_block() -> str:
    lines = [
        "INGREDIENTS",
        f"- 1 lb ({POUND_GRAMS} g) self-raising flour",
        f"- 1 lb ({POUND_GRAMS} g) unsalted butter, softened",
        f"- 1 lb ({POUND_GRAMS} g) caster sugar",
        f"- 1 lb ({POUND_GRAMS} g) eggs (about 8-9)",
        f"- 1 lb ({POUND_GRAMS} g) very ripe bananas, mashed",
        "- 1 tsp baking soda, 1 tsp vanilla, pinch of salt",
    ]
    return "\n".join(lines) + "\n"


def _method_block() -> str:
    steps = [
        "METHOD",
        "1. Heat oven to 170 C (325 F). Grease and line a 23 cm loaf tin.",
        "2. Cream butter and sugar 4 minutes until pale and fluffy.",
        "3. Beat in eggs one at a time, then vanilla and mashed banana.",
        "4. Fold in flour, baking soda and salt -- stop when no dry streaks remain.",
        "5. Bake 55-65 minutes until a skewer comes out clean. "
        "Cool 15 min in the tin, then on a rack.",
    ]
    return "\n".join(steps) + "\n"


def _variations_block() -> str:
    ideas = [
        "VARIATIONS",
        "- Chocolate chips + chopped walnuts folded in before baking.",
        "- Swap half the sugar for brown sugar and add 1 tsp cinnamon.",
    ]
    return "\n".join(ideas) + "\n"


def _anti_fail_block() -> str:
    tips = [
        "ANTI-FAIL TIPS",
        "1. Use bananas so ripe they are nearly black.",
        "2. Never over-mix once the flour is in, or the crumb turns tough and dry.",
        "3. Weigh on scales and check at 55 min; every oven runs hot or cold.",
    ]
    return "\n".join(tips) + "\n"


def build_entry_text() -> str:
    """Assemble the full entry. Kept deterministic: same bytes every run."""
    parts = [
        _header_block(),
        _ingredients_block(),
        _method_block(),
        _variations_block(),
        _anti_fail_block(),
    ]
    return "\n".join(part.rstrip("\n") for part in parts) + "\n"


def main(argv: list[str] | None = None) -> int:
    text = build_entry_text()
    if len(text) > 1000:
        print(f"entry too long: {len(text)} characters (limit 1000)", file=sys.stderr)
        return 1
    target = _resolve_entry_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} characters to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
