#!/usr/bin/env python3
"""Cutest Dog Picture Showdown — a golden puppy portrait.

Drawn programmatically with Pillow. Deterministic: running make_image.py
always produces the same entry.png (no randomness, no timestamps, no
network). Drawn at 2x and downscaled for smooth anti-aliased edges.

This is the offline regenerator for the picture. It is NOT imported by
main.py: the graded entrypoint is stdlib-only and simply copies the
committed entry.png to the harness output directory, because the grading
container has no Pillow and no network. Run this file locally (needs
Pillow) whenever the picture itself changes, then commit the regenerated
entry.png.

The picture stands on its own as an image: NO text, NO caption, NO words
anywhere in it, per the competition rules. One clear subject — a happy
golden puppy with big sparkling eyes, floppy ears and its tongue out —
on a warm sunny background.
"""

import math
import os
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
S = 2  # supersample factor; all coordinates below are in 1024-space

# --- palette ---
SKY_TOP = (255, 226, 188)
SKY_BOT = (255, 196, 150)
GLOW = (255, 244, 214)
FUR = (244, 196, 120)       # golden puppy fur
FUR_DARK = (214, 154, 82)
FUR_LIGHT = (252, 222, 168)
EAR = (176, 118, 58)        # floppy ears, warm brown
EAR_DARK = (146, 94, 44)
MUZZLE = (252, 232, 196)
NOSE = (84, 48, 38)
EYE = (58, 32, 22)
TONGUE = (244, 130, 148)
TONGUE_DARK = (226, 102, 124)
BLUSH = (244, 150, 140)
GRASS = (158, 205, 132)
GRASS_DARK = (128, 182, 104)
HEART = (244, 140, 160)
WHITE = (255, 255, 255)


def sc(v):
    return v * S


def ellipse(d, cx, cy, rx, ry, **kw):
    d.ellipse([sc(cx - rx), sc(cy - ry), sc(cx + rx), sc(cy + ry)], **kw)


def rect(d, x0, y0, x1, y1, **kw):
    d.rectangle([sc(x0), sc(y0), sc(x1), sc(y1)], **kw)


def poly(d, pts, **kw):
    d.polygon([(sc(x), sc(y)) for x, y in pts], **kw)


def arc(d, cx, cy, rx, ry, a0, a1, **kw):
    d.arc([sc(cx - rx), sc(cy - ry), sc(cx + rx), sc(cy + ry)], a0, a1, **kw)


def line(d, pts, **kw):
    d.line([(sc(x), sc(y)) for x, y in pts], **kw)


def rotated_ellipse(base, cx, cy, rx, ry, angle, fill):
    """Draw an ellipse on its own layer, rotate it, paste onto base."""
    layer = Image.new("RGBA", (sc(W), sc(H)), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.ellipse([sc(cx - rx), sc(cy - ry), sc(cx + rx), sc(cy + ry)], fill=fill + (255,))
    layer = layer.rotate(angle, resample=Image.BICUBIC, center=(sc(cx), sc(cy)))
    base.alpha_composite(layer)


def heart(d, cx, cy, s, fill):
    """Small heart centred at (cx, cy), size s."""
    # two circles + triangle
    ellipse(d, cx - s * 0.32, cy - s * 0.18, s * 0.30, s * 0.30, fill=fill)
    ellipse(d, cx + s * 0.32, cy - s * 0.18, s * 0.30, s * 0.30, fill=fill)
    poly(d, [(cx - s * 0.58, cy - s * 0.05), (cx + s * 0.58, cy - s * 0.05),
             (cx, cy + s * 0.62)], fill=fill)


def flower(img, d, cx, cy, r, petal, centre):
    for k in range(5):
        a = math.radians(k * 72 - 90)
        px, py = cx + math.cos(a) * r * 0.85, cy + math.sin(a) * r * 0.85
        ellipse(d, px, py, r * 0.55, r * 0.55, fill=petal)
    ellipse(d, cx, cy, r * 0.5, r * 0.5, fill=centre)


def main():
    img = Image.new("RGB", (sc(W), sc(H)), SKY_TOP)
    d = ImageDraw.Draw(img)

    # ---- warm vertical gradient sky ----
    for y in range(sc(H)):
        t = y / sc(H)
        col = tuple(int(SKY_TOP[i] + (SKY_BOT[i] - SKY_TOP[i]) * t) for i in range(3))
        d.line([(0, y), (sc(W), y)], fill=col)

    # ---- soft sun glow behind the puppy's head (smooth radial falloff,
    # no hard edge: concentric circles fading out, so no visible ring) ----
    glow = Image.new("RGBA", (sc(W), sc(H)), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    for i in range(60, 0, -1):
        r = 330 * i / 60
        a = int(26 * (1 - i / 60) + 8)
        gd.ellipse([sc(512 - r), sc(470 - r), sc(512 + r), sc(470 + r)],
                   fill=GLOW + (a,))
    img.paste(Image.alpha_composite(img.convert("RGBA"), glow).convert("RGB"), (0, 0))
    d = ImageDraw.Draw(img)

    # ---- gentle bokeh dots ----
    for (x, y, r, col) in [
            (150, 170, 26, (255, 255, 255)), (880, 140, 20, (255, 240, 200)),
            (920, 330, 14, (255, 255, 255)), (110, 420, 16, (255, 240, 200)),
            (830, 760, 18, (255, 255, 255)), (180, 800, 14, (255, 240, 200))]:
        ellipse(d, x, y, r, r, fill=col)

    # ---- little floating hearts ----
    for (x, y, s) in [(205, 250, 26), (835, 265, 22), (880, 560, 18), (140, 590, 20)]:
        heart(d, x, y, s, HEART)

    # ---- grass band at the bottom ----
    rect(d, 0, 880, W, H, fill=GRASS)
    rect(d, 0, 880, W, 892, fill=GRASS_DARK)
    # grass tufts
    for (x, y, h) in [(90, 884, 26), (300, 886, 20), (700, 885, 24), (930, 886, 20),
                      (520, 888, 18), (180, 890, 16), (820, 890, 16)]:
        poly(d, [(x - 8, y), (x, y - h), (x + 8, y)], fill=GRASS_DARK)

    # ---- soft ground shadow ----
    shadow = Image.new("RGBA", (sc(W), sc(H)), (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadow)
    sd.ellipse([sc(512 - 300), sc(905 - 42), sc(512 + 300), sc(905 + 42)],
               fill=(120, 70, 30, 70))
    shadow = shadow.filter(ImageFilter.GaussianBlur(sc(18)))
    img.paste(Image.alpha_composite(img.convert("RGBA"), shadow).convert("RGB"), (0, 0))
    d = ImageDraw.Draw(img)
    img = img.convert("RGBA")
    d = ImageDraw.Draw(img)

    # ---- body (shoulders) ----
    ellipse(d, 512, 900, 300, 190, fill=FUR)
    ellipse(d, 512, 880, 200, 130, fill=FUR_LIGHT)  # chest patch
    # front paws
    ellipse(d, 400, 928, 78, 52, fill=FUR)
    ellipse(d, 624, 928, 78, 52, fill=FUR)
    ellipse(d, 400, 928, 52, 34, fill=FUR_LIGHT)
    ellipse(d, 624, 928, 52, 34, fill=FUR_LIGHT)
    for px in (372, 400, 428):
        line(d, [(px, 950), (px, 972)], fill=FUR_DARK, width=sc(4))
    for px in (596, 624, 652):
        line(d, [(px, 950), (px, 972)], fill=FUR_DARK, width=sc(4))

    # ---- floppy ears (behind the head) ----
    rotated_ellipse(img, 245, 480, 105, 175, 28, EAR)
    rotated_ellipse(img, 779, 480, 105, 175, -28, EAR)
    rotated_ellipse(img, 250, 510, 62, 118, 28, EAR_DARK)
    rotated_ellipse(img, 774, 510, 62, 118, -28, EAR_DARK)
    d = ImageDraw.Draw(img)

    # ---- head ----
    ellipse(d, 512, 520, 315, 295, fill=FUR)
    # forehead tuft
    poly(d, [(470, 250), (500, 200), (512, 248), (540, 198), (556, 252)],
         fill=FUR_DARK)
    # muzzle
    ellipse(d, 512, 640, 165, 118, fill=MUZZLE)
    ellipse(d, 512, 668, 120, 82, fill=(255, 246, 224))

    # ---- eyes: big, dark, sparkling ----
    for ex in (392, 632):
        ellipse(d, ex, 470, 62, 72, fill=EYE)
        ellipse(d, ex, 462, 46, 54, fill=(74, 44, 30))
        # big sparkle highlight (upper-left)
        ellipse(d, ex - 26, 440, 20, 24, fill=WHITE)
        # tiny star sparkle just above the big highlight
        ellipse(d, ex - 34, 414, 6, 6, fill=WHITE)
        ellipse(d, ex - 46, 428, 4, 4, fill=WHITE)
        ellipse(d, ex - 22, 402, 4, 4, fill=WHITE)
        # small sparkle (lower-right)
        ellipse(d, ex + 28, 492, 9, 11, fill=WHITE)
        # eyelashes
        for k, (dx, dy) in enumerate([(-38, -58), (-8, -70), (24, -62)]):
            line(d, [(ex + dx, 470 + dy), (ex + dx * 1.25, 470 + dy - 16)],
                 fill=EYE, width=sc(5))
    # happy eye curves under the eyes
    arc(d, 392, 556, 40, 26, 10, 170, fill=FUR_DARK, width=sc(5))
    arc(d, 632, 556, 40, 26, 10, 170, fill=FUR_DARK, width=sc(5))

    # ---- blush ----
    ellipse(d, 322, 580, 42, 26, fill=BLUSH)
    ellipse(d, 702, 580, 42, 26, fill=BLUSH)

    # ---- nose ----
    poly(d, [(462, 596), (562, 596), (540, 640), (484, 640)], fill=NOSE)
    ellipse(d, 512, 600, 52, 16, fill=NOSE)
    ellipse(d, 492, 596, 12, 7, fill=(255, 255, 255))  # nose shine
    # philtrum + smile
    line(d, [(512, 616), (512, 648)], fill=NOSE, width=sc(5))
    arc(d, 468, 648, 46, 34, 10, 170, fill=NOSE, width=sc(6))
    arc(d, 556, 648, 46, 34, 10, 170, fill=NOSE, width=sc(6))

    # ---- tongue sticking out, happy: one smooth rounded capsule ----
    d.rounded_rectangle([sc(450), sc(688), sc(574), sc(762)], radius=sc(58),
                        fill=TONGUE)
    line(d, [(512, 700), (512, 752)], fill=TONGUE_DARK, width=sc(5))

    # ---- freckles on the muzzle ----
    for (x, y) in [(420, 620), (448, 640), (604, 620), (576, 640)]:
        ellipse(d, x, y, 5, 5, fill=(190, 140, 90))

    # ---- daisy by the left paw ----
    flower(img, d, 250, 905, 26, WHITE, (255, 205, 60))
    line(d, [(250, 930), (250, 962)], fill=GRASS_DARK, width=sc(5))

    # ---- tiny butterfly, top right ----
    for (bx, by, sgn) in [(820, 180, 1), (820, 180, -1)]:
        ellipse(d, 820 + sgn * 16, by, 16, 10, fill=(255, 190, 210))
    ellipse(d, 820, 180, 5, 14, fill=(90, 60, 50))

    img = img.convert("RGB").resize((W, H), Image.LANCZOS)
    img.save(OUT, format="PNG", optimize=True)
    print("wrote", OUT, img.size)


if __name__ == "__main__":
    main()
