#!/usr/bin/env python3
"""Cerita Pendek Terbaik untuk Animasi AI (make.fun).

Writes one original Indonesian short story (<= 1000 characters) to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
Standard library only; no network, no secrets, no input files.
"""

import os
import sys

STORY = """Di ujung dermaga yang catnya mengelupas, Nenek Mina, 78 tahun, masih menjahit layar perahu setiap pagi, jarumnya menari di antara benang biru. Cucunya, Bayu, sembilan tahun, duduk di sampingnya, menggambar ikan di pasir dengan ranting kering.

Suatu sore, badai merobek layar terakhir mereka. Bayu menangis, menendang gambar ikannya hingga hancur. Nenek Mina tersenyum, mengambil segenggam pasir itu, dan meniupnya pelan ke arah laut.

Ikan-ikan pasir itu bergetar, melompat dari telapak tangannya, dan berenang membentuk layar baru dari sisik yang berkilau seperti kaca.

'Mereka ingat jalan pulang,' bisik Nenek Mina.

Malam itu, perahu mereka berlayar di bawah layar ikan yang bersinar, dan Bayu akhirnya mengerti: cerita yang digambar dengan cinta tidak pernah tenggelam."""

def main() -> int:
    text = STORY.strip()
    if not text:
        print("story is empty", file=sys.stderr)
        return 1
    if not 1 <= len(text) <= 1000:
        print(f"story length {len(text)} outside 1-1000 characters", file=sys.stderr)
        return 1
    # A complete short story, not a fragment: it must end on terminal
    # punctuation and carry more than one scene (paragraph).
    if text[-1] not in ".!?\"'\u2026":
        print("story does not end with terminal punctuation", file=sys.stderr)
        return 1
    paragraphs = [p for p in text.split("\n\n") if p.strip()]
    if len(paragraphs) < 2:
        print("story has fewer than 2 paragraphs", file=sys.stderr)
        return 1
    words = len(text.split())
    if words < 40:
        print(f"story has only {words} words, expected at least 40", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    with open(out_path, encoding="utf-8") as f:
        written = f.read()
    assert written.strip() == text, "round-trip mismatch"
    print(f"wrote {out_path}: {len(text)} characters, {words} words, "
          f"{len(paragraphs)} paragraphs")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
