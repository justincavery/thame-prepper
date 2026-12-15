"""The upper half of the first plate, the grounds of the Society."""

import itertools
import math
import random as rng
from math import cos, pi, sin

import pen
from pen import (
    box,
    clip,
    cream,
    dot,
    grad,
    hatch,
    ink,
    line,
    mask,
    oval,
    pick,
    pop,
    push,
    random,
    rnd,
    seg,
    shape,
    waver,
)

shadow = '#1f3229'
green = ['#1e3229', '#2c4735', '#445a3a', '#6a7947', '#8b934f', '#b7b568', '#d8c77a']
yew = ['#172f29', '#263d2d', '#304e39', '#405b3b', '#607540', '#829153', '#b0af60']
sage = ['#334533', '#4d6549', '#74804d', '#8f9958', '#acac69', '#cbba7a', '#dfcf96']
flowers = ['#dbc1aa', '#bb6658', '#f4e3bf', '#bbc1c8', '#a08eaf', '#c7adbf']


def leaf_patch(x, y, w, h, tone=0, pal=green, sz=1, outline=True):
    # Rolling masses, with a lightly stippled canopy on the sunlit edges.
    j = min(5, max(0, tone))
    rings = 23
    pts = []
    for i in range(rings):
        theta = 2 * pi * i / rings
        d = rnd(0.79, 1.10)
        pts.append((x + d * w * cos(theta), y + d * h * sin(theta)))
    shape(
        pts,
        grad(x - w * 0.4, y - h, x + w * 0.25, y + h, pal[min(j + 2, 6)], pal[j + 1], pal[j]),
        (ink, 0.52) if outline else None,
        0.7,
    )
    for k in range(int(w * h / (5.4 * sz * sz))):
        theta = rnd(0, 2 * pi)
        d = random() ** 0.43
        xx = x + cos(theta) * d * w
        yy = y + sin(theta) * d * h
        shade = 1.25 - d * (1.46 * sin(theta) + 0.65 * cos(theta))
        m = max(0, min(6, j + round(shade + rnd(-1.3, 1.3))))
        leaf = pal[m]
        a = rnd(-1.55, 1.55)
        l = rnd(1.05, 3.8) * sz
        if k % 4 == 0:
            line([(xx - l * 0.6, yy), (xx, yy - l * 0.62), (xx + l * 0.85, yy + l * 0.2)], leaf, 0.82 * sz, 0.91)
        elif k % 6 == 0:
            seg(xx, yy, xx + l * 0.56, yy + l, pal[max(0, m - 2)], 0.55 * sz, 0.8)
        else:
            oval(xx, yy, l, l * rnd(0.25, 0.68), leaf, a=0.94, theta=a)
    for i in range(int(w * 0.63 / sz)):
        t = rnd(0, 2 * pi)
        xx = x + cos(t) * rnd(0.84, 1.14) * w
        yy = y + sin(t) * rnd(0.84, 1.12) * h
        j2 = min(6, max(0, j + round(1.35 - sin(t) - cos(t) * 0.5 + rnd(-1.3, 1.3))))
        oval(xx, yy, rnd(0.5, 2.4) * sz, rnd(0.6, 1.5) * sz, pal[j2], a=0.95, theta=t)


def branch(segm, wide):
    for w, c, offset in [
        (wide + 1, ink, 0),
        (wide, '#5b5136', 0),
        (wide * 0.5, '#8a7652', -0.16),
        (wide * 0.14, '#dbc491', -0.32),
    ]:
        line([tuple(s + wide * offset for s in p) for p in segm], c, w, 0.9)
    for start, finish in itertools.pairwise(segm):
        if wide < 1.6:
            continue
        sx, sy = start[-2:]
        tx, ty = finish[-2:]
        for j in range(int(wide * 1.35)):
            dx = rnd(-wide * 0.47, wide * 0.47)
            u = rnd(0, 0.84)
            v = u + rnd(0.08, 0.27)
            seg(
                sx * (1 - u) + tx * u + dx,
                sy * (1 - u) + ty * u,
                sx * (1 - v) + tx * v + dx + rnd(-0.9, 0.9),
                sy * (1 - v) + ty * v,
                ink,
                0.61,
                0.8,
            )


def oak(x, y, s, flip=1, pal=green):
    push(x, y, s * flip, sy=s)
    # A trunk which forks early, with opposing, sagging boughs.
    crown = [
        (-86, -188, 50, 44),
        (-51, -238, 50, 46),
        (1, -262, 54, 57),
        (58, -221, 55, 42),
        (88, -196, 48, 42),
        (-23, -187, 88, 68),
        (36, -165, 62, 47),
        (-99, -143, 37, 29),
        (95, -143, 32, 28),
    ]
    for xx, yy, w, h in crown:
        leaf_patch(xx, yy, w * 0.89, h * 0.82, 0, pal, 1.44)
    shape(
        [
            (-31, 0),
            (-14, -6, -10, -42, -13, -62),
            (-16, -101, -39, -105, -57, -132),
            (-12, -99, -28, -125, -8, -136),
            (-2, -160, -21, -183, -26, -204),
            (8, -181),
            (1, -142, 4, -144, 54, -185),
            (31, -145),
            (9, -139, 1, -101, 8, -89),
            (7, -80, 47, -104, 49, -109),
            (34, -85, 7, -73, 9, -59),
            (8, -43, 12, -11, 29, -1),
        ],
        grad(-18, 0, 10, 0, '#bea375', '#86714f', '#504830', '#29352b'),
        ink,
        1.4,
    )
    for i in range(36):
        xx = rnd(-15, 12)
        a = rnd(0.3, 1)
        line(
            [(xx * 1.55, rnd(-10, 1)), (xx - 0.2, -39 * a, xx + rnd(-3, 4), -46 * a, xx - 3, -82 * a)],
            pick([ink, ink, '#877353', '#e4c995']),
            rnd(0.35, 1.1),
            rnd(0.36, 0.9),
        )
    branches = [
        [(0, -65), (-33, -105), (-62, -115), (-93, -136), (-101, -161)],
        [(-2, -95), (-30, -140), (-56, -153), (-70, -200), (-101, -225)],
        [(-3, -102), (13, -143), (59, -168), (75, -194), (83, -224)],
        [(0, -87), (28, -105), (59, -121), (95, -124), (111, -160)],
        [(-5, -123), (-33, -181), (-27, -229), (-54, -257)],
        [(-6, -146), (18, -201), (19, -230), (34, -256)],
    ]
    for b in branches:
        for i in range(len(b) - 1):
            branch([b[i], b[i + 1]], 8.1 - i * 2.35)
            xx, yy = b[i + 1]
            for _ in range(3):
                dx, dy = rnd(-36, 36), rnd(-41, -6)
                branch([(xx, yy), (xx + dx * 0.74, yy + dy * 0.5), (xx + dx, yy + dy)], rnd(0.65, 1.8))
    clusters = []
    for xx, yy, w, h in crown:
        for i in range(12):
            t = rnd(0, 2 * pi)
            r = random() ** 0.57
            cx = xx + cos(t) * w * r
            cy = yy + sin(t) * h * r
            sz = rnd(0.47, 1.20)
            tone = round(-0.5 + (-cy - 120) / 94 + (xx - cx) / w * 0.9 + (yy - cy) / h * 0.9 + rnd(-0.7, 1.35))
            clusters.append((cx, cy, rnd(18, 30) * sz, rnd(10, 25) * sz, tone))
    clusters.sort(key=lambda i: -i[1] - 0.1 * i[0])
    for xx, yy, w, h, tone in clusters:
        leaf_patch(xx, yy, w, h, tone, pal, 1.06)
    for i in range(41):
        xx, yy, w, h = pick(crown)
        t = rnd(0, 2 * pi)
        cx = xx + cos(t) * (w + 3)
        cy = max(-301, yy + sin(t) * (h + 1))
        line([(xx, yy), (cx + 1, cy + 3), (cx, cy)], ink, 0.82)
        leaf_patch(cx, cy, rnd(6, 13), rnd(5, 12), rng.randint(0, 3), pal, 0.78)
    for i in range(22):
        leaf_patch(rnd(-53, 65), rnd(-173, -113), rnd(6, 16), rnd(6, 11), rng.randint(0, 2), pal, 0.84)
    pop()


def cypress(x, y, s):
    push(x, y, s)
    branch([(1, 0), (-2, -80), (3, -137), (2, -179)], 3)
    for i in range(30):
        cy = -30 - i * 5.25
        w = (24 - abs(cy + 91) * 0.206) * rnd(0.8, 1.2)
        leaf_patch(rnd(-4, 4), cy, w, rnd(10, 21), rng.randint(0, 2), yew, 0.96)
    pop()


def garden_cloud(x, y, s, opacity=1):
    push(x, y, s)
    tops = [
        (-140, 2),
        (-123, -4),
        (-107, -2),
        (-96, -12),
        (-80, -11),
        (-64, -14),
        (-54, -20),
        (-43, -14),
        (-38, -24),
        (-26, -27),
        (-22, -36),
        (-12, -39),
        (3, -44),
        (18, -38),
        (25, -29),
        (31, -27),
        (33, -16),
        (42, -23),
        (51, -24),
        (66, -15),
        (74, -5),
        (87, -7),
        (94, -2),
        (110, -1),
        (129, 4),
    ]
    path0 = waver(tops, 1.2, 3.1)
    shape(path0, grad(0, -39, 0, 8, ('#eee4c6', 0.06), ('#bfbd9b', 0.15), ('#f0e2c4', 0.36)), a=opacity)
    line(path0, '#8b917c', 0.67, 0.67 * opacity)
    for _ in range(26):
        xx = rnd(-104, 98)
        yy = rnd(1, 11)
        line([(xx, yy), (xx + rnd(7, 53), yy + rnd(-0.7, 0.7))], '#777f70', rnd(0.37, 0.84), rnd(0.24, 0.56) * opacity)
    for _ in range(37):
        xx = rnd(-70, 62)
        yy = rnd(-29 + abs(xx) * 0.42, 0)
        line([(xx, yy), (xx + 4, yy - 3, xx + 9, yy - 3, xx + rnd(9, 16), yy + 0.3)], '#858373', 0.45, 0.49 * opacity)
    pop()


def swallow(x, y, s, theta=0):
    push(x, y, s, theta)
    shape(
        [
            (-15, -4),
            (-10, -5, -3, -4, -1, -1),
            (4, -4, 9, -6, 16, -4),
            (6, -4, 4, -1, 1, 1),
            (3, 3),
            (0, 2),
            (-2, 3),
            (-1, 0.5),
            (-5, -3, -10, -3, -15, -4),
        ],
        ink,
        ink,
        0.52,
    )
    pop()


def village(x, y, s=1):
    push(x, y, s)
    for i in range(23):
        xx, yy = rnd(-108, 108), rnd(-18, 24)
        w = rnd(9, 21)
        box(xx, yy, w, 9, '#c7bf93', '#7d8065', 0.7)
        shape(
            [(xx - 1, yy), (xx + w * 0.25, yy - 5), (xx + w * 0.7, yy - 5), (xx + w + 1, yy)],
            pick(['#ac7755', '#776a51', '#7c7362', '#8a7358']),
        )
        for j in range(3):
            box(xx + w * (j + 0.5) / 3, yy + 1, w * 0.12, 3, '#69654e')
    shape([(-25, 0), (-25, -22), (-4, -28), (26, -31), (34, -17), (34, -6)], '#c9b58e', '#646852', 0.8)
    shape([(-26, -21), (-18, -31), (26, -31), (34, -20)], '#687269')
    box(1, -64, 21, 55, '#cebf9c', '#4f5c50', 1)
    box(16, -64, 6, 56, '#908664')
    for xx in (3, 7, 11, 18):
        box(xx, -57, 2, 11, '#677261', r=0.8)
    box(-1, -62, 25, 2, '#766e58')
    for i in range(5):
        box(i * 5, -66, 3, 4, '#948864')
    for xx in (0, 15, 21):
        shape([(xx - 1, -62), (xx, -76), (xx + 2, -63)], '#4c5d53', '#586159', 0.7)
        seg(xx, -62, xx, -18, '#7c7357', 1)
    dot(9, -38, 3.3, '#6f6850')
    dot(9, -38, 2.4, '#cdc08e')
    for xx in (-20, -15, -10, 26, 30):
        box(xx, -18, 2, 6, '#696f5c', r=0.9)
    pop()


def countryside():
    # The chalk hills fade out into the paper at the edge of the print.
    for x, y, s in [(299, 194, 1.08), (411, 129, 0.75), (856, 173, 1.23), (993, 211, 1.05), (230, 269, 0.8)]:
        garden_cloud(x, y, s, 0.65)
    for x, y, s, a in [
        (248, 134, 0.86, 0.27),
        (283, 112, 0.95, -0.22),
        (295, 151, 0.62, 0.06),
        (851, 93, 0.78, 0.26),
        (883, 74, 0.56, -0.11),
        (911, 88, 0.43, 0.3),
    ]:
        swallow(x, y, s, a)
    pen.ctx.push_group()
    for j, c in enumerate(['#c5c6a9', '#bfc19b', '#a5aa7d', '#909962', '#7b895b']):
        yy = 305 + j * 21
        pts = [
            (
                x,
                yy
                + 15 * sin(x * 0.016 + j * 4)
                + 7 * cos(x * 0.011 + j * 2)
                + 7 * sin(x * 0.04 + j * 2)
                + 48 * max(0, (abs(x - 600) - 437) / 143),
            )
            for x in range(26, 1180, 8)
        ]
        pts = waver(pts, 1, 3)
        shape(
            pts + [(1135, 451), (74, 451)],
            grad(0, yy - 27, 0, yy + 48, (c, 0.84), (c, 0.59), ('#ddd1a2', 0.2)),
            ('#677458', 0.55),
            0.64,
        )
        for i in range(245):
            xx, cy = pick(pts)
            if xx < 53 or xx > 1158:
                continue
            if j < 2:
                seg(xx, cy + 4, xx + rnd(5, 16), cy + 5, '#687864', 0.48, 0.46)
            else:
                oval(xx, cy, rnd(1, 5), rnd(2, 7), pick([c, '#71805c', '#69765a', '#8e996a']), a=0.65)
        if j == 2:
            village(87, 382, 0.87)
            village(1109, 395, 0.5)
    for i in range(55):
        x = rnd(64, 1140)
        if 363 < x < 836:
            continue
        y = rnd(372, 417)
        w = rnd(8, 38)
        leaf_patch(x, y, w, rnd(8, 30), rng.randint(0, 3), sage, 0.95)
    pen.ctx.pop_group_to_source()
    pen.ctx.mask(grad(23, 0, 1177, 0, (ink, 0), (ink, 1), ink, ink, ink, ink, ink, ink, ink, ink, (ink, 0)))
    for x, y, s in [
        (269, 421, 1),
        (300, 413, 0.87),
        (927, 405, 0.94),
        (1041, 407, 0.9),
        (960, 428, 0.68),
        (249, 433, 0.65),
    ]:
        cypress(x, y, s)
    oak(1005, 427, 1.06, -1, yew)
    oak(218, 434, 0.84, 1, green)


def bricks(x, y, w, h, dx, dy, pal, mortar='#c4ab82', a=0.8, grain=1):
    mask(x, y, w, h)
    for i in range(1 + math.ceil(h / dy)):
        yy = y + i * dy
        for j in range(1 + math.ceil(w / dx)):
            xx = x + (j - 0.5 * (i % 2)) * dx
            if random() < 0.72:
                box(xx, yy, dx - 0.35, dy - 0.42, pick(pal), a=rnd(0.3, 0.95) * a)
            seg(xx, yy, xx + rnd(-0.22, 0.22), yy + dy, mortar, 0.56, a * 0.88)
            if grain and random() < 0.47:
                seg(xx + 1, yy + rnd(1, dy - 1), xx + rnd(3, dx), yy + dy - 1, ink, 0.51, rnd(0.13, 0.41) * a)
        seg(x, yy, x + w, yy, mortar, 0.62, a)
    pop()


def roof(left, x1, x2, right, top, bottom):
    pts = [(left, bottom), (x1, top), (x2, top), (right, bottom)]
    shape(pts, grad(0, top, 0, bottom, '#64726d', '#535f59', '#3f4a49', '#293635'), ink, 1.9)
    clip(pts)
    for i in range(14):
        yy = top + i * (bottom - top) / 14
        hh = (bottom - top) / 14
        for j in range(math.ceil((right - left) / 12) + 1):
            xx = left + 12 * j - (i % 2) * 6
            box(
                xx,
                yy,
                11.9,
                hh,
                pick(['#334647', '#7e8580', '#84928c', '#313937', '#283630', '#5e6868', '#4b5c5b']),
                a=rnd(0.19, 0.62),
            )
            seg(xx, yy, xx - 0.8, yy + hh, ink, 0.61, 0.86)
            if random() < 0.65:
                seg(xx + 1, yy + 1, xx + 10, yy + 0.7, '#dccfae', 0.56, rnd(0.14, 0.66))
        seg(left, yy, right, yy, ink, 0.75, 0.9)
    shape([(x2, top), (right - 127, bottom), (right, bottom)], '#1d2c2d', a=0.38)
    shape([(x1, top), (left + 138, bottom), (left, bottom)], '#cad3af', a=0.17)
    for xx, xx2 in [(x1, left + 137), (x2, right - 135)]:
        seg(xx, top, xx2, bottom, ink, 3.8)
        seg(xx, top, xx2, bottom, '#95917a', 1.45)
    pop()
    seg(x1 - 2, top, x2 + 2, top, ink, 4)
    seg(x1 - 2, top - 0.9, x2 + 2, top - 0.9, '#a39476', 1.8)


def chimney(x, y, s):
    push(x, y, s)
    for dx in (3, 15, 27):
        box(dx, -22, 8, 23, grad(dx, 0, dx + 8, 0, '#b66f4c', '#954d37', '#66392e'), ink, 1)
        box(dx - 1, -22, 10, 3, '#cd8957', ink, 0.8)
        box(dx, -15, 8, 2, '#d09465', ink, 0.65)
        oval(dx + 4, -22, 4.7, 1.26, '#653527', ink, 0.85)
    box(0, 0, 40, 83, '#b47656', ink, 1.4)
    bricks(0, 0, 40, 83, 9, 4, ['#b5754f', '#804735', '#a96044', '#da9064', '#b1644a'], '#dec694', 0.94)
    box(32, 0, 8, 83, '#322b26', a=0.46)
    for dy in (0, 5, 14):
        box(-3, dy, 46, 3, '#a56248', ink, 0.84)
        seg(-2, dy, 42, dy, '#dabc8c', 0.84)
        seg(0, dy + 4.4, 39, dy + 4.4, ink, 1, 0.6)
    pop()


def sash(x, y, w, h, rows=5, cols=4, dormer=False):
    if not dormer:
        shape([(x - 2, y), (x - 7, y - 10), (x + w + 7, y - 10), (x + w + 2, y)], '#e4cfaa', '#62523c', 0.75)
        for i in range(1, 8):
            seg(x + w * i / 8, y, x - 5 + (w + 10) * i / 8, y - 10, '#786246', 0.59)
        box(x + w / 2 - 3, y - 12, 6, 12, '#e5d4af', '#826445', 0.65)
    box(x - 1, y - 1, w + 3, h + 2, '#4c4434', ink, 1)
    box(x + 1.6, y + 1.4, w - 2.8, h - 1, '#eee0be', ink, 0.56)
    xx, yy = x + 4, y + 4
    ww, hh = w - 7, h - 6
    box(xx, yy, ww, hh, grad(xx, yy, xx, yy + hh, '#233236', '#526764', '#263832'), ink, 0.65)
    for i in range(cols):
        for j in range(rows):
            box(
                xx + ww * i / cols,
                yy + hh * j / rows,
                ww / cols,
                hh / rows,
                pick(['#cbd7c4', '#182724', '#b2b698', '#9fa89e', '#b3c1b4']),
                a=rnd(0.03, 0.41),
            )
    if random() < 0.67:
        for x0, d in [(xx, 1), (xx + ww, -1)]:
            shape(
                [
                    (x0, yy),
                    (x0 + ww * 0.33 * d, yy),
                    (x0 + 2 * d, yy + hh * 0.58),
                    (x0 + ww * 0.15 * d, yy + hh),
                    (x0, yy + hh),
                ],
                '#e3cfa0',
                a=0.61,
            )
    for i in range(1, cols):
        x0 = xx + ww * i / cols
        seg(x0, yy, x0, yy + hh, ink, 1.74)
        seg(x0, yy, x0, yy + hh, '#efebd8', 1.15)
    for j in range(1, rows):
        yy1 = yy + hh * j / rows
        seg(xx, yy1, xx + ww, yy1, ink, 1.66)
        seg(xx, yy1, xx + ww, yy1, '#f7ecd5', 1.1 if j != rows // 2 else 1.95)
    seg(x - 2, y + h + 5, x + w + 3, y + h + 5, '#705a3f', 2, 0.8)
    box(x - 4, y + h, w + 8, 4, '#e4d6b8', '#65583e', 0.96)
    if not dormer:
        hatch(x + w + 1.7, y + 3, 4, h - 4, 2.2, ink, 0.5, 1.2, 0.53)
        seg(x + 2, y + 2, x + w, y + 2, '#514b3d', 2, 0.7)


def dormer(x, y):
    push(x, y)
    shape([(-17, 5), (-18, -28), (1, -45), (19, -29), (26, -8), (20, 6)], '#cdb98e', ink, 1.37)
    shape([(14, -31), (22, -30), (32, 5), (16, 5)], '#5d675d', ink, 0.9)
    sash(-14, -28, 28, 33, 3, 3, True)
    shape([(-21, -28), (0, -47), (21, -28)], '#eedbb3', ink, 1.47)
    line([(-17, -29), (0, -43), (16, -29)], '#79644d', 0.87)
    seg(-20, -26, 20, -26, ink, 2)
    pop()


def portico(cx, base):
    push(cx, base)
    shape([(-78, 13), (-57, -2), (57, -2), (78, 13)], '#ccbc9a', ink)
    for i in range(4):
        w = 65 - i * 4
        box(-w, -i * 3.1 + 9, w * 2, 4, '#d8c5a1', '#645c45', 0.95)
    box(-52, -92, 104, 91, '#5f563c', ink, 1.15)
    hatch(-50, -89, 100, 86, 3, ink, 0.48, -0.9, 0.84)
    oval(0, -57, 26, 26, '#d8c096', ink, 1.2)
    oval(0, -57, 21, 21, '#2f443b', ink, 1.2)
    for i in range(6):
        a = i * pi / 5
        seg(0, -57, 20 * cos(a), -57 - 20 * sin(a), '#ddccae', 1.4)
    box(-25, -56, 50, 56, '#dccc9f', ink, 0.8)
    box(-21, -54, 42, 54, '#17372e', ink, 1)
    for x in (-17, 3):
        for yy, h in [(-50, 12), (-34, 17), (-13, 10)]:
            box(x, yy, 14, h, '#203d30', '#0a1c17', 1.55)
            line([(x, yy + h), (x, yy), (x + 14, yy)], '#889369', 1)
    seg(-22, -56, 22, -56, '#f0d7b4', 4)
    dot(0, -28, 3.9, '#bea35b')
    dot(0, -28, 2.4, ink)
    dot(1, -25, 1.28, '#ffdea4')
    box(-8, -16, 16, 2.6, '#d8ae5c', ink, 0.7)
    for x in (-45, -33, 33, 45):
        box(x - 4, -75, 8, 74, grad(x - 4, 0, x + 4, 0, '#f6ebc7', '#cbb996', '#817053'), ink, 0.76)
        for i in range(3):
            box(x - 6 - i * 0.39, -5 + i * 2.1, 12 + i * 0.78, 2.3, '#d5c09b', '#584e3f', 0.78)
            box(x - 6 - i * 0.53, -74 - i * 2.1, 12 + i * 1.06, 2.4, '#deceaa', '#514e3a', 0.72)
    box(-56, -94, 112, 15, '#decba5', ink, 1.1)
    for i in range(14):
        box(-53 + i * 8, -90, 3.5, 4, '#c0ab85', '#866d50', 0.58)
    box(-60, -96, 120, 4, '#ede2c5', ink, 1.3)
    shape([(-64, -97), (0, -120), (64, -97)], '#dfc89f', ink, 1.66)
    shape([(-50, -100), (0, -116), (50, -100)], '#a69572', '#615c43', 0.92)
    seg(-60, -96, 0, -118, '#e9ddbe', 1.84)
    oval(0, -106, 6, 5, '#d8c9a0', ink, 0.82)
    pop()


def orangery(x, y, s=1):
    push(x, y, s)
    shape([(-23, -78), (54, -136), (145, -77), (145, 0), (-23, 0)], '#ada980', ink, 1.3)
    shape([(-32, -76), (52, -143), (151, -76)], '#93a293', ink, 1.24)
    for i in range(18):
        a = -28 + i * 10
        seg(a, -78, 52 + (a - 52) * 0.28, -128, '#304536', 2)
        seg(a + 0.7, -78, 52.7 + (a - 52) * 0.28, -128, '#ecddbc', 0.92)
    seg(52, -153, 52, -131, ink, 2)
    dot(52, -154, 3, '#a78852')
    for i in range(6):
        sash(-23 + i * 28, -73, 25, 64, 5, 2, True)
    for yy in (-80, -11, 1):
        box(-25, yy, 175, 5, '#d7c8a9', ink, 1.1)
    pop()


def climber(x, y, s, flip=1, pal=green, wisteria=False):
    push(x, y, s * flip, sy=s)
    lines = [
        [(0, 0), (-5, -29), (-3, -54), (10, -82), (8, -103), (24, -138), (50, -149), (81, -160)],
        [(0, 0), (6, -43), (-6, -89), (4, -128), (-5, -151), (1, -184), (24, -196), (75, -199), (113, -193)],
        [(0, -75), (6, -91), (35, -89), (58, -96)],
    ]
    for pts in lines:
        line(pts, '#4a422a', 2.4)
        for xx, yy in waver(pts, 3.3, 6):
            w = rnd(5, 13)
            if yy > -34 and random() < 0.78:
                continue
            leaf_patch(xx, yy, w, rnd(4, 11), rng.randint(0, 2), pal, 0.62)
            if wisteria and random() < 0.51:
                l = rnd(7, 26)
                for i in range(int(l * 1.6)):
                    t = random()
                    oval(
                        xx + rnd(-3, 3) * (1 - t),
                        yy + t * l,
                        rnd(0.7, 1.87),
                        rnd(0.7, 2.1),
                        pick(['#756584', '#9b86a3', '#baa2b6', '#c7b1d3', '#a994bf']),
                        a=0.88,
                        theta=0.4,
                    )
    pop()


def manor():
    # A Georgian façade drawn in honey-coloured limestone.
    orangery(811, 422, 0.94)
    chimney(402, 97, 1.04)
    chimney(765, 97, 1.04)
    roof(330, 414, 797, 876, 132, 215)
    for cx in (418, 526, 677, 785):
        dormer(cx, 204)
    box(348, 216, 510, 206, '#d8b484', ink, 2)
    bricks(
        348,
        216,
        510,
        206,
        21,
        8,
        ['#b1875c', '#d4ac7d', '#cda571', '#c39662', '#e8c99a', '#d7b281', '#e7c397'],
        '#f6dfb1',
        0.84,
    )
    for x in (347, 840):
        for i in range(19):
            box(x, 219 + i * 10.6, [17, 23][i % 2], 10.6, pick(['#d5bc8d', '#ecd7b2', '#dcc698']), '#8c724e', 0.52)
    for yy, h in [(211, 5), (218, 4), (228, 6), (306, 6), (406, 4), (414, 12)]:
        box(341, yy, 525, h, '#e0c599', '#675b43', 0.96)
        seg(342, yy + h + 1, 864, yy + h + 1, '#665438', 2, 0.65)
    box(350, 215, 507, 14, grad(0, 215, 0, 229, ('#392c20', 0.75), ('#675037', 0.3)))
    for i in range(53):
        box(341 + i * 10, 219, 5, 6, '#dec89e', '#54462f', 0.8)
    for x in (383, 448, 517, 590, 658, 729, 797):
        if x != 590:
            sash(x - 5, 245, 35, 49, 4, 3)
            if x not in (517, 658):
                sash(x - 8, 329, 41, 67, 5, 4)
            else:
                sash(x - 18 if x == 517 else x + 1, 331, 33, 64, 5, 3)
        else:
            sash(583, 242, 40, 47, 4, 4)
    portico(603, 422)
    for x in (363, 844):
        seg(x, 217, x, 414, ink, 3.9)
        seg(x - 0.76, 217, x - 0.76, 414, '#7c8059', 0.94)
    for x in (551, 655):
        box(x - 3, 355, 6, 11, '#ffe19b', ink, 0.85, r=1.52)
        shape([(x - 6, 355), (x, 349), (x + 6, 355)], ink)
        dot(x, 348, 1, ink)
    climber(365, 417, 1, 1, yew, True)
    climber(835, 416, 0.97, -1, green, True)


def shrubbery(x, y, w, h, pal=green):
    box(x, y - h, w, h, grad(0, y - h, 0, y, pal[3], pal[1], pal[0]), ink, 0.72, r=h * 0.25)
    for i in range(int(w / 5) + 2):
        xx = x + i * 5
        leaf_patch(xx, y - h + 3, rnd(6.6, 10), rnd(3.2, 8), rng.randint(1, 2), pal, 0.65)
    for i in range(int(w * h / 4)):
        xx = rnd(x, x + w)
        yy = rnd(y - h, y)
        oval(
            xx,
            yy,
            rnd(0.74, 2.25),
            rnd(0.61, 1.2),
            pal[min(6, max(0, round((y - yy) / h * 3 + rnd(-1.3, 1.24))))],
            a=0.9,
            theta=rnd(-1.7, 1.7),
        )


def topiary(x, y, s=1):
    push(x, y, s)
    shape(
        [(-15, -18), (15, -18), (9, 0), (-9, 0)],
        grad(-12, 0, 14, 0, '#a35638', '#db8e58', '#b8744c', '#5c4331'),
        ink,
        1.07,
    )
    oval(0, -18, 15, 2.9, '#47392c', ink)
    box(-16, -18, 32, 4, '#bf8156', ink, 1)
    seg(0, -17, 0, -59, '#5c4a2d', 3)
    for i in range(6):
        leaf_patch(0, -33 - i * 8, 22 - i * 3.05, 12, 1, yew, 0.72)
    pop()


def border(x, y, w, h, pal=green, blooms=flowers):
    for i in range(int(w * h / 30)):
        xx = rnd(x, x + w)
        yy = rnd(y - h, y)
        l = rnd(3, 11)
        oval(xx, yy, rnd(1.1, 4), l, pick(pal), a=0.96, theta=rnd(-1, 1))
        if random() < 0.58:
            col = pick(blooms)
            for k in range(7):
                dot(xx + rnd(-3, 3), yy - l + rnd(-4, 3), rnd(0.38, 2.26), col, 0.94)
            dot(xx, yy - l, 1, '#cc974e', 0.9)


def grounds():
    shape(
        [
            (15, 468),
            (76, 445),
            (165, 417),
            (186, 404),
            (326, 414),
            (466, 421),
            (606, 420),
            (835, 412),
            (979, 413),
            (1091, 424),
            (1162, 454),
            (1182, 471),
            (1097, 488),
            (685, 495),
            (250, 488),
        ],
        grad(0, 408, 0, 488, '#6f783c', '#bdba67', '#999e4b', '#5b743e', '#31412b'),
        '#63663b',
        1.04,
    )
    for i in range(10):
        xx = 28 + i * 115
        shape([(xx, 481), (xx + 58, 481), (xx + 98, 420), (xx + 61, 420)], '#ecda7d', a=0.22)
    for i in range(2670):
        xx = rnd(92, 1120)
        yy = rnd(418, 486)
        seg(
            xx,
            yy,
            xx + rnd(1, 7),
            yy + rnd(-1, 1),
            pick(['#3d4622', '#7c874d', '#ded68a']),
            rnd(0.31, 0.9),
            rnd(0.45, 0.98),
        )
    manor()
    shape(
        [
            (559, 434),
            (648, 434),
            (671, 444, 724, 439, 764, 451),
            (789, 464, 624, 468, 681, 492),
            (502, 492),
            (495, 473, 660, 463, 648, 454),
            (639, 449, 536, 451, 513, 448),
            (521, 440, 558, 438, 559, 434),
        ],
        '#d6be8d',
        '#817949',
        1,
    )
    for i in range(460):
        yy = rnd(437, 482)
        xx = rnd(513, 735)
        seg(xx, yy, xx + rnd(1, 5), yy - 0.1, pick(['#675737', '#f9dda4']), 0.78, 0.53)
    for x in (113, 746):
        shrubbery(x, 435, 340 if x == 113 else 325, 33, yew)
        border(x - 24, 451, 336, 19, green, flowers)
    for x in (343, 750):
        shrubbery(x, 445, 121, 22, green)
    for x in (537, 670):
        topiary(x, 433, 0.75)
    for x in (482, 725):
        topiary(x, 447, 0.99)
    for x in (77, 927):
        border(x, 465, 202, 18, yew, ['#c08c97', '#dbbcab', '#f5e0bb', '#948aaf', '#ccab9a'])
    for xx in (220, 303, 880, 975):
        leaf_patch(xx, 426, 35, 27, 1, yew, 0.79)
        leaf_patch(xx - 8, 411, 20, 19, 2, green, 0.72)
    for xx, yy, ss in [(365, 453, 1.2), (432, 442, 0.68), (798, 455, 1.0), (884, 455, 0.81)]:
        leaf_patch(xx, yy - 6, 28 * ss, 15 * ss, 1, green, 0.7)
        border(xx - 21 * ss, yy + 1, 43 * ss, 15 * ss, sage, ['#b07a8a', '#c68399', '#deb0bc', '#dcd2b6'])
    # Two small wrought-iron croquet hoops and abandoned balls.
    for x, y in [(776, 463), (428, 465)]:
        line([(x, y), (x, y - 6), (x + 7, y - 6), (x + 7, y)], cream, 1.25)
    for x, y, c in [(466, 463, '#a53321'), (478, 465, '#2b4240')]:
        oval(x + 2, y + 2, 4, 1, '#536337')
        dot(x, y, 2.7, c)
        dot(x - 0.63, y - 0.78, 0.91, cream)
    for i in range(220):
        xx = rnd(15, 1182)
        yy = 473 + 13 * sin((xx - 20) / 1162 * pi) + rnd(-2, 3)
        for j in range(8):
            seg(xx + j, yy, xx + j + rnd(-2, 2), yy - rnd(1, 8), pick(yew + sage), rnd(0.53, 1.33), 0.92)


def estate():
    countryside()
    grounds()
