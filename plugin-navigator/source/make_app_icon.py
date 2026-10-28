#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Генератор значка Plugin Navigator (3.2.1).

Стиль приложения: тёмно-синяя палитра (--bg #0c111b, панели #172235),
акценты --blue #5b8cff → --cyan #32c6d4, скруглённые углы. Значок —
«ручка регулятора» (knob) с градиентным кольцом и индикатором.

Выход:
  Plugin_Navigator_Windows_Source/resources/icons/appIcon.png  (256, для окна)
  Plugin_Navigator_Windows_Source/resources/icons/appIcon.ico  (EXE)
  /tmp/pn_icon/appIcon_512.png                                 (мастер)
"""
import math
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent
WIN = ROOT / "Plugin_Navigator_Windows_Source"
OUT = WIN / "resources" / "icons"

BLUE = (91, 140, 255)     # --blue
CYAN = (50, 198, 212)     # --cyan
BG_TOP = (24, 36, 60)
BG_BOT = (12, 17, 27)     # --bg
LINE = (44, 61, 92)
MUTED = (157, 173, 195)   # --muted
FACE_HI = (28, 41, 66)
FACE_LO = (18, 28, 46)


def lerp(c1, c2, t):
    return tuple(round(a + (b - a) * t) for a, b in zip(c1, c2))


def pt(cx, cy, r, a_deg):
    a = math.radians(a_deg)
    return (cx + r * math.cos(a), cy + r * math.sin(a))


def render(size=1024, ticks=True, ring=54, ind_w=48):
    """Штамп кругов вместо дуг/линий: нет капризных кап и направлений."""
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    grad = Image.new("RGBA", (size, size))
    gd = ImageDraw.Draw(grad)
    for y in range(size):
        gd.line([(0, y), (size, y)], fill=lerp(BG_TOP, BG_BOT, y / size))
    mask = Image.new("L", (size, size), 0)
    md = ImageDraw.Draw(mask)
    inset = round(size * 20 / 1024)
    radius = round(size * 230 / 1024)
    md.rounded_rectangle([inset, inset, size - inset, size - inset], radius=radius, fill=255)
    img.paste(grad, (0, 0), mask)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([inset, inset, size - inset, size - inset], radius=radius,
                        outline=LINE, width=max(2, round(size * 12 / 1024)))

    k = size / 1024
    cx, cy = size / 2, size / 2 + 26 * k
    R, T = 312 * k, ring * k

    if ticks:
        for i in range(11):
            a = 135 + i * 27
            for r in range(round(388 * k), round(426 * k), max(2, round(4 * k))):
                x, y = pt(cx, cy, r, a)
                rr = 7 * k
                d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=MUTED + (215,))

    n = 560
    for i in range(n + 1):
        t = i / n
        x, y = pt(cx, cy, R, 135 + t * 270)
        rr = T / 2
        d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=lerp(BLUE, CYAN, t))

    rf = R - T / 2 - 12 * k
    for r in range(int(rf), 0, -1):
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=lerp(FACE_LO, FACE_HI, 1 - r / rf))
    d.ellipse([cx - rf, cy - rf, cx + rf, cy + rf], outline=LINE, width=max(1, round(6 * k)))

    iw = ind_w * k / 2
    for r in range(round(118 * k), round(250 * k), max(2, round(4 * k))):
        x, y = pt(cx, cy, r, 207)
        d.ellipse([x - iw, y - iw, x + iw, y + iw], fill=CYAN)
    return img


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    big = render(1024, ticks=True, ring=54, ind_w=48)
    small = render(1024, ticks=False, ring=150, ind_w=110)  # жирный вариант для 16–32 px

    big.resize((512, 512), Image.LANCZOS).save("/tmp/pn_icon_appIcon_512.png")
    images = {
        256: big.resize((256, 256), Image.LANCZOS),
        128: big.resize((128, 128), Image.LANCZOS),
        64: big.resize((64, 64), Image.LANCZOS),
        48: big.resize((48, 48), Image.LANCZOS),
        32: small.resize((32, 32), Image.LANCZOS),
        16: small.resize((16, 16), Image.LANCZOS),
    }
    images[256].save(OUT / "appIcon.png")
    for s, im in images.items():
        if s != 256:
            im.save(OUT / f"appIcon_{s}.png")
    images[256].save(
        OUT / "appIcon.ico",
        sizes=[(s, s) for s in (256, 128, 64, 48, 32, 16)],
        append_images=[images[s] for s in (128, 64, 48, 32, 16)],
    )
    print("OK:", OUT / "appIcon.png", "и appIcon.ico")


if __name__ == "__main__":
    main()
