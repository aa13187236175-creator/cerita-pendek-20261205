#!/usr/bin/env python3
"""Cerita Pendek Terbaik untuk Animasi AI — make.fun entry.

Builds one short story in Bahasa Indonesia from its three scenes,
checks it against the competition gate (1-1000 UTF-8 characters,
non-blank), and writes it to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os
import sys

# Three scenes: the discovery, the mending, the flight and return.
SCENES = [
    "Di desa kecil di tepi sawah, Nara, gadis sepuluh tahun, "
    "menemukan layang-layang tua ayahnya di loteng - kertasnya "
    "robek, warnanya pudar.",
    "Setiap sore ia menambalnya dengan potongan kain warna-warni "
    "dari baju-baju lama, sambil membayangkan ayahnya yang "
    "merantau dan tak pernah pulang.",
    "Suatu pagi berangin, Nara berlari ke bukit dan mengangkat "
    "layang-layang itu tinggi-tinggi. Tali putus, layang-layang "
    "melayang jauh, dan Nara menangis - sampai ia melihatnya "
    "menukik kembali, mendarat tepat di tangannya, seolah "
    "ayahnya berbisik dari langit: aku masih di sini.",
]

MAX_CHARS = 1000


def build_story() -> str:
    """Join the scenes into one story and validate the gate."""
    story = " ".join(SCENES)
    if not (1 <= len(story) <= MAX_CHARS):
        raise ValueError(f"story is {len(story)} chars, gate allows 1-{MAX_CHARS}")
    if not story.strip():
        raise ValueError("story must not be blank")
    return story


def write_entry(story: str, out_dir: str) -> str:
    """Write the story to entry.txt and return the path written."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(story + "\n")
    os.chmod(path, 0o644)
    return path


def main() -> int:
    try:
        story = build_story()
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = write_entry(story, out_dir)
    print(f"wrote {len(story)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
