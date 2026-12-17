#!/usr/bin/env python3
"""Brewed to Perfection: A Sleepy Owl Barista's First Latte Art.

Brief: one picture of a tiny, sleepy owl barista in a cozy
morning cafe apron, one eye half-shut and feathers slightly
ruffled, pouring steamed milk into a ceramic mug to reveal a
hilariously crooked heart.
entry.jpg was generated whole with Nano Banana 3 on 2026-12-17
and viewed before entry: one eye shut, green apron, milk pouring
into an oversized mug with a lopsided heart, no text in frame.
Hand-written wrapper 2026-12-17.
"""
import os
import shutil
from pathlib import Path


def main():
    picture = Path(__file__).resolve().parent / "entry.jpg"
    data = picture.read_bytes()
    assert data[:2] == b"\xff\xd8", "real JPEG"
    assert len(data) > 100000, "full picture, no thumbnail"
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(picture, out / "entry.jpg")
    print("one eye open, heart crooked, coffee hot; %d bytes" % len(data))


if __name__ == "__main__":
    main()
