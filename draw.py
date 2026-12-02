#!/usr/bin/env python3
"""Cutest Kitten Picture — pure-PIL drawing, no network, no external files.

Draws a fluffy ginger kitten sitting in a woven basket, reaching one paw
toward a butterfly that has landed on its nose. Deterministic: fixed seed,
no timestamps, no randomness outside the seeded generator.
"""
import math
import random
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
OUT = "entry.png"
rng = random.Random(20261203)

# ---- palette -------------------------------------------------------------
CREAM   = (255, 244, 224)
HONEY   = (255, 214, 150)
PEACH   = (255, 183, 120)
ROSE    = (255, 150, 150)
PINK    = (255, 182, 193)
DEEP    = (122, 74, 30)
BROWN   = (146, 96, 48)
GINGER  = (244, 164, 96)
GINGER_D= (222, 138, 66)
GINGER_L= (255, 205, 150)
CREAM_F = (255, 236, 205)
WHITE   = (255, 255, 255)
INK     = (74, 44, 22)
NOSE    = (244, 120, 130)
LEAF    = (126, 180, 110)
SKY_T   = (255, 236, 196)
SKY_B   = (255, 196, 138)

img = Image.new("RGB", (W, H), SKY_T)
d = ImageDraw.Draw(img, "RGBA")


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def ellipse(cx, cy, rx, ry, fill=None, outline=None, width=1):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=fill,
              outline=outline, width=width)


def heart(cx, cy, s, fill):
    """A small heart centred at (cx, cy), size s."""
    d.ellipse([cx - s, cy - s * 0.7, cx, cy + s * 0.3], fill=fill)
    d.ellipse([cx, cy - s * 0.7, cx + s, cy + s * 0.3], fill=fill)
    d.polygon([(cx - s, cy), (cx + s, cy), (cx, cy + s * 1.15)], fill=fill)


def star(cx, cy, r, fill):
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.42
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d.polygon(pts, fill=fill)


def pawprint(cx, cy, s, fill):
    ellipse(cx, cy + s * 0.35, s * 0.55, s * 0.45, fill)
    for dx, dy in ((-0.62, -0.45), (0, -0.68), (0.62, -0.45)):
        ellipse(cx + dx * s, cy + dy * s, s * 0.22, s * 0.28, fill)


def flower(cx, cy, r, petal, centre):
    for k in range(6):
        ang = k * math.pi / 3
        px, py = cx + r * 0.62 * math.cos(ang), cy + r * 0.62 * math.sin(ang)
        ellipse(px, py, r * 0.45, r * 0.45, petal)
    ellipse(cx, cy, r * 0.34, r * 0.34, centre)


def fur_tuft(cx, cy, r, fill):
    """A scalloped fur edge: three overlapping circles along a row."""
    for dx in (-r * 0.7, 0, r * 0.7):
        ellipse(cx + dx, cy, r * 0.62, r * 0.62, fill)


# ---- background: warm vertical gradient + sun glow -----------------------
for y in range(H):
    d.line([(0, y), (W, y)], fill=lerp(SKY_T, SKY_B, y / H))
for r, a in ((330, 26), (260, 34), (190, 46)):
    ellipse(512, 300, r, r, (255, 240, 190, a))

# soft bokeh dots (seeded, deterministic)
for _ in range(26):
    x = rng.randint(40, 984)
    y = rng.randint(60, 700)
    r = rng.randint(7, 22)
    a = rng.randint(14, 34)
    ellipse(x, y, r, r, (255, 255, 255, a))

# ---- ground shadow --------------------------------------------------------
ellipse(512, 900, 330, 46, (214, 140, 74, 90))

# ---- side flowers ---------------------------------------------------------
flower(118, 830, 34, (255, 255, 255), (255, 205, 90))
flower(180, 884, 26, (255, 150, 170), (255, 235, 150))
flower(906, 836, 32, (255, 255, 255), (255, 205, 90))
flower(852, 890, 24, (255, 150, 170), (255, 235, 150))
for (x, y) in ((150, 800), (872, 806)):
    d.line([(x, y + 26), (x, y + 78)], fill=LEAF, width=7)
    ellipse(x - 16, y + 52, 16, 8, LEAF)
    ellipse(x + 16, y + 60, 16, 8, LEAF)

# ---- basket ---------------------------------------------------------------
# body: wide trapezoid with woven bands
d.polygon([(268, 700), (756, 700), (716, 930), (308, 930)], fill=(188, 128, 66))
for band_y in range(712, 930, 34):
    d.line([(272 + (band_y - 700) * 0.17, band_y),
            (752 - (band_y - 700) * 0.17, band_y)], fill=(160, 102, 48), width=5)
for i in range(13):
    x0 = 300 + i * 38
    d.line([(x0, 706), (x0 - 26, 926)], fill=(160, 102, 48), width=4)
# rim
ellipse(512, 700, 252, 52, (214, 152, 84))
ellipse(512, 700, 252, 52, outline=(146, 96, 48), width=4)
ellipse(512, 700, 214, 36, (146, 96, 48))
# basket flowers tucked on the rim
flower(330, 668, 26, (255, 255, 255), (255, 205, 90))
flower(700, 664, 24, (255, 150, 170), (255, 235, 150))
flower(760, 690, 20, (255, 205, 90), (255, 150, 170))

# ---- kitten body (sitting in the basket) ----------------------------------
# chest / belly
ellipse(512, 742, 168, 150, GINGER)
ellipse(512, 800, 118, 108, CREAM_F)
# fluffy chest tufts
for (x, y) in ((430, 700), (512, 682), (594, 700), (470, 730), (556, 730)):
    fur_tuft(x, y, 34, GINGER_L)
# tail curling out on the right, striped
d.line([(660, 830), (760, 800), (812, 730)], fill=GINGER, width=64)
d.line([(700, 816), (726, 786)], fill=GINGER_D, width=66)
d.line([(742, 786), (772, 748)], fill=GINGER_D, width=66)
for (jx, jy) in ((660, 830), (760, 800), (812, 730)):
    ellipse(jx, jy, 32, 32, GINGER)
ellipse(812, 724, 34, 34, GINGER)
ellipse(812, 724, 34, 34, outline=GINGER_D, width=3)

# ---- head -----------------------------------------------------------------
# ears
d.polygon([(372, 470), (396, 330), (478, 428)], fill=GINGER)
d.polygon([(652, 470), (628, 330), (546, 428)], fill=GINGER)
d.polygon([(396, 448), (410, 356), (458, 420)], fill=PINK)
d.polygon([(628, 448), (614, 356), (566, 420)], fill=PINK)
# head + cheek fluff
ellipse(512, 512, 178, 158, GINGER)
for (x, y) in ((352, 560), (672, 560), (388, 620), (636, 620)):
    fur_tuft(x, y, 30, GINGER)
# forehead stripes
for dx, wdt in ((-52, 12), (0, 14), (52, 12)):
    d.line([(512 + dx, 372), (512 + dx * 0.82, 424)], fill=GINGER_D, width=wdt)
# side stripes
for (x0, y0, x1, y1) in ((348, 500, 380, 516), (676, 500, 644, 516),
                          (350, 540, 382, 550), (674, 540, 642, 550)):
    d.line([(x0, y0), (x1, y1)], fill=GINGER_D, width=9)

# ---- eyes: big, bright, glossy -------------------------------------------
for cx in (436, 588):
    ellipse(cx, 512, 46, 54, WHITE)
    ellipse(cx, 514, 30, 36, (58, 130, 84))          # teal-green iris
    ellipse(cx, 514, 30, 36, outline=(40, 90, 60), width=2)
    ellipse(cx, 516, 15, 19, (30, 24, 18))           # pupil
    ellipse(cx - 11, 496, 11, 13, WHITE)             # sparkle
    ellipse(cx + 12, 528, 5, 6, (255, 255, 255, 220))
    d.arc([cx - 46, 458, cx + 46, 566], 180, 360, fill=INK, width=5)
# eyelashes
for cx, sgn in ((436, -1), (588, 1)):
    for k, ln in enumerate((16, 20, 14)):
        ax = cx + sgn * (30 + k * 12)
        d.line([(ax, 470 - k * 2), (ax + sgn * ln, 452 - k * 4)], fill=INK, width=4)

# ---- nose, mouth, blush, whiskers ----------------------------------------
# pink triangle nose
d.polygon([(512, 566), (488, 588), (536, 588)], fill=NOSE)
ellipse(512, 588, 10, 6, NOSE)
# little open mouth (in awe of the butterfly)
d.arc([492, 588, 532, 622], 0, 180, fill=INK, width=4)
ellipse(512, 606, 7, 9, (214, 90, 100))
# blush
ellipse(392, 592, 30, 18, (255, 130, 140, 150))
ellipse(632, 592, 30, 18, (255, 130, 140, 150))
# whiskers
for (x0, y0, x1, y1) in ((372, 566, 272, 548), (374, 588, 278, 590),
                          (376, 610, 286, 632), (652, 566, 752, 548),
                          (650, 588, 746, 590), (648, 610, 738, 632)):
    d.line([(x0, y0), (x1, y1)], fill=(255, 255, 255, 235), width=4)

# ---- butterfly on the nose -------------------------------------------------
# wings fluttering just above the nose tip
d.ellipse([470, 520, 510, 556], fill=(255, 150, 200))
d.ellipse([514, 520, 554, 556], fill=(255, 150, 200))
d.ellipse([478, 548, 508, 572], fill=(255, 190, 220))
d.ellipse([516, 548, 546, 572], fill=(255, 190, 220))
ellipse(486, 534, 7, 7, WHITE)
ellipse(538, 534, 7, 7, WHITE)
ellipse(512, 540, 6, 20, (90, 50, 70))
d.line([(508, 522), (498, 506)], fill=(90, 50, 70), width=3)
d.line([(516, 522), (526, 506)], fill=(90, 50, 70), width=3)
ellipse(498, 503, 4, 4, (90, 50, 70))
ellipse(526, 503, 4, 4, (90, 50, 70))

# ---- reaching paw (right paw up toward the butterfly) ----------------------
# arm from the chest up
d.line([(600, 760), (640, 640)], fill=GINGER, width=58)
ellipse(640, 636, 40, 44, GINGER)          # paw pad ball
ellipse(640, 636, 40, 44, outline=GINGER_D, width=3)
for dx in (-22, 0, 22):                    # toe beans
    ellipse(640 + dx, 606, 11, 14, PINK)
ellipse(640, 652, 16, 12, PINK)
# left paw resting on the basket rim
ellipse(392, 716, 42, 30, GINGER)
ellipse(392, 716, 42, 30, outline=GINGER_D, width=3)
for dx in (-20, 0, 20):
    d.line([(392 + dx, 700), (392 + dx, 716)], fill=GINGER_D, width=3)

# ---- floating decorations ---------------------------------------------------
heart(150, 250, 26, (255, 120, 140, 220))
heart(884, 210, 22, (255, 120, 140, 200))
heart(920, 420, 16, (255, 170, 180, 200))
heart(96, 470, 15, (255, 170, 180, 200))
star(210, 140, 20, (255, 205, 90))
star(830, 120, 16, (255, 205, 90))
star(940, 560, 14, (255, 220, 130))
star(84, 620, 13, (255, 220, 130))
pawprint(120, 150, 16, (255, 255, 255, 170))
pawprint(906, 330, 14, (255, 255, 255, 150))
# tiny sparkles near the butterfly
star(596, 470, 12, (255, 255, 255))
star(452, 452, 10, (255, 255, 255))

# ---- frame + caption pill ---------------------------------------------------
d.rectangle([14, 14, W - 15, H - 15], outline=(255, 255, 255, 220), width=6)
d.rounded_rectangle([312, 44, 712, 108], radius=32, fill=(255, 255, 255, 235),
                    outline=(255, 170, 150), width=3)
try:
    font = ImageFont.truetype("DejaVuSans-Bold.ttf", 40)
except OSError:
    font = ImageFont.load_default()
d.text((512, 76), "CUTEST KITTEN", font=font, fill=(214, 90, 80), anchor="mm")
# small subtitle under the pill
try:
    font2 = ImageFont.truetype("DejaVuSans.ttf", 24)
except OSError:
    font2 = ImageFont.load_default()
d.text((512, 138), "a butterfly landed on my nose!", font=font2,
       fill=(146, 96, 48), anchor="mm")

img.save(OUT, "PNG", optimize=True)
print(f"wrote {OUT} {img.size[0]}x{img.size[1]}")
