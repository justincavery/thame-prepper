"""Engraved Oxfordshire skyline in a single ink for the Society chapter."""

from math import cos, pi, sin

import pen
from garden import oak
from pen import (
    box,
    dot,
    hatch,
    line,
    oval,
    pick,
    pop,
    push,
    rnd,
    seg,
    shape,
    start,
    waver,
)
from PIL import Image

black = '#000'
gold = '#ffeac5'


def small_window(x, y, w, h, panes=2, arch=False):
    if arch:
        oval(x + w / 2, y + 2, w / 2, w / 2, black, gold, 1.3)
    box(x, y, w, h, black, gold, 0.91)
    for i in range(1, panes):
        seg(x + i * w / panes, y, x + i * w / panes, y + h, gold, 0.72)
    for i in range(1, int(h / 6) + 1):
        seg(x, y + 5 * i, x + w, y + 5 * i, gold, 0.57, 0.75)
    seg(x - 2, y + h, x + w + 2, y + h, gold, 1.32)


def clock(x, y, r):
    dot(x, y, r + 3, black)
    oval(x, y, r + 2, r + 2, None, gold, 1.6)
    oval(x, y, r, r, None, gold, 0.73)
    for i in range(12):
        t = i * pi / 6
        seg(x + r * 0.86 * cos(t), y + r * 0.86 * sin(t), x + r * 0.7 * cos(t), y + r * 0.7 * sin(t), gold, 1.14)
    line([(x - r * 0.36, y - r * 0.36), (x, y), (x + r * 0.62, y)], gold, 1.25)
    dot(x, y, 1.56, gold)


def thame_town_hall(x, y, s):
    push(x, y, s)
    for xx in (128, 164):
        box(xx, -161, 8, 50, black, gold, 1.2)
        box(xx - 2, -162, 12, 4, black, gold, 1.3)
        shape([(xx - 9, -108), (xx, -152), (xx + 17, -107)], black, gold)
    shape([(15, -111), (49, -154), (145, -144), (185, -96)], black, gold, 1.13)
    for i in range(9):
        seg(42, -151 + 5 * i, 144 + i * 4, -143 + 4 * i, gold, 0.68)
    box(94, -103, 92, 104, black, gold, 1.37)
    hatch(96, -100, 87, 100, 3.8, gold, 0.66, -1.6, 0.68)
    for i in range(4):
        for yy in (-80, -33):
            xx = 99 + 22 * i
            small_window(xx, yy, 13, 24, 2, True)
            seg(xx - 2, yy - 2, xx + 16, yy - 2, gold, 1.02)
    for yy in (-103, -97, -51, -46, -6):
        box(91, yy, 98, 3, black, gold, 1.3)
    box(40, -188, 26, 38, black, gold, 1.21)
    box(66, -188, 14, 39, black, gold, 1.21)
    for xx in (41, 64, 78):
        seg(xx, -188, xx, -153, gold, 1.72)
    clock(53, -176, 9)
    oval(72, -176, 4.76, 8, black, gold, 1.21)
    shape([(32, -189), (47, -193), (55, -220), (62, -224), (69, -193), (86, -188)], black, gold, 1.73)
    seg(60, -201, 60, -250, gold, 1.53)
    seg(54, -241, 68, -241, gold, 1.32)
    dot(60, -227, 3, gold)
    for xx in (4, 95):
        shape([(xx - 5, -113), (xx + 4, -134), (xx + 9, -109)], black, gold, 1.28)
    shape([(0, 2), (0, -117), (50, -159), (101, -109), (101, 1)], black, gold, 1.56)
    line([(-5, -114), (50, -162), (104, -110)], gold, 2.52)
    line([(-1, -106), (50, -151), (101, -103)], gold, 1.42)
    for yy in (-110, -104, -58, -51, -19, -6):
        seg(-1, yy, 102, yy, gold, 1.5)
    for xx in (4, 31, 67, 95):
        box(xx - 3, -110, 6, 104, black, gold, 1.28)
        hatch(xx - 3, -108, 6, 100, 3, gold, 0.6, 1, 0.86)
    for xx in (10, 73):
        for yy in (-84, -38):
            small_window(xx, yy, 18, 19, 3, True)
    oval(49, -99, 17, 17, black, gold, 1.47)
    box(32, -99, 34, 32, black, gold, 1.53)
    for xx in (36, 46, 56):
        small_window(xx, -99, 7, 26, 2, True)
    oval(49, -31, 13, 15, black, gold, 1.33)
    box(36, -31, 26, 31, black, gold, 1.46)
    seg(49, -31, 49, 0, gold, 1.32)
    for xx in (37, 45, 53, 61):
        seg(xx, -103, xx, -69, gold, 1.12)
    box(27, -61, 45, 12, black, gold, 1.3)
    for xx in range(29, 70, 4):
        seg(xx, -60, xx, -50, gold, 0.96)
    # A dormer in the longer side, as seen from the market place.
    shape([(101, -104), (101, -124), (113, -138), (124, -123), (124, -102)], black, gold, 1.23)
    small_window(104, -124, 15, 15, 3)
    pop()


def st_marys(x, y, s):
    push(x, y, s)
    box(-96, -63, 266, 64, black, gold, 1.64)
    hatch(-93, -62, 253, 60, 4, gold, 0.62, -1, 0.58)
    for xx in range(-95, 154, 22):
        small_window(xx + 4, -43, 12, 29, 3, True)
        box(xx - 2, -60, 4, 58, black, gold, 1.08)
        box(xx - 3, -69, 6, 7, black, gold, 0.92)
    box(-8, -167, 62, 165, black, gold, 1.72)
    box(54, -166, 17, 122, black, gold, 1.32)
    hatch(55, -165, 13, 119, 3, gold, 0.83, -1, 0.8)
    for yy in (-168, -160, -127, -76):
        box(-9, yy, 82, 4, black, gold, 1.02)
    for xx in range(-8, 72, 9):
        box(xx, -174, 6, 7, black, gold, 0.96)
    for xx in (-8, 49, 67):
        box(xx, -180, 5, 109, black, gold, 1.15)
    for xx in (3, 15, 27, 39):
        small_window(xx, -151, 8, 18, 2, True)
    clock(24, -106, 12)
    shape([(-22, 1), (-22, -67), (22, -89), (62, -68), (62, 1)], black, gold, 1.64)
    line([(-26, -67), (22, -92), (65, -68)], gold, 2.36)
    oval(21, -40, 22, 23, black, gold, 1.52)
    box(-1, -40, 44, 41, black, gold, 1.64)
    for i in range(5):
        small_window(i * 8 + 2, -41, 6, 32, 1, True)
    seg(22, -172, 22, -202, gold, 1.61)
    line([(22, -201), (38, -197), (22, -194)], gold, 1.28)
    pop()


def cottage(x, y, s):
    push(x, y, s)
    box(12, -54, 8, 29, black, gold, 1.38)
    shape([(-5, -32), (8, -47), (60, -47), (76, -30), (72, -29), (72, 0), (0, 0), (0, -30)], black, gold, 1.23)
    hatch(10, -46, 50, 16, 3, gold, 0.71, -0.41, 0.7)
    seg(-1, -30, 73, -30, gold, 1.2)
    for xx in range(6, 70, 13):
        small_window(xx, -26, 6, 11)
        small_window(xx, -12, 6, 11)
    pop()


def copse(x, y, s):
    push(x, y, s)
    pal = ['#000000', '#15120f', '#26201a', '#4e4532', '#746b53', '#d5bf92', '#efdaa7']
    oak(0, 0, 1, 1, pal)
    pop()


def hedgerow(x, y, w, h):
    shape([(x, y), (x, y - h * 0.33), (x + w, y - h * 0.35), (x + w, y)], black)
    for _ in range(int(w * 1.72)):
        xx = rnd(x, x + w)
        yy = y - rnd(h * 0.21, h * 0.72)
        a = rnd(0.45, 1.15)
        oval(xx, yy, rnd(0.85, 5.6) * a, rnd(2.2, 8) * a, black, gold, 0.6)
    for _ in range(int(1.7 * w)):
        xx = rnd(x, x + w)
        yy = rnd(y - h * 0.5, y)
        seg(xx, yy, xx + 3 * rnd(-1, 1), yy - rnd(3, 9), gold, 0.69, 0.78)


def view():
    start(2000, 400, 1.32, 'High Street')
    box(0, 0, 2000, 400, black)
    for j in range(4):
        pts = [(x, 288 + j * 21 + 21 * sin(0.009 * x + j * 1.3) - 48 * cos(x * pi / 1000)) for x in range(-5, 2020, 15)]
        pts = waver(pts, 1, 4)
        shape(pts + [(2018, 410), (-5, 410)], black, gold, 1)
        for k in range(180):
            xx, yy = pick(pts)
            seg(xx, yy + 2, xx + rnd(2, 34), yy + rnd(2, 4.7), gold, 0.74, 0.77)
    for i in range(12):
        for flip in (0, 1):
            xx = 128 + i * 43
            if flip:
                xx = 2000 - xx
            cottage(xx, 324 + 21 * sin(xx * pi / 2000) + rnd(-8, 9), rnd(0.38, 1.01))
    for k in range(13):
        for d in (-1, 1):
            x1 = 1000
            x2 = x1 + 782 * d
            yy = 316 + k * 7
            line([(x1, 337 + k * 4), (x1 + d * 200, 337 + k * 4, x2 - d * 197, yy, x2, yy)], gold, 0.82)
    copse(1697, 338, 0.49)
    st_marys(1747, 315, 1.09)
    thame_town_hall(141, 321, 0.96)
    cottage(328, 327, 1.02)
    cottage(1857, 320, 1.2)
    copse(16, 347, 0.99)
    copse(403, 337, 0.46)
    copse(1965, 342, 0.92)
    for i in range(11):
        u = i * 190
        hedgerow(u, 338 + 32 * sin(i * pi / 10), 193, rnd(13, 28))
    for i in range(940):
        xx = rnd(-10, 2010)
        yy = rnd(342 + 29 * sin(pi * xx / 2000), 410)
        seg(xx, yy, xx + rnd(6, 38), yy - 1.6, gold, 0.64, rnd(0.52, 0.92))
    for d in (-1, 1):
        for i in range(5):
            xx = 1000 + d * rnd(491, 672)
            yy = rnd(120, 197)
            w = rnd(6, 15)
            line(
                [
                    (xx - w, yy - 3),
                    (xx - w * 0.52, yy - 3, xx - 2, yy - 1, xx, yy + 2),
                    (xx + 2, yy - 2, xx + 6, yy - 4, xx + w, yy - 5),
                ],
                gold,
                1.55,
            )
    im = pen.finish(False)
    alpha = im.getchannel('R')
    size = (2000, 400)
    out = Image.new('RGBA', size, '#e5ca87')
    alpha = alpha.resize(size, Image.Resampling.LANCZOS)
    out.putalpha(alpha.point(lambda v: round(v / 17) * 17))
    out.save('assets/art/thame-2000.webp', quality=78, method=6)


if __name__ == '__main__':
    view()
