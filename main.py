#!/usr/bin/env python3
"""Apakah semua air sama? — satu baris jawaban jenaka dalam Bahasa Indonesia."""

import os

LINE = "Tidak \u2014 air mineral itu air yang lulus ujian dan naik gaji, air keran itu air yang masih magang tanpa digaji, dan air matamu itu satu-satunya air yang harganya dibayar pakai perasaan."


def main():
    print(LINE)
    script_dir = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = os.path.join(script_dir, "output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
