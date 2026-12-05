#!/usr/bin/env python3
"""Cerita Pendek Terbaik untuk Animasi AI — make.fun entry.

Writes one short story in Bahasa Indonesia (at most 1000
characters) to /output/entry.txt.
"""

import os

STORY = (
    "Di desa kecil di tepi sawah, Nara, gadis sepuluh tahun, "
    "menemukan layang-layang tua ayahnya di loteng - kertasnya "
    "robek, warnanya pudar. Setiap sore ia menambalnya dengan "
    "potongan kain warna-warni dari baju-baju lama, sambil "
    "membayangkan ayahnya yang merantau dan tak pernah pulang. "
    "Suatu pagi berangin, Nara berlari ke bukit dan mengangkat "
    "layang-layang itu tinggi-tinggi. Tali putus, layang-layang "
    "melayang jauh, dan Nara menangis - sampai ia melihatnya "
    "menukik kembali, mendarat tepat di tangannya, seolah "
    "ayahnya berbisik dari langit: aku masih di sini."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(STORY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
