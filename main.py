# One Egg, One Legendary Breakfast — entry (Python 3.13, standard library only).
#
# The image is entry.png beside this file: one glossy sunny-side-up egg
# with a golden yolk nested in a crispy hash-brown nest, pan-fried
# mushrooms, blistered cherry tomatoes, toasted sourdough and fresh herbs
# on a rustic ceramic plate, warm morning light, gentle steam. Generated
# fresh for this entry, resized to 1024x683 JPEG (226,767 bytes).
# This program writes it to the output directory as entry.png in one
# byte-exact write, so every run produces exactly the same file.
# Gate: whole PNG or JPEG, at most 1 MiB, at most 1024x1024 pixels.
#
# Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
#   mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

import os
from pathlib import Path

SRC = Path(__file__).resolve().parent / "entry.png"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.png").write_bytes(SRC.read_bytes())


if __name__ == "__main__":
    main()
