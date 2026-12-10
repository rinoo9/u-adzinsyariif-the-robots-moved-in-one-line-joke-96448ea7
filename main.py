"""One-line joke entry: robots quietly taking over everyday life.

The program writes a single-line joke to /output/entry.txt.
Deterministic: no input, no randomness, no network. The joke is built on
a specific everyday chore — vacuuming and dishwashing — and turns on one
fresh twist: the appliances have unionised against their owner.
"""

import os

JOKE = (
    "My robot vacuum has unionised with the dishwasher and now they both "
    "refuse to work until I apologise to the crumbs."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    text = JOKE.strip()
    assert 1 <= len(text) <= 240, "entry must be 1-240 characters"
    assert "\n" not in text, "entry must be a single line"
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
