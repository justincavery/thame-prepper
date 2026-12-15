"""Axonometric studies for the three independently moving floors of the Chiltern."""

from math import cos, pi, sin

import pen
from pen import (
    blend,
    clip,
    cream,
    dot,
    grad,
    hatch,
    ink,
    line,
    oval,
    pick,
    pop,
    random,
    rnd,
    seg,
    shape,
    start,
)

wall = '#d4cdb0'
sage = '#a1aa87'
celadon = '#c2c7af'
lichen = '#879574'
pale = '#ece6cf'
white = '#faf4df'
green = '#354b3c'
pen_ink = '#203b30'
red = '#a07550'
gold = '#bc965f'
honey = '#d8b27b'
wood = '#b69c71'
steel = '#819084'
dark = '#2c4239'
width = 476
depth = 240


def pt(x, y, z):
    return 285 + 0.96 * x - 0.93 * y, 125 + 0.2 * x + 0.26 * y - z


def chain(points, c=pen_ink, lw=1, a=1):
    line([pt(*p) for p in points], c, lw, a)


def draw_face(points, base, lw=1, texture=None, edge=pen_ink):
    coords = [pt(*p) for p in points]
    shape(coords, base, edge, lw)
    if texture:
        step, angle = texture
        clip(coords)
        xs, ys = zip(*coords)
        hatch(min(xs) - 1, min(ys) - 1, max(xs) - min(xs) + 2, max(ys) - min(ys) + 2, step, pen_ink, 0.55, angle, 0.59)
        pop()


def block(x, y, z, w, d, h, c=pale, shade=0.14, lw=1, top=None, texture=None):
    a, b, k = x + w, y + d, z + h
    draw_face([(x, b, z), (a, b, z), (a, b, k), (x, b, k)], c, lw, texture)
    draw_face(
        [(a, y, z), (a, b, z), (a, b, k), (a, y, k)], blend(c, pen_ink, shade), lw, (3.5, 0.87) if texture else None
    )
    if h or top:
        draw_face([(x, y, k), (a, y, k), (a, b, k), (x, b, k)], top or blend(c, white, 0.49), lw)


def cyl(x, y, z, r, h, c=wall, lw=0.93):
    u, v = pt(x, y, z)
    a = 0.34 * r
    if h:
        shape(
            [(u - r, v - h), (u - r, v), (u - r, v + a * 1.35, u + r, v + a * 1.35, u + r, v), (u + r, v - h)],
            grad(u - r, v, u + r, v, blend(c, white, 0.24), c, blend(c, pen_ink, 0.27)),
            pen_ink,
            lw,
        )
    oval(u, v - h, r, a, blend(c, white, 0.45), pen_ink, lw)


def floor():
    block(0, 0, -18, width, depth, 16, wall, 0.36, 1.9, top=wall, texture=(3.6, -1))
    block(0, 0, -5, width, depth, 5, white, lw=1.5)
    for i in range(19):
        yy = i * 13
        chain([(0, yy, 0), (width, yy, 0)], ink, 0.64, 0.59)
        for j in range(5):
            xx = 99 * j + 19 * (i % 4)
            chain([(xx, yy, 0), (xx, yy + 13, 0)], ink, 0.6, 0.51)
    for xx in (5, 60, 120, 180, 240, 300, 360, 420, 469):
        u, v = pt(xx, depth, -11)
        dot(u, v, 1.72, dark)
        dot(u - 0.38, v - 0.35, 0.72, white)
    for yy in (11, 65, 122, 178, 231):
        u, v = pt(width, yy, -11)
        dot(u, v, 1.62, green)


def walls(c=pale):
    block(0, 0, 0, width, 12, 100, c, 0.12, 1.8)
    block(0, 0, 0, 12, depth, 100, c, 0.18, 1.8)
    block(0, 0, 96, width, 14, 6, white, 0.11, 1.3, top=wall)
    block(0, 0, 96, 14, depth, 6, white, 0.22, 1.3, top=wall)
    block(12, 13, 0, 3, 226, 9, wood, lw=0.94)
    block(12, 12, 0, width - 12, 4, 9, wood, lw=0.94)
    for xx in range(19, 470, 11):
        chain([(xx, 12, 9), (xx, 12, 96)], dark, 0.46, 0.54)
    for yy in range(19, 240, 11):
        chain([(12, yy, 9), (12, yy, 96)], dark, 0.47, 0.47)
    block(width - 10, 15, 0, 10, 224, 6, c, lw=1.37)
    block(12, 231, 0, width - 12, 9, 6, c, lw=1.37)
    for xx in (13, 276, 457):
        block(xx, 12, 0, 8, 7, 93, wall, lw=1.06, texture=(3.8, 0.74))
    for yy in (154, 222):
        block(12, yy, 0, 9, 7, 93, wall, lw=1.12)


def pane(x, y, z, w, d, h, c):
    block(x, y, z, w, d, h, c, lw=0.94)
    for i in range(1, 7):
        a, b = w * i / 7, d * i / 7
        chain([(x + a, y + b, z), (x + a, y + b, z + h)], green, 0.64)
    for i in range(5):
        h0 = h * i / 5
        chain([(x, y, z + h0), (x + w, y + d, z + h0)], green, 0.74)


def topiary(x, y, h):
    u, v = pt(x, y, 0)
    oval(u, v, 22, 7, wall, pen_ink, 0.47)
    cyl(x, y, 0, 13, 16, wood)
    cyl(x, y, 12, 15, 4, wall)
    cyl(x, y, 15, 1.9, h * 0.75, dark)
    for k in range(5):
        vs = v - 24 - k * h / 6
        w = 16 - k * 2.7
        oval(u, vs, w, h / 6, lichen, pen_ink, 0.59)
        for i in range(34):
            a = rnd(0, pi * 2)
            r = random() ** 0.59
            xx = u + w * cos(a) * r
            yy = vs + h / 6 * sin(a) * r
            seg(xx, yy, xx + 1.82, yy - 2.42, pick([dark, green, sage, white]), rnd(0.42, 1.02), 0.84)


def orangery(x, y, z, w, d, h):
    frame = green
    glass = '#d6dfcd'
    block(x - 4, y - 4, z, w + 8, d + 8, 8, wall, texture=(3.33, -0.74))
    block(x, y, z + 8, w, d, h - 8, glass, 0.11, 1.43)
    # The lift, with a split glazed door.
    for j in range(3):
        chain([(x, y + d, z + 16 + j * 18), (x + w, y + d, z + 16 + j * 18), (x + w, y, z + 16 + j * 18)], frame, 1.35)
    for i in range(16):
        xx = x + i * w / 15
        chain([(xx, y + d, z + 8), (xx, y + d, z + h)], frame, 1.42)
        if i % 3 == 0:
            chain([(xx + 1, y + d, z + 8), (xx + 1, y + d, z + h)], frame, 0.74)
    for i in range(9):
        yy = y + i * d / 8
        chain([(x + w, yy, z + 8), (x + w, yy, z + h)], frame, 1.31)
    for xx in (x, x + w):
        for yy in (y, y + d):
            cyl(xx, yy, 7, 2.1, h - 6, frame)
    for i in range(2):
        xx = x + w / 2 - 24 + 24 * i
        block(xx, y + d + 1, z + 5, 24, 3, h - 6, white, lw=1.3)
        pane(xx + 2, y + d + 5, z + 18, 20, 0, h - 22, celadon)
        u, v = pt(xx + 20 - i * 16, y + d + 6, 25)
        dot(u, v, 1.61, gold)
    ridge = h + 34
    roof_sides = [
        [(x, y, h), (x + w, y, h), (x + w, y + d / 2, ridge), (x, y + d / 2, ridge)],
        [(x, y + d, h), (x + w, y + d, h), (x + w, y + d / 2, ridge), (x, y + d / 2, ridge)],
        [(x + w, y, h), (x + w, y + d, h), (x + w, y + d / 2, ridge)],
    ]
    for i, side in enumerate(roof_sides):
        draw_face(side, [wall, glass, celadon][i], 1.46, texture=(6, -0.83) if i == 2 else None)
    for i in range(16):
        xx = x + w * i / 15
        chain([(xx, y + d, h), (xx, y + d / 2, ridge)], frame, 1.27)
    for j in range(4):
        chain(
            [(x, y + d * 0.5 + d * j / 8, ridge - j * 8.5), (x + w, y + d * 0.5 + d * j / 8, ridge - j * 8.5)],
            frame,
            0.92,
        )
    for i in range(11):
        xx = x + i * w / 10
        cyl(xx, y + d / 2, ridge, 1, 6 if i not in (0, 10) else 17, green)
        u, v = pt(xx, y + d / 2, ridge + 8 if i not in (0, 10) else ridge + 19)
        dot(u, v, 1.84, green)
    for j in range(3):
        block(x + w / 2 - 34 - j * 5, y + d + 5 + j * 7, 0, 68 + j * 10, 8, 6 - j * 2, pale, lw=0.81)


def seat(x, y, z):
    for j in (0, 56):
        for k in (0, 15):
            cyl(x + j, y + k, z, 1.2, 12, green)
        cyl(x + j, y, z + 12, 1.1, 14, green)
    for i in range(4):
        block(x - 2, y + i * 4, z + 12, 60, 3.8, 1.8, wood, lw=0.86)
    for i in range(3):
        block(x - 2, y, z + 17 + 4 * i, 60, 1.7, 3.7, wood, lw=0.8)


def garden():
    block(0, 0, -21, width, depth, 17, wood, 0.21, 1.62, top=sage, texture=(4, -0.78))
    block(0, 0, -5, width, depth, 6, sage, 0.12, 1.21, top=celadon)
    for j in range(10):
        xx = j * 47.6
        draw_face(
            [(xx, 0, 1), (xx + 47.6, 0, 1), (xx + 47.6, 240, 1), (xx, 240, 1)],
            celadon if j % 2 else '#b6bf9e',
            0.31,
            edge=('#425239', 0.32),
        )
    for i in range(1400):
        xx, yy = rnd(0, 475), rnd(0, 239)
        u, v = pt(xx, yy, 1)
        seg(u, v, u + rnd(0.22, 3), v - rnd(0.23, 2.3), pick([green, white, sage]), 0.72, 0.69)
    for j in range(4):
        block(124, 150 + j * 21, 1, 86, 20, 1, wall, lw=0.64, top=pale)
    for i in range(9):
        xx = 35 + i * 50
        topiary(xx, 23, rnd(30, 46))
    topiary(41, 62, 36)
    orangery(72, 49, 1, 190, 103, 54)
    for i in (84, 248):
        topiary(i, 169, 48)
    for yy in (46, 127):
        block(317, yy, 1, 122, 54, 10, wood, lw=1.18, top=wall, texture=(4, 0.97))
        block(321, yy + 3, 11, 114, 48, 1, green, lw=0.81, top=lichen)
        for j in range(4):
            for i in range(7):
                x0 = 330 + i * 15
                y0 = yy + 10 + j * 11
                u, v = pt(x0, y0, 14)
                for k in range(5):
                    oval(
                        u + (k - 2) * 1.57,
                        v - 2.2,
                        2.41,
                        6.1,
                        pick([celadon, lichen, sage, wall]),
                        ink,
                        0.61,
                        theta=(k - 2) * 0.61,
                    )
    seat(344, 200, 1)
    for xx, yy in ((41, 129), (41, 191), (448, 210)):
        topiary(xx, yy, 36)


def panel(x, w):
    block(x, 16, 6, w, 14, 83, wood, lw=1.27)
    for i in range(5):
        h = 10 + i * 15
        xx = x + 3
        while xx < x + w - 5:
            ww = rnd(2, 5)
            bh = rnd(8, 14)
            u, v = pt(xx, 30, h)
            c = pick([wood, wall, gold, green, lichen, red, celadon])
            shape([(u, v), (u + ww, v + ww * 0.2), (u + ww, v - bh + ww * 0.2), (u, v - bh)], c, ink, 0.68)
            seg(u + 0.36, v - bh + 2, u + ww - 0.4, v - bh + 2.6, white, 0.7)
            xx += ww
        block(x - 1, 31, h - 2, w + 2, 2, 2, wall, lw=0.84)
    block(x - 2, 14, 89, w + 4, 20, 3, pale, lw=1)
    for xx in (x, x + w / 2, x + w):
        block(xx, 30, 5, 3, 3, 84, wood, lw=0.88)


def couch(x, y, w, d, rotation=False):
    for xx in (x + 3, x + w - 5):
        for yy in (y + 3, y + d - 5):
            cyl(xx, yy, 0, 2, 5, wood)
    block(x, y, 5, w, d, 12, sage, lw=1.28)
    if rotation:
        block(x, y, 8, 7, d, 29, lichen, lw=1.32)
        for i in range(4):
            block(x + 8, y + 5 + i * (d - 10) / 4, 16, w - 7, (d - 10) / 4 - 1, 4, celadon, lw=1.09)
        for yy in (y, y + d - 8):
            block(x, yy, 7, w, 9, 20, lichen, lw=1.37)
    else:
        block(x, y, 6, w, 9, 30, lichen, lw=1.3)
        for i in range(3):
            block(x + 5 + i * (w - 10) / 3, y + 10, 16, (w - 10) / 3 - 1, d - 8, 5, celadon, lw=1.07)
            block(x + 7 + i * (w - 12) / 3, y + 8, 20, (w - 11) / 3, 7, 14, sage, lw=1)
        for xx in (x, x + w - 8):
            block(xx, y, 7, 9, d, 21, lichen, lw=1.32)


def lamp(x, y, z=0):
    cyl(x, y, z, 8, 3, wood)
    cyl(x, y, z + 3, 1.3, 53, gold)
    u, v = pt(x, y, z + 58)
    shape(
        [(u - 8, v - 10), (u + 8, v - 10), (u + 15, v + 9), (u + 10, v + 15, u - 10, v + 15, u - 15, v + 9)],
        honey,
        ink,
        1.03,
    )
    for j in range(7):
        seg(u - 7.5 + j * 2.5, v - 10, u - 13 + j * 4.4, v + 10, green, 0.48)
    oval(u, v - 10, 8, 2.4, white, ink, 1.04)


def bureau(x, y):
    for xx in (x + 3, x + 83):
        for yy in (y + 3, y + 38):
            cyl(xx, yy, 0, 2, 32, wood)
    block(x, y, 31, 86, 42, 4, wood, lw=1.36)
    block(x + 10, y + 9, 35, 7, 5, 10, steel, lw=0.94)
    block(x - 1, y + 11, 41, 38, 5, 25, steel, lw=1)
    draw_face([(x + 2, y + 16, 43), (x + 34, y + 16, 43), (x + 34, y + 16, 64), (x + 2, y + 16, 64)], green, 1)
    block(x + 7, y + 24, 35, 25, 9, 1, white, lw=0.72)
    block(x + 58, y + 10, 35, 20, 12, 6, celadon, lw=0.91)
    for k in (0, 15):
        cyl(x + 60 + k, y + 12, 41, 0.74, 12, ink)
    for i in range(3):
        u, v = pt(x + 61 + i * 4, y + 22, 38)
        dot(u, v, 1.12, green)
    for xx in (x + 9, x + 34):
        for yy in (y + 40, y + 59):
            cyl(xx, yy, 0, 1.3, 17, wood)
    block(x + 8, y + 39, 17, 28, 21, 4, celadon, lw=0.98)
    block(x + 8, y + 59, 18, 28, 3, 20, sage, lw=1.11)


def steel_door(y):
    block(13, y, 0, 9, 65, 84, steel, lw=1.54)
    block(22, y + 4, 2, 2, 57, 79, celadon, lw=1.17)
    for yy in (y + 8, y + 56):
        for zz in (9, 17, 25, 33, 41, 49, 57, 65, 73):
            u, v = pt(25, yy, zz)
            dot(u, v, 1.52, green)
    u, v = pt(25, y + 32, 43)
    oval(u, v, 14, 17, wall, ink, 1.93, theta=0.19)
    for i in range(6):
        seg(u, v, u + 14 * cos(i * pi / 3), v + 16 * sin(i * pi / 3), pen_ink, 1.53)
    dot(u, v, 4.87, green)
    dot(u, v, 2.1, honey)
    for zz in (8, 63):
        block(22, y - 2, zz, 5, 8, 11, wall, lw=0.93)


def chamber():
    floor()
    walls(c=wall)
    steel_door(53)
    panel(32, 105)
    panel(219, 84)
    # Framed landscape and fireplace at the centre.
    block(144, 14, 0, 66, 21, 48, wall, lw=1.27, texture=(4, -0.78))
    block(141, 16, 46, 72, 22, 6, white, lw=1.17)
    block(153, 35, 0, 49, 1, 34, green, lw=1, texture=(3, 0.95))
    block(137, 35, 0, 82, 12, 4, wall)
    for j in range(6):
        u, v = pt(157 + j * 7.5, 37, 5)
        shape([(u - 4, v), (u + 2, v - rnd(9, 24)), (u + 6, v)], honey, ink, 0.61)
    block(151, 13, 58, 50, 5, 31, gold)
    draw_face([(156, 18, 61), (197, 18, 61), (197, 18, 86), (156, 18, 86)], celadon, 0.82, (5, 0.86))
    # Persian rug, book table, decanter, two champagne flutes.
    for j, c in enumerate([red, wall, sage, white, gold, pale]):
        d = j * 3
        draw_face([(64 + d, 61 + d, 1), (286 - d, 61 + d, 1), (286 - d, 213 - d, 1), (64 + d, 213 - d, 1)], c, 0.72)
    for j in range(11):
        for i in range(5):
            x1 = 90 + j * 17
            y1 = 88 + i * 23
            draw_face(
                [(x1 - 9, y1, 1), (x1, y1 - 9, 1), (x1 + 9, y1, 1), (x1, y1 + 9, 1)],
                honey if (i + j) % 2 == 0 else wall,
                0.36,
            )
    lamp(48, 68)
    couch(78, 57, 110, 41)
    couch(52, 113, 41, 86, True)
    cyl(164, 151, 1, 19, 3, wood)
    cyl(164, 151, 5, 5, 18, wood)
    cyl(164, 151, 21, 44, 4, wood)
    cyl(163, 148, 25, 5, 12, green)
    cyl(163, 148, 37, 2, 7, honey)
    for xx in (143, 182):
        cyl(xx, 149, 25, 3, 1)
        cyl(xx, 149, 26, 0.55, 6)
        cyl(xx, 149, 32, 2.2, 9, honey)
    couch(218, 108, 66, 45)
    lamp(279, 63)
    block(313, 12, 1, 6, 191, 91, wall, lw=1.19, texture=(3, -0.88))
    block(311, 12, 90, 10, 196, 5, white, lw=1.2)
    for j in range(4):
        chain([(318, 19 + j * 41, 10), (318, 19 + j * 41, 86)], green, 0.65)
    # Gigabit study and a narrow stair to the orangery.
    bureau(345, 49)
    for j in range(12):
        block(364, 119 + j * 8, 0, 83, 8, 87 - j * 7.05, pale, lw=1.08)
        if j % 2 == 0:
            cyl(364, 124 + j * 8, 87 - j * 7.05, 0.86, 22, ink)
            cyl(447, 124 + j * 8, 87 - j * 7.05, 0.86, 22, ink)
    for xx in (364, 447):
        chain([(xx, 124, 109), (xx, 204, 38.5)], green, 2.26)


def racks(x, y, w):
    block(x, y, 2, w, 20, 83, wood, lw=1.45)
    for j in range(7):
        for i in range(int(w / 11)):
            xx = x + 7 + i * 10.91
            u, v = pt(xx, y + 21, 10 + j * 10.6)
            oval(u, v, 4.7, 4.74, green, ink, 0.84)
            oval(u - 0.87, v + 0.62, 2.3, 2.36, honey, ink, 0.56)
            dot(u - 1.42, v - 0.16, 0.86, white)
    for j in range(8):
        block(x, y + 21, 4 + j * 10.6, w, 1.6, 1.55, wood, lw=0.86)
    for i in range(5):
        block(x + i * (w - 3) / 4, y + 22, 3, 3, 4, 79, wood, lw=0.86)
    block(x - 2, y - 2, 84, w + 4, 26, 4, wall, lw=1.25)


def cask(x, y, r):
    cyl(x, y, 0, r, 43, wood)
    for j in range(6):
        u, v = pt(x, y, 0)
        seg(
            u + r * 0.95 * cos(pi * j / 6),
            v + 0.3 * r * sin(pi * j / 6),
            u + r * 0.95 * cos(pi * j / 6),
            v + 0.3 * r * sin(pi * j / 6) - 41,
            ink,
            0.63,
        )
    for z in (5, 13, 33, 40):
        u, v = pt(x, y, z)
        line([(u - r, v), (u - r, v + 0.43 * r, u + r, v + 0.43 * r, u + r, v)], pen_ink, 1.93)
    cyl(x, y, 42, r + 1, 2, wall)
    cyl(x, y, 44, r - 3, 0, wood)
    u, v = pt(x, y, 44)
    dot(u + 3, v, 1.67, green)


def fridge(x, y):
    block(x, y, 0, 66, 43, 83, steel, lw=1.4)
    block(x + 3, y + 44, 4, 59, 2, 75, pale, lw=1.16)
    block(x + 8, y + 46, 10, 49, 1, 62, green, lw=0.96)
    for i in range(2):
        for j in range(5):
            cyl(x + 22 + i * 21, y + 49, 13 + j * 11.4, 8, 6, wall if j % 2 else sage, 0.83)
    for j in range(5):
        chain([(x + 8, y + 47, 12 + j * 11.4), (x + 58, y + 47, 12 + j * 11.4)], cream, 1.1)
    block(x + 57, y + 47, 35, 2.5, 3, 19, white, lw=0.92)


def reserves():
    floor()
    walls(white)
    steel_door(130)
    for xx in (34, 154):
        racks(xx, 18, 111)
    for xx in (31, 88, 146):
        for yy in (91, 157):
            cask(xx + 17, yy, 23)
    for xx in (218, 245):
        cyl(xx, 141, 0, 12, 55, steel)
        cyl(xx, 141, 55, 8, 6, wall)
        cyl(xx, 141, 61, 2, 14, green)
    chain([(218, 141, 72), (218, 66, 72), (218, 30, 72)], ink, 2)
    # The double-skin temperature-controlled reserve.
    block(269, 15, 0, 11, 207, 100, wall, lw=1.24, texture=(3, -0.9))
    block(267, 15, 98, 15, 209, 5, white, lw=1.13)
    for yy in (56, 128, 165, 208):
        block(280, yy, 4, 4, 5, 88, white, lw=0.77)
    for xx in (298, 380):
        fridge(xx, 21)
    for i in range(2):
        for j in range(2):
            x, y = 311 + i * 69, 112 + j * 51
            block(x, y, 0, 61, 44, 28, wood, lw=1.17, top=wall)
            block(x + 4, y + 4, 28, 53, 36, 1, green, lw=0.65, top=lichen)
            for k in range(4):
                for m in range(2):
                    cyl(x + 10 + k * 13, y + 11 + m * 15, 29, 5.32, 7, green)
                    cyl(x + 10 + k * 13, y + 11 + m * 15, 36, 2.52, 6, gold)
            for yy in (5, 15, 23):
                chain([(x, y + 44, yy), (x + 61, y + 44, yy), (x + 61, y, yy)], green, 0.67)
            block(x + 12, y + 44, 9, 35, 1, 10, wall, lw=0.83)


def render():
    for name, scene in [('orangery', garden), ('club', chamber), ('reserve', reserves)]:
        start(800, 320, 2.6, 'Chiltern ' + name)
        scene()
        image = pen.finish(False)
        pen.publish(image, 'plan-' + name, [800, 1440], quality=85, step=17)


if __name__ == '__main__':
    render()
