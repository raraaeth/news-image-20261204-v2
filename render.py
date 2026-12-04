"""THE WORLD IN ONE DAY - Friday 4 December 2026.

A single-page illustrated newspaper front page, drawn entirely with PIL.
Every story happened or was first reported on Friday 4 December 2026
(any time zone), or is scheduled for that day and marked TODAY.
Deterministic: fixed data, fixed layout, no clocks, no randomness.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
FD = "/usr/share/fonts/truetype/dejavu/"

def F(name, size):
    return ImageFont.truetype(FD + name, size)

SERIF_B = lambda s: F("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: F("DejaVuSerif.ttf", s)
SANS = lambda s: F("DejaVuSans.ttf", s)
SANS_B = lambda s: F("DejaVuSans-Bold.ttf", s)

NAVY = (13, 42, 74)
NAVY2 = (20, 58, 99)
GOLD = (212, 172, 55)
RED = (178, 30, 32)
RED_D = (140, 20, 24)
PAPER = (247, 243, 234)
CARD = (255, 255, 255)
INK = (24, 24, 28)
GRAY = (96, 96, 100)
LINE = (196, 188, 172)
WHITE = (255, 255, 255)

CHIP = {
    "CONFIRMED": (26, 116, 52),
    "REPORTED": (21, 90, 166),
    "OFFICIAL": (52, 60, 68),
    "TODAY": (166, 118, 0),
    "FORECAST": (106, 27, 154),
}

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img, "RGBA")


def text_w(s, font):
    return d.textlength(s, font=font)


def wrap(s, font, maxw):
    words, lines, cur = s.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if text_w(t, font) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def block(x, y, s, font, maxw, fill=INK, lh=None, max_lines=None):
    lines = wrap(s, font, maxw)
    if max_lines:
        lines = lines[:max_lines]
    if lh is None:
        lh = font.size + 3
    for ln in lines:
        d.text((x, y), ln, font=font, fill=fill)
        y += lh
    return y


def spaced_center(cx, y, s, font, fill, spacing=3):
    total = sum(text_w(c, font) + spacing for c in s) - spacing
    x = cx - total / 2
    for c in s:
        d.text((x, y), c, font=font, fill=fill)
        x += text_w(c, font) + spacing


def chip(x_right, y, label, font_size=9):
    f = SANS_B(font_size)
    w_ = text_w(label, f) + 14
    d.rounded_rectangle([x_right - w_, y, x_right, y + font_size + 8],
                        radius=(font_size + 8) // 2, fill=CHIP[label])
    d.text((x_right - w_ + 7, y + 4), label, font=f, fill=WHITE)
    return w_


def badge(cx, cy, num, r=13):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED,
              outline=WHITE, width=2)
    f = SANS_B(13 if num < 10 else 11)
    s = str(num)
    d.text((cx - text_w(s, f) / 2, cy - f.size / 2 - 1), s, font=f, fill=WHITE)


def tag(x_right, y, s):
    f = SANS_B(9)
    w_ = text_w(s, f) + 12
    d.rounded_rectangle([x_right - w_, y, x_right, y + 16], radius=3,
                        fill=(255, 255, 255, 225))
    d.text((x_right - w_ + 6, y + 3), s, font=f, fill=NAVY)


# ---------------------------------------------------------------- scenes
def scene_kyiv(x, y, w_, h_):
    """Dusk Kyiv skyline, flags at half-mast, candles in the foreground."""
    for i in range(h_):
        t = i / max(h_ - 1, 1)
        d.line([x, y + i, x + w_, y + i],
               fill=(int(38 + 120 * t), int(48 + 62 * t), int(86 + 30 * t)))
    d.ellipse([x + w_ - 62, y + 10, x + w_ - 34, y + 38], fill=(238, 190, 90))
    # faint stars in the upper sky
    for sx, sy in [(18, 12), (52, 26), (88, 8), (124, 20), (160, 10),
                   (206, 16), (238, 6), (276, 22), (300, 12), (66, 38)]:
        d.ellipse([x + sx, y + sy, x + sx + 2, y + sy + 2],
                  fill=(215, 220, 235))
    sil = (16, 22, 38)
    sil_far = (52, 62, 92)
    base = y + h_ - 26
    # distant skyline layer, paler, for depth behind the main blocks
    for bx, bw, bh in [(24, 30, 34), (70, 24, 44), (128, 28, 36),
                       (176, 26, 50), (224, 30, 34), (268, 24, 44)]:
        d.rectangle([x + bx, base - bh, x + bx + bw, base], fill=sil_far)
    # skyline: blocks, a domed church, the TV tower
    blocks = [(4, 34, 42), (42, 26, 58), (150, 30, 48),
              (196, 24, 66), (248, 34, 40), (286, 26, 54)]
    for bx, bw, bh in blocks:
        d.rectangle([x + bx, base - bh, x + bx + bw, base], fill=sil)
    # lit windows in the main blocks: a fixed sparse pattern, some dark
    for bi, (bx, bw, bh) in enumerate(blocks):
        for r_, wy in enumerate(range(base - bh + 6, base - 7, 11)):
            for c_, wx in enumerate(range(bx + 5, bx + bw - 4, 9)):
                if (r_ * 3 + c_ + bi) % 4 == 0:
                    continue
                warm = (243, 196, 96) if (r_ + c_) % 3 else (196, 160, 92)
                d.rectangle([x + wx, wy, x + wx + 3, wy + 4], fill=warm)
    d.rectangle([x + 84, base - 34, x + 116, base], fill=sil)
    d.polygon([(x + 88, base - 34), (x + 100, base - 52), (x + 112, base - 34)], fill=sil)
    d.ellipse([x + 92, base - 62, x + 108, base - 44], fill=sil)
    d.line([x + 100, base - 62, x + 100, base - 70], fill=sil, width=2)
    tx = x + 232
    d.polygon([(tx, base), (tx + 7, base - 92), (tx + 14, base)], fill=sil)
    d.line([tx - 6, base - 62, tx + 20, base - 62], fill=sil, width=2)
    d.rectangle([x, base, x + w_, y + h_], fill=(10, 14, 24))
    # three flagpoles, Ukrainian flags lowered to half-mast
    for i, fx in enumerate([36, 96, 268]):
        fx += x
        d.line([fx, y + 14, fx, base + 4], fill=(210, 210, 215), width=2)
        fy = y + 40 + (i % 2) * 5
        d.rectangle([fx + 2, fy, fx + 30, fy + 9], fill=(38, 92, 178))
        d.rectangle([fx + 2, fy + 9, fx + 30, fy + 18], fill=(240, 200, 40))
    # candle flames along the ground
    for i in range(11):
        cx = x + 22 + i * (w_ - 44) // 10
        d.rectangle([cx - 2, y + h_ - 12, cx + 2, y + h_ - 4], fill=(220, 220, 220))
        d.ellipse([cx - 2, y + h_ - 19, cx + 2, y + h_ - 11], fill=(255, 176, 60))


def scene_train(x, y, w_, h_):
    """Armoured green train at a platform, mountains behind."""
    for i in range(h_):
        t = i / max(h_ - 1, 1)
        d.line([x, y + i, x + w_, y + i],
               fill=(int(150 - 40 * t), int(180 - 30 * t), int(205 - 20 * t)))
    d.polygon([(x, y + 52), (x + 70, y + 14), (x + 140, y + 52)], fill=(110, 128, 110))
    d.polygon([(x + 120, y + 52), (x + 210, y + 8), (x + w_, y + 52)], fill=(96, 116, 100))
    # snow caps on the two peaks
    d.polygon([(x + 62, y + 20), (x + 70, y + 14), (x + 78, y + 21),
               (x + 73, y + 19), (x + 70, y + 23), (x + 67, y + 19)],
              fill=(238, 242, 244))
    d.polygon([(x + 202, y + 14), (x + 210, y + 8), (x + 218, y + 15),
               (x + 213, y + 13), (x + 210, y + 17), (x + 207, y + 13)],
              fill=(238, 242, 244))
    gy = y + h_ - 30
    d.rectangle([x, gy + 16, x + w_, y + h_], fill=(88, 84, 78))
    d.line([x, gy + 22, x + w_, gy + 22], fill=(60, 58, 54), width=3)
    for i in range(14):
        d.line([x + 8 + i * 24, gy + 19, x + 8 + i * 24, gy + 26],
               fill=(60, 58, 54), width=2)
    # locomotive + two carriages
    ty = gy - 34
    d.rectangle([x + 14, ty, x + 96, gy + 14], fill=(26, 84, 48))
    d.polygon([(x + 14, ty), (x + 30, ty - 12), (x + 96, ty - 12), (x + 96, ty)],
              fill=(20, 70, 40))
    d.rectangle([x + 76, ty - 26, x + 92, ty - 12], fill=(26, 84, 48))
    d.rectangle([x + 20, ty + 6, x + 40, ty + 20], fill=(200, 225, 235))
    for cx0 in (104, 196):
        d.rectangle([x + cx0, ty - 6, x + cx0 + 86, gy + 14], fill=(32, 96, 56))
        d.rectangle([x + cx0, ty - 6, x + cx0 + 86, ty + 2], fill=(22, 76, 44))
        # cream waist stripe and panel seams along the carriage side
        d.rectangle([x + cx0, ty + 28, x + cx0 + 86, ty + 31],
                    fill=(232, 220, 180))
        for k in range(4):
            win = (248, 226, 150) if k % 2 == 0 else (205, 228, 238)
            d.rectangle([x + cx0 + 8 + k * 20, ty + 6, x + cx0 + 22 + k * 20,
                         ty + 20], fill=win, outline=(18, 62, 38))
            if k:
                d.line([x + cx0 + 2 + k * 20, ty + 4, x + cx0 + 2 + k * 20,
                        gy + 12], fill=(24, 78, 46), width=1)
    d.rectangle([x + 14, ty + 28, x + 96, ty + 31], fill=(232, 220, 180))
    # steam puffs drifting back from the locomotive chimney
    for px, py, pr in [(78, -32, 4), (66, -37, 5), (54, -41, 6), (42, -45, 7)]:
        d.ellipse([x + px - pr, ty + py - pr // 2, x + px + pr,
                   ty + py + pr // 2], fill=(238, 240, 242))
    for wx in (30, 62, 118, 160, 212, 254, 292):
        d.ellipse([x + wx, gy + 8, x + wx + 14, gy + 22], fill=(28, 28, 30),
                  outline=(150, 150, 150), width=1)
    # red flag on the locomotive
    d.line([x + 52, ty - 12, x + 52, ty - 30], fill=(40, 40, 40), width=2)
    d.polygon([(x + 52, ty - 30), (x + 70, ty - 26), (x + 52, ty - 21)], fill=RED)
    # platform crowd silhouettes
    for i, px in enumerate([238, 262, 288]):
        px += x
        d.ellipse([px - 4, gy - 16, px + 4, gy - 8], fill=(30, 30, 34))
        d.rectangle([px - 4, gy - 8, px + 4, gy + 8], fill=(30, 30, 34))


def scene_hormuz(x, y, w_, h_):
    """Tanker crossing the strait between cliffs; mines marked in the water."""
    for i in range(h_ // 2):
        t = i / max(h_ // 2 - 1, 1)
        d.line([x, y + i, x + w_, y + i],
               fill=(int(240 - 30 * t), int(196 - 26 * t), int(140 - 10 * t)))
    wy = y + h_ // 2
    d.rectangle([x, wy, x + w_, y + h_], fill=(24, 84, 120))
    for i in range(9):
        d.line([x + 10 + i * 34, wy + 12 + (i % 3) * 12,
                x + 34 + i * 34, wy + 12 + (i % 3) * 12],
               fill=(90, 160, 195), width=2)
    for i in range(7):
        d.line([x + 26 + i * 40, wy + 42 + (i % 2) * 8,
                x + 52 + i * 40, wy + 42 + (i % 2) * 8],
               fill=(70, 140, 180), width=2)
    d.polygon([(x, wy), (x, y + 18), (x + 62, y + 30), (x + 84, wy)], fill=(146, 108, 74))
    d.polygon([(x + w_, wy), (x + w_, y + 22), (x + w_ - 58, y + 34),
               (x + w_ - 80, wy)], fill=(146, 108, 74))
    # rock strata lines on both cliffs
    for k in range(3):
        d.line([x + 4, y + 30 + k * 8, x + 44 + k * 10, y + 38 + k * 7],
               fill=(118, 84, 54), width=2)
        d.line([x + w_ - 48 - k * 10, y + 40 + k * 7, x + w_ - 4,
                y + 32 + k * 8], fill=(118, 84, 54), width=2)
    d.ellipse([x + w_ - 56, y + 8, x + w_ - 30, y + 34], fill=(250, 214, 110))
    # tanker: hull, deck houses, containers, bridge tower
    hx, hy = x + 92, wy + 16
    d.polygon([(hx, hy), (hx + 150, hy), (hx + 138, hy + 20), (hx + 12, hy + 20)],
              fill=(30, 30, 36))
    d.rectangle([hx, hy - 4, hx + 150, hy], fill=(170, 40, 36))
    cols = [(196, 90, 40), (40, 110, 170), (60, 150, 90), (190, 150, 50),
            (150, 70, 120)]
    for k, c in enumerate(cols):
        d.rectangle([hx + 12 + k * 22, hy - 18, hx + 32 + k * 22, hy - 5],
                    fill=c, outline=(20, 20, 20))
    d.rectangle([hx + 126, hy - 34, hx + 146, hy - 5], fill=(235, 235, 230))
    for k in range(3):
        d.rectangle([hx + 129, hy - 31 + k * 8, hx + 143, hy - 26 + k * 8],
                    fill=(70, 110, 140))
    d.line([hx + 136, hy - 34, hx + 136, hy - 44], fill=(60, 60, 60), width=2)
    # foam wake trailing from the stern
    for k in range(4):
        d.line([hx - 6 - k * 12, hy + 12 + k * 2, hx - 2, hy + 10 + k * 3],
               fill=(190, 225, 240), width=2)
    d.line([hx - 52, hy + 24, hx + 30, hy + 22], fill=(150, 200, 225),
           width=2)
    # naval mines bobbing in the channel
    for mx, my in [(70, 26), (268, 34), (238, 12)]:
        mx, my = x + mx, wy + my
        d.ellipse([mx - 7, my - 7, mx + 7, my + 7], fill=(36, 38, 42))
        for dx, dy in [(-10, 0), (10, 0), (0, -10), (0, 8), (-7, -7), (7, -7)]:
            d.line([mx, my, mx + dx, my + dy], fill=(36, 38, 42), width=2)
        d.ellipse([mx - 2, my - 4, mx + 2, my], fill=(200, 200, 200))


# ------------------------------------------------------------ mini scenes
def mini_drone(x, y, w_, h_):
    d.rectangle([x, y, x + w_, y + h_], fill=(168, 200, 226))
    d.rectangle([x + 8, y + h_ - 34, x + w_ - 8, y + h_ - 8], fill=(240, 238, 230))
    d.rectangle([x + 8, y + h_ - 40, x + w_ - 8, y + h_ - 34], fill=(30, 90, 170))
    d.rectangle([x + w_ // 2 - 6, y + h_ - 26, x + w_ // 2 + 6, y + h_ - 12],
                fill=(120, 70, 40))
    gx, gy = x + w_ // 2, y + 14
    d.line([gx - 16, gy, gx + 16, gy], fill=(40, 40, 44), width=3)
    d.ellipse([gx - 22, gy - 4, gx - 10, gy + 2], fill=(40, 40, 44))
    d.ellipse([gx + 10, gy - 4, gx + 22, gy + 2], fill=(40, 40, 44))
    d.ellipse([gx - 6, gy + 2, gx + 6, gy + 12], fill=(40, 40, 44))
    d.ellipse([gx - 2, gy + 6, gx + 3, gy + 11], fill=RED)


def mini_plane(x, y, w_, h_):
    d.rectangle([x, y, x + w_, y + h_], fill=(250, 214, 150))
    d.ellipse([x + 6, y + 8, x + 22, y + 20], fill=(255, 255, 255))
    d.ellipse([x + w_ - 30, y + 16, x + w_ - 6, y + 26], fill=(255, 255, 255))
    cy = y + h_ // 2
    d.polygon([(x + 8, cy), (x + w_ - 14, cy - 4), (x + w_ - 6, cy + 2),
               (x + w_ - 14, cy + 8), (x + 8, cy + 6)], fill=(240, 240, 245))
    d.polygon([(x + w_ // 2 - 4, cy + 2), (x + w_ // 2 + 12, cy - 16),
               (x + w_ // 2 + 18, cy - 16), (x + w_ // 2 + 12, cy + 4)],
              fill=(30, 70, 150))
    d.polygon([(x + 10, cy - 2), (x + 4, cy - 14), (x + 12, cy - 13),
               (x + 18, cy - 2)], fill=RED)
    for k in range(4):
        d.ellipse([x + 22 + k * 11, cy - 1, x + 28 + k * 11, cy + 4],
                  fill=(30, 70, 150))
    d.rectangle([x, y + h_ - 8, x + w_, y + h_], fill=(120, 116, 108))


def mini_tents(x, y, w_, h_):
    d.rectangle([x, y, x + w_, y + h_], fill=(86, 104, 128))
    for rx in range(6, w_ - 4, 13):
        d.line([x + rx, y + 4, x + rx - 4, y + 16], fill=(180, 200, 225), width=2)
    for tx in (10, 34):
        d.polygon([(x + tx, y + h_ - 22), (x + tx + 10, y + h_ - 38),
                   (x + tx + 20, y + h_ - 22)], fill=(232, 226, 205))
    d.rectangle([x, y + h_ - 20, x + w_, y + h_], fill=(40, 92, 140))
    for ex in (8, 30, 46):
        d.ellipse([x + ex, y + h_ - 14, x + ex + 14, y + h_ - 8],
                  outline=(190, 215, 235), width=2)


def mini_fog(x, y, w_, h_):
    d.rectangle([x, y, x + w_, y + h_], fill=(196, 200, 204))
    for fy in (10, 22, 34):
        d.rectangle([x + 4, y + fy, x + w_ - 4, y + fy + 5], fill=(226, 228, 230))
    d.rectangle([x, y + h_ - 18, x + w_, y + h_], fill=(90, 90, 94))
    for cx, c in [(6, (178, 30, 32)), (26, (30, 80, 170)), (44, (230, 190, 40))]:
        d.rounded_rectangle([x + cx, y + h_ - 30, x + cx + 18, y + h_ - 20],
                            radius=3, fill=c)
        d.ellipse([x + cx + 2, y + h_ - 21, x + cx + 7, y + h_ - 16], fill=(20, 20, 20))
        d.ellipse([x + cx + 11, y + h_ - 21, x + cx + 16, y + h_ - 16], fill=(20, 20, 20))


def mini_parliament(x, y, w_, h_):
    d.rectangle([x, y, x + w_, y + h_], fill=(238, 226, 196))
    cx = x + w_ // 2
    d.ellipse([cx - 14, y + 8, cx + 14, y + 30], fill=(196, 150, 96))
    d.rectangle([cx - 20, y + 28, cx + 20, y + h_ - 12], fill=(214, 178, 120))
    for k in range(4):
        d.rectangle([cx - 17 + k * 10, y + 32, cx - 13 + k * 10, y + h_ - 14],
                    fill=(240, 232, 210))
    d.rectangle([x + 4, y + h_ - 12, x + w_ - 4, y + h_ - 6], fill=(150, 110, 66))
    d.rectangle([x + 4, y + 6, x + 18, y + 11], fill=(240, 140, 40))
    d.rectangle([x + 4, y + 11, x + 18, y + 16], fill=(245, 245, 245))
    d.rectangle([x + 4, y + 16, x + 18, y + 21], fill=(30, 140, 60))


def mini_aid(x, y, w_, h_):
    d.rectangle([x, y, x + w_, y + h_], fill=(244, 214, 140))
    d.ellipse([x + w_ - 24, y + 5, x + w_ - 6, y + 23], fill=(250, 170, 40))
    d.rectangle([x, y + h_ - 14, x + w_, y + h_], fill=(196, 140, 80))
    for sx, sy in [(8, 22), (24, 28), (14, 34)]:
        d.rounded_rectangle([x + sx, y + sy, x + sx + 16, y + sy + 11],
                            radius=2, fill=(206, 164, 92), outline=(150, 110, 55))
    f = SANS_B(11)
    d.text((x + 5, y + 5), "AID", font=f, fill=(30, 90, 170))


def mini_bus(x, y, w_, h_):
    d.rectangle([x, y, x + w_, y + h_], fill=(170, 205, 230))
    d.polygon([(x, y + h_ - 18), (x + 26, y + 10), (x + 52, y + h_ - 18)],
              fill=(80, 130, 84))
    d.polygon([(x + 30, y + h_ - 18), (x + 56, y + 16), (x + w_, y + h_ - 18)],
              fill=(64, 110, 70))
    d.polygon([(x, y + h_), (x + 20, y + h_ - 20), (x + 44, y + h_ - 14),
               (x + w_, y + h_ - 22), (x + w_, y + h_)], fill=(70, 70, 74))
    bx, by = x + 26, y + h_ - 32
    d.rounded_rectangle([bx, by, bx + 26, by + 16], radius=3, fill=(238, 190, 40))
    d.rectangle([bx + 3, by + 3, bx + 10, by + 9], fill=(180, 220, 240))
    d.rectangle([bx + 13, by + 3, bx + 20, by + 9], fill=(180, 220, 240))
    d.ellipse([bx + 3, by + 13, bx + 9, by + 19], fill=(20, 20, 20))
    d.ellipse([bx + 17, by + 13, bx + 23, by + 19], fill=(20, 20, 20))


def mini_factory(x, y, w_, h_):
    d.rectangle([x, y, x + w_, y + h_], fill=(176, 208, 232))
    d.rectangle([x + 6, y + h_ - 30, x + w_ - 6, y + h_ - 10], fill=(120, 128, 138))
    d.polygon([(x + 6, y + h_ - 30), (x + 20, y + h_ - 40), (x + 34, y + h_ - 30),
               (x + 48, y + h_ - 40), (x + w_ - 6, y + h_ - 30)], fill=(90, 98, 108))
    for k in range(4):
        d.rectangle([x + 11 + k * 12, y + h_ - 24, x + 18 + k * 12, y + h_ - 16],
                    fill=(250, 220, 120))
    d.line([x + 44, y + 6, x + 44, y + h_ - 34], fill=(200, 120, 30), width=3)
    d.line([x + 44, y + 6, x + w_ - 8, y + 12], fill=(200, 120, 30), width=2)
    d.line([x + w_ - 12, y + 12, x + w_ - 12, y + 20], fill=(80, 80, 80), width=2)
    d.rectangle([x, y + h_ - 10, x + w_, y + h_], fill=(150, 120, 84))
    d.polygon([(x + 12, y + h_ - 10), (x + 18, y + h_ - 18), (x + 24, y + h_ - 10)],
              fill=(120, 92, 58))


def mini_chart(x, y, w_, h_):
    d.rectangle([x, y, x + w_, y + h_], fill=(52, 84, 60))
    for k, bh in enumerate([16, 24, 20, 32, 40]):
        c = (70, 130, 200) if k < 4 else (60, 190, 90)
        d.rectangle([x + 8 + k * 11, y + h_ - 10 - bh, x + 16 + k * 11,
                     y + h_ - 10], fill=c)
    d.line([x + 6, y + h_ - 34, x + 30, y + h_ - 26, x + w_ - 8, y + h_ - 46],
           fill=RED, width=3)
    d.polygon([(x + w_ - 8, y + h_ - 46), (x + w_ - 16, y + h_ - 44),
               (x + w_ - 10, y + h_ - 38)], fill=RED)


def mini_bank(x, y, w_, h_):
    d.rectangle([x, y, x + w_, y + h_], fill=(232, 228, 238))
    cx = x + w_ // 2
    d.polygon([(x + 6, y + 16), (cx, y + 4), (x + w_ - 6, y + 16)], fill=(150, 60, 60))
    for k in range(4):
        d.rectangle([x + 10 + k * 13, y + 20, x + 16 + k * 13, y + h_ - 16],
                    fill=(200, 200, 208))
    d.rectangle([x + 6, y + h_ - 16, x + w_ - 6, y + h_ - 10], fill=(150, 60, 60))
    d.ellipse([x + 6, y + 22, x + 22, y + 38], fill=(240, 190, 50),
              outline=(180, 140, 20))
    f = SANS_B(11)
    d.text((x + 10, y + 25), "\u20B9", font=f, fill=(120, 84, 0))


MINIS = {
    "drone": mini_drone, "plane": mini_plane, "tents": mini_tents,
    "fog": mini_fog, "parliament": mini_parliament, "aid": mini_aid,
    "bus": mini_bus, "factory": mini_factory, "chart": mini_chart,
    "bank": mini_bank,
}

# ------------------------------------------------------------------ data
HEROES = [
    dict(num=1, tag="UKRAINE \u00b7 WAR", scene=scene_kyiv,
         head="Kyiv holds a day of mourning",
         deck="Flags lowered and entertainment banned in the capital on "
              "Friday for the 13 killed in Kyiv in two days of Russian "
              "strikes; the German embassy and National Opera were damaged.",
         why="A capital grieves as strikes hit civilian sites.",
         src="Source: AP / UA4", status="CONFIRMED"),
    dict(num=2, tag="NORTH KOREA \u00b7 DIPLOMACY", scene=scene_train,
         head="Kim Jong Un returns to Pyongyang",
         deck="Kim Jong Un travels home to Pyongyang by train after his "
              "China visit, which ended on 3 December, closing a rare "
              "diplomatic trip abroad.",
         why="The Beijing trip's follow-through lands at home.",
         src="Source: Wires", status="REPORTED"),
    dict(num=3, tag="HORMUZ \u00b7 SHIPPING", scene=scene_hormuz,
         head="Mine claim puts Hormuz tankers on alert",
         deck="A claim of naval mines in the Strait of Hormuz puts tanker "
              "traffic through the narrow waterway on alert; no closure "
              "is confirmed.",
         why="A fifth of world oil passes through this strait.",
         src="Source: Wires", status="REPORTED"),
]

MIDS = [
    dict(num=4, icon="drone", head="UN condemns strike on aid guesthouse",
         deck="UN chief Guterres condemns a strike on a UN guesthouse in "
              "Nyala, Sudan.",
         why="Staff were inside the guesthouse.",
         src="Al Jazeera / UN", status="CONFIRMED"),
    dict(num=5, icon="plane", head="Gonzalez returns from exile",
         deck="Edmundo Gonzalez returns; the interior minister says "
              "\u201clet him come\u201d.",
         why="Exiled challenger tests the state.",
         src="Al Jazeera", status="REPORTED"),
    dict(num=6, icon="tents", head="Boy drowns as rain floods Gaza tents",
         deck="A five-year-old drowns as heavy rain floods Gaza's tent "
              "camps.",
         why="22,000 tents collapsed in the rain.",
         src="Al Jazeera", status="REPORTED"),
    dict(num=7, icon="fog", head="Fog pile-up injures drivers in Italy",
         deck="A 50-vehicle pile-up in fog in northern Italy leaves "
              "several injured.",
         why="One fog bank shut a motorway.",
         src="Al Jazeera", status="REPORTED"),
    dict(num=8, icon="parliament", head="India Parliament passes three bills",
         deck="Parliament passes women's reservation, delimitation and "
              "UT laws.",
         why="Rajya Sabha adjourns sine die.",
         src="JagranJosh", status="CONFIRMED"),
    dict(num=9, icon="aid", head="UN seeks $2.8bn for Horn famine",
         deck="The UN seeks $2.8bn for famine risk in the Horn of Africa.",
         why="Hunger warnings flash red.",
         src="JagranJosh", status="OFFICIAL"),
    dict(num=10, icon="bus", head="Myanmar bus plunges into ravine",
         deck="A bus carrying students and staff veers off a mountain "
              "road.",
         why="At least 24 people are dead.",
         src="Wires", status="REPORTED"),
    dict(num=11, icon="factory", head="Trump breaks ground at TSMC Arizona",
         deck="Trump breaks ground at TSMC's Arizona plant, phase five "
              "at Phoenix.",
         why="TSMC pledged $265bn, 10,000 jobs.",
         src="AP", status="TODAY"),
    dict(num=12, icon="chart", head="US jobs report due this morning",
         deck="The November report lands today; jobless claims hit a "
              "57.5-year low.",
         why="One print steers the Fed's next move.",
         src="Reuters", status="TODAY"),
    dict(num=13, icon="bank", head="RBI rate decision due today",
         deck="RBI announces at 10:00 IST; repo rate 5.50%, second hike "
              "expected.",
         why="Borrowing costs hang on the call.",
         src="Businessline", status="TODAY"),
]

BRIEFS = [
    "Hezbollah march in Beirut, second day",
    "Bomb threat against North Carolina mosques",
    "UNESCO move reignites Algeria\u2013Morocco row",
    "Vucic party to boycott Serbia election",
    "Army quiet on Fort Hood firing-squad plan",
    "Two Tyler Perry lawsuits dismissed",
    "Referees: Gyokeres handball merited review",
    "MLB lockout: players plan around CBA",
    "ADB approves $350m Bangladesh education",
    "Nepal launches Kathmandu Valley Vision 2040",
    "Sweden PM signals partnership with India",
    "Abhishek Sharma stars in India's win",
    "Gagan Narang confirmed IOA president",
    "Hakimi named African Player of the Year",
    "UK asylum changes could cost nearly \u00a31bn",
    "German EV sales overtook hybrids in Nov",
    "Sensex lower pre-RBI; PMI hits 55.7",
    "Bitcoin fell ~14%; crypto below $2tn",
]

NUMBERS = [
    ("13", "killed in Kyiv in two days"),
    ("~22,000", "Gaza tents collapsed in rain"),
    ("50", "vehicles in Italy pile-up"),
    ("$2.8bn", "UN Horn of Africa appeal"),
    ("$265bn", "TSMC US investment pledge"),
    ("24", "dead in Myanmar bus crash"),
]

# (utc hour as float, label) - only events whose time is known
TIMELINE = [
    (4.5, "04:30  RBI decision due, New Delhi"),
    (13.5, "13:30  US jobs report lands"),
]
ALLDAY = ["Kyiv day of mourning, flags half-mast",
          "Gaza tent camps flooded by rain"]

DATE_CHECK = ("Europa Clipper flew by Earth \u2014 3 Dec \u00b7 Nepal flood toll "
              "5,366 announced \u2014 3 Dec \u00b7 Turkey 5.5 quake \u2014 3 Dec \u00b7 "
              "Kim's China visit ended \u2014 3 Dec \u00b7 Kyiv mall strike \u2014 3 Dec \u00b7 "
              "Papua unrest \u2014 2 Dec \u00b7 Gukesh\u2013Sindarov game 7 draw \u2014 2 Dec \u00b7 "
              "UAE left Sudan Quad \u2014 3 Dec")

# ------------------------------------------------------------- world map
# Simplified continent outlines, hand-coded (lon, lat) polygons.
NA = [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 78),
      (-80, 73), (-76, 68), (-70, 62), (-65, 60), (-55, 52), (-60, 46),
      (-70, 44), (-74, 40), (-76, 35), (-80, 32), (-81, 26), (-84, 30),
      (-89, 30), (-94, 29), (-97, 26), (-97, 22), (-94, 18), (-90, 15),
      (-86, 13), (-83, 9), (-79, 9), (-83, 15), (-88, 16), (-92, 15),
      (-97, 16), (-102, 18), (-105, 20), (-110, 23), (-114, 29),
      (-120, 34), (-124, 40), (-124, 47), (-130, 55), (-150, 60), (-165, 60)]
SA = [(-79, 9), (-75, 11), (-70, 12), (-62, 10), (-55, 6), (-50, 0),
      (-44, -3), (-35, -8), (-39, -13), (-40, -20), (-48, -27), (-55, -33),
      (-58, -38), (-62, -41), (-65, -45), (-67, -50), (-68, -54), (-71, -54),
      (-73, -50), (-73, -44), (-73, -37), (-71, -30), (-70, -20), (-75, -15),
      (-79, -8), (-80, -4), (-77, 1), (-77, 4), (-79, 7)]
AF = [(-6, 35), (0, 36), (10, 37), (11, 34), (20, 32), (30, 31), (33, 27),
      (35, 24), (38, 22), (40, 15), (43, 12), (48, 11), (51, 12), (48, 5),
      (42, -2), (40, -10), (38, -18), (36, -22), (33, -27), (28, -33),
      (20, -35), (17, -32), (15, -27), (13, -18), (12, -10), (9, -5),
      (9, 0), (-8, 4), (-13, 8), (-17, 12), (-17, 15), (-16, 20),
      (-15, 25), (-13, 28), (-10, 31)]
EUASIA = [(-9, 43), (-9, 37), (-6, 36), (-2, 37), (3, 37), (10, 37),
          (12, 38), (15, 38), (19, 40), (22, 37), (27, 37), (30, 36),
          (36, 36), (34, 28), (35, 28), (38, 20), (40, 15), (43, 12),
          (45, 12), (50, 25), (48, 30), (50, 29), (51, 28), (54, 26),
          (57, 26), (61, 25), (66, 25), (68, 23), (72, 21), (73, 18),
          (77, 8), (80, 13), (86, 20), (89, 22), (92, 16), (95, 16),
          (98, 12), (100, 8), (103, 5), (106, 9), (108, 15), (110, 20),
          (115, 23), (120, 25), (122, 28), (127, 30), (130, 32), (135, 35),
          (140, 38), (142, 42), (150, 45), (158, 52), (162, 58), (170, 60),
          (178, 66), (170, 67), (160, 70), (150, 70), (140, 71), (130, 72),
          (120, 73), (110, 74), (100, 77), (90, 75), (80, 73), (70, 72),
          (60, 70), (50, 69), (45, 66), (40, 68), (31, 70), (25, 71),
          (23, 65), (25, 60), (21, 60), (18, 69), (21, 55), (24, 58),
          (18, 56), (10, 58), (8, 57), (8, 55), (5, 53), (2, 51), (-2, 50),
          (-5, 48), (-1, 46), (-2, 44)]
UK = [(-5, 50), (-3, 53), (-5, 55), (-3, 57), (-5, 58), (-7, 57),
      (-8, 54), (-6, 52), (-5, 50)]
JP = [(130, 31), (133, 34), (137, 35), (140, 36), (141, 40), (142, 44),
      (140, 44), (139, 38), (135, 34), (131, 32)]
AU = [(113, -22), (114, -28), (115, -33), (118, -35), (124, -33),
      (130, -32), (135, -35), (138, -35), (140, -38), (145, -38),
      (147, -38), (150, -37), (153, -32), (153, -27), (151, -24),
      (146, -19), (143, -15), (142, -11), (141, -13), (139, -17),
      (136, -15), (135, -12), (132, -11), (130, -12), (126, -14),
      (122, -17), (118, -20), (113, -22)]
NZ = [(167, -45), (171, -42), (174, -39), (176, -38), (174, -37),
      (172, -41), (169, -44), (167, -45)]
LAND = [NA, SA, AF, EUASIA, UK, JP, AU, NZ]
ISLANDS = [(95, 5, 105, 0), (107, -6, 114, -8), (119, -9, 125, -11),
           (131, -2, 136, -4), (141, -3, 147, -6), (43, -12, 50, -16),
           (80, 6, 82, 9)]

# numbered pins for the 13 pictured stories: (num, lon, lat)
PINS = [(1, 30.5, 50.4), (2, 125.8, 39.0), (3, 56.3, 26.6), (4, 24.9, 12.0),
        (5, -66.9, 10.5), (6, 34.3, 31.4), (7, 9.2, 45.5), (8, 77.2, 28.6),
        (9, 45.0, 4.0), (10, 96.0, 21.0), (11, -112.0, 33.0),
        (12, -77.0, 38.9), (13, 72.9, 19.1)]


# ---------------------------------------------------------------- layout
def draw_header():
    d.rectangle([0, 0, W, 116], fill=NAVY)
    spaced_center(W // 2, 8, "THE WORLD IN ONE DAY", SANS_B(15), GOLD, 4)
    f = SERIF_B(52)
    s = "Friday 4 December 2026"
    d.text(((W - text_w(s, f)) / 2, 30), s, font=f, fill=WHITE)
    f2 = SANS(12)
    s2 = "31 STORIES \u00b7 13 DRAWN SCENES \u00b7 6 NUMBERS \u00b7 EVERY STORY SOURCED"
    d.text(((W - text_w(s2, f2)) / 2, 94), s2, font=f2, fill=(190, 205, 225))
    d.rectangle([0, 116, W, 142], fill=RED)
    f3 = SANS_B(13)
    s3 = ("LEAD: KYIV MOURNS \u2022 KIM RETURNS TO PYONGYANG \u2022 HORMUZ MINE "
          "CLAIM \u2022 GAZA TENTS FLOOD \u2022 MYANMAR BUS CRASH")
    d.text(((W - text_w(s3, f3)) / 2, 122), s3, font=f3, fill=WHITE)


def draw_numbers():
    y0, y1 = 142, 198
    d.rectangle([0, y0, W, y1], fill=NAVY2)
    f_lab = SANS_B(10)
    d.text((12, y0 + 6), "IN NUMBERS", font=f_lab, fill=GOLD)
    cw = (W - 16) / 6
    for i, (big, lab) in enumerate(NUMBERS):
        cx = 8 + i * cw
        fb = SERIF_B(27)
        d.text((cx + 6, y0 + 17), big, font=fb, fill=GOLD)
        d.rectangle([cx + 6, y0 + 44, cx + 6 + text_w(big, fb), y0 + 46],
                    fill=GOLD)
        block(cx + 6, y0 + 48, lab, SANS(8), cw - 12,
              fill=(215, 225, 238), lh=10, max_lines=1)
        if i:
            d.line([cx, y0 + 12, cx, y1 - 8], fill=(70, 100, 140), width=1)


def draw_hero(hd, x, y, w_):
    hh = 264
    d.rectangle([x, y, x + w_, y + hh], fill=CARD, outline=LINE)
    sh = 112
    hd["scene"](x + 1, y + 1, w_ - 2, sh)
    badge(x + 18, y + 18, hd["num"])
    tag(x + w_ - 8, y + 8, hd["tag"])
    block(x + 10, y + 120, hd["head"], SERIF_B(19), w_ - 20, lh=23,
          max_lines=2)
    block(x + 10, y + 168, hd["deck"], SANS(11), w_ - 20, lh=14,
          max_lines=4)
    d.text((x + 10, y + 226), "WHY IT MATTERS:", font=SANS_B(9), fill=RED)
    block(x + 10, y + 238, hd["why"], SANS(10), w_ - 20, lh=12, max_lines=1)
    d.text((x + 10, y + hh - 14), hd["src"], font=SANS(9), fill=GRAY)
    chip(x + w_ - 10, y + hh - 18, hd["status"], 9)


def draw_mid(md, x, y, w_, h_):
    d.rectangle([x, y, x + w_, y + h_], fill=CARD, outline=LINE)
    sw = 58
    MINIS[md["icon"]](x + 1, y + 1, sw, h_ - 2)
    badge(x + 14, y + 14, md["num"], r=10)
    tx = x + sw + 7
    tw = x + w_ - tx - 6
    ty = block(tx, y + 5, md["head"], SERIF_B(11), tw, lh=14, max_lines=2)
    ty = block(tx, ty + 2, md["deck"], SANS(8), tw, lh=11, max_lines=3)
    lw = text_w("WHY: ", SANS_B(7))
    d.text((tx, ty + 2), "WHY: ", font=SANS_B(7), fill=RED)
    block(tx + lw, ty + 2, md["why"], SANS(7), tw - lw, lh=10, max_lines=2)
    d.text((tx, y + h_ - 12), md["src"], font=SANS(7), fill=GRAY)
    chip(x + w_ - 5, y + h_ - 15, md["status"], 7)


def draw_timeline_fixed():
    y0, y1 = 698, 744
    d.rectangle([0, y0, W, y1], fill=NAVY)
    d.text((12, y0 + 5), "THE DAY IN UTC", font=SANS_B(11), fill=GOLD)
    block(12, y0 + 22, "Timed events only; all-day items at right",
          SANS(8), 150, fill=(170, 185, 210), lh=10, max_lines=2)
    ax0, ax1, ay = 170, 690, y0 + 30
    d.line([ax0, ay, ax1, ay], fill=(150, 170, 200), width=2)
    for hr in range(0, 25, 4):
        hx = ax0 + (ax1 - ax0) * hr / 24
        d.line([hx, ay - 4, hx, ay + 4], fill=(150, 170, 200), width=1)
        f = SANS(8)
        s = "%02d" % hr
        d.text((hx - text_w(s, f) / 2, ay + 6), s, font=f,
               fill=(170, 185, 210))
    for hr, lab in TIMELINE:
        hx = ax0 + (ax1 - ax0) * hr / 24
        d.ellipse([hx - 4, ay - 4, hx + 4, ay + 4], fill=GOLD)
        parts = lab.split("  ", 1)
        d.text((hx - 4, y0 + 3), parts[0] + " UTC", font=SANS_B(10),
               fill=GOLD)
        block(hx - 4, y0 + 16, parts[1], SANS(8), 240, fill=WHITE, lh=10,
              max_lines=1)
    fx = 712
    for i, lab in enumerate(ALLDAY):
        yy = y0 + 7 + i * 20
        d.text((fx, yy), "ALL DAY", font=SANS_B(9), fill=GOLD)
        d.text((fx + 52, yy + 1), lab, font=SANS(8), fill=(215, 225, 238))


def draw_map(x, y, w_, h_):
    d.rectangle([x, y, x + w_, y + h_], fill=NAVY)
    d.text((x + 10, y + 6), "WHERE IT HAPPENED", font=SANS_B(11), fill=GOLD)
    d.text((x + 10, y + 22), "Pins 1\u201313 mark the pictured stories",
           font=SANS(8), fill=(170, 185, 210))
    mx0, my0 = x + 8, y + 38
    mw, mh = w_ - 16, h_ - 46

    def proj(lon, lat):
        return (mx0 + (lon + 180) / 360 * mw, my0 + (88 - lat) / 168 * mh)

    land_fill = (88, 128, 84)
    for poly in LAND:
        d.polygon([proj(lon, lat) for lon, lat in poly], fill=land_fill)
    for lon0, lat0, lon1, lat1 in ISLANDS:
        a = proj(lon0, lat0)
        b = proj(lon1, lat1)
        d.rectangle([min(a[0], b[0]), min(a[1], b[1]), max(a[0], b[0]),
                     max(a[1], b[1])], fill=land_fill)
    for num, lon, lat in PINS:
        px, py = proj(lon, lat)
        r = 7
        d.ellipse([px - r + 1, py - r + 2, px + r + 1, py + r + 2],
                  fill=(8, 26, 46))
        d.ellipse([px - r, py - r, px + r, py + r], fill=RED,
                  outline=WHITE, width=2)
        f = SANS_B(9 if num < 10 else 8)
        s = str(num)
        d.text((px - text_w(s, f) / 2, py - f.size / 2 - 1), s, font=f,
               fill=WHITE)


def draw_briefs(x, y, w_):
    d.text((x, y), "ALSO ON FRIDAY 4 DECEMBER \u2014 18 MORE", font=SANS_B(12),
           fill=RED)
    d.line([x, y + 18, x + w_, y + 18], fill=RED, width=2)
    colw = (w_ - 14) // 2
    yy = [y + 24, y + 24]
    f = SANS(8)
    for i, b in enumerate(BRIEFS):
        col = 0 if i < 9 else 1
        cx = x + col * (colw + 14)
        num = "%d." % (14 + i)
        d.text((cx, yy[col]), num, font=SANS_B(8), fill=RED)
        yy[col] = block(cx + 20, yy[col], b, f, colw - 20, lh=10,
                        max_lines=2) + 3


def draw_footer():
    y0 = 906
    d.rectangle([0, y0, W, y0 + 40], fill=RED)
    d.text((12, y0 + 3), "DATE CHECK \u2014 THESE ARE NOT 4 DECEMBER",
           font=SANS_B(11), fill=WHITE)
    block(12, y0 + 19, DATE_CHECK, SANS(8), W - 24, fill=(255, 220, 220),
          lh=10, max_lines=2)
    fy = y0 + 46
    block(12, fy,
          "Every story above happened on Friday 4 December 2026, was first "
          "reported that day (any time zone), or is scheduled for that day "
          "and marked TODAY; later outcomes are not stated. Scenes are "
          "drawn, not photographs.",
          SANS(9), W - 24, lh=11, max_lines=2)
    ly = fy + 28
    d.text((12, ly + 2), "STATUS LEGEND:", font=SANS_B(9), fill=INK)
    lx = 118
    for lab, expl in [("CONFIRMED", "2+ outlets"), ("REPORTED", "1 outlet"),
                      ("OFFICIAL", "statement"), ("TODAY", "scheduled"),
                      ("FORECAST", "outlook")]:
        chip(lx + text_w(lab, SANS_B(9)) + 14, ly, lab, 9)
        lx += text_w(lab, SANS_B(9)) + 14 + 4
        d.text((lx, ly + 3), expl, font=SANS(8), fill=GRAY)
        lx += text_w(expl, SANS(8)) + 14
    f = SANS_B(10)
    s = "THE WORLD IN ONE DAY"
    d.text((W - 12 - text_w(s, f), ly + 2), s, font=f, fill=NAVY)


def render(path):
    draw_header()
    draw_numbers()
    hw = 331
    for i, hd in enumerate(HEROES):
        draw_hero(hd, 10 + i * (hw + 5), 204, hw)
    mw = (W - 20 - 4 * 6) // 5
    for i, md in enumerate(MIDS):
        row, col = divmod(i, 5)
        draw_mid(md, 10 + col * (mw + 6), 474 + row * 112, mw, 106)
    draw_timeline_fixed()
    draw_map(10, 750, 496, 150)
    draw_briefs(522, 752, 492)
    draw_footer()
    img.save(path, "PNG", optimize=True)


if __name__ == "__main__":
    import sys
    render(sys.argv[1] if len(sys.argv) > 1 else "entry.png")
