#!/usr/bin/env python3
"""One reusable AI image formula: same face, style and light.

The lock is threefold and written to be repeated exactly: a
named face with fixed landmarks, a named style with a fixed
palette, and a named light with a fixed direction. Slots for
scene, pose, wardrobe and camera change around the lock, and
a short checklist catches drift before an image is kept.
Stays inside the 1000-character gate.
"""

import os

LIMIT = 1000  # the competition gate, in characters
TEXT = """SAME-FACE FORMULA: paste the LOCK verbatim every time; change only the slots.
LOCK: "Mara Venn, 34, oval face, mole on left cheekbone, straight dark brows, hazel eyes, scar through right eyebrow, chin-length black bob, blunt fringe; matte editorial illustration, ink outlines, cream, rust and slate palette; soft window light from camera-left, warm rim light, 85mm look."
TEMPLATE: [LOCK] + [SCENE] + [POSE] + [WARDROBE: rust coat] + [CAMERA: eye-level medium shot]. Negative: different face, extra mole, changed hair, harsh flash, neon colours.
Work: [LOCK] in a rainy bookshop, shelving novels, rust coat, eye-level medium shot.
Rest: [LOCK] on a night train, chin on hand, rust coat beside her, eye-level medium shot.
Motion: [LOCK] crossing a windy harbour bridge, scarf flying, rust coat, eye-level medium shot.
CHECK: mole left? scar right brow? bob unchanged? light from camera-left? palette cream, rust, slate? Any no: regenerate; never edit the LOCK."""


def main():
    assert 1 <= len(TEXT) <= LIMIT, f"entry is {len(TEXT)} chars, gate is {LIMIT}"
    assert TEXT.strip(), "entry must not be only white space"
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(TEXT + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(TEXT + "\n")


if __name__ == "__main__":
    main()
