"""Write a short DIY perfume recipe entry to the output file."""

import os
from pathlib import Path

ENTRY = """The Two-Strip Coco Mademoiselle (inspired-by, one afternoon, 10 ml spray)

Needs: 10 ml spray bottle, pipette, 8 ml perfumer's alcohol (190-proof vodka works), coffee filter, 2 paper strips.

1. Base first: patchouli 6, white musk 8, vanilla 4, vetiver 2 drops. Swirl 10 seconds.
2. Heart: May rose 8, jasmine 6, lychee fragrance oil 4 drops. Swirl.
3. Top last: Sicilian orange 12, bergamot 8 drops. Add alcohol, cap, shake 30 seconds.

Gate: spray strip A now; rest 2 hours in the dark, spray strip B. Wear only if B opens citrus, turns rose-lychee, ends soft musk — A is the rough draft, B must tell the whole story. Too sharp: +2 vanilla. Soapy: +2 orange. Flat: +2 patchouli. Filter once, patch-test wrist, spray pulse points. No lab gear, no weeks of waiting."""


def output_path():
    """Return the entry.txt path from MAKEFUN_OUTPUT_DIR, or the default."""
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.txt")
    if target.endswith(".txt"):
        return Path(target)
    return Path(target) / "entry.txt"


def write_entry(text):
    """Write the entry text, creating parent directories if needed."""
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text + "\n", encoding="utf-8")
    return path


def main():
    assert len(ENTRY) <= 800, f"Entry is {len(ENTRY)} characters; limit is 800."
    path = write_entry(ENTRY)
    print(ENTRY)
    print(f"\n[{len(ENTRY)} characters -> {path}]")


if __name__ == "__main__":
    main()
