"""Plate I. Render from repository root with python illustration/plate.py."""

from math import cos, pi, sin

import pen
from cellar import brass, ebony, light, lounge, pantry, ruby, vault
from garden import bricks, estate
from pen import (
    box,
    clip,
    cream,
    dot,
    grad,
    ink,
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

soil = ['#493827', '#59412c', '#71583b', '#795e3e', '#8d6949', '#9c8155', '#b19362', '#c39d64', '#41382b']


def root(x, y, r, theta, weight, depth):
    pts = [(x, y)]
    for i in range(7):
        a = theta + rnd(-0.64, 0.64)
        xx, yy = pts[-1]
        xx += r / 7 * cos(a)
        yy += r / 7 * sin(a)
        pts.append((xx, yy))
    line(pts, ink, weight * 1.35)
    line(pts, '#aa8450', weight * 0.72, 0.87)
    if depth > 0:
        for i in (3, 5, 7):
            root(*pts[i], r * rnd(0.32, 0.68), theta + rnd(-1.3, 1.3), weight * 0.63, depth - 1)


def geology():
    edge = [
        (1174, 471),
        (1178, 489),
        (1148, 518),
        (1159, 543),
        (1138, 563),
        (1149, 604),
        (1133, 617),
        (1134, 679),
        (1114, 705),
        (1121, 745),
        (1098, 777),
        (1103, 791),
        (1087, 797),
        (1077, 826),
        (1050, 826),
        (1012, 856),
        (960, 851),
        (925, 868),
        (842, 864),
        (790, 879),
        (715, 875),
        (658, 885),
        (577, 880),
        (526, 892),
        (453, 881),
        (434, 888),
        (400, 876),
        (330, 878),
        (293, 861),
        (238, 866),
        (212, 847),
        (173, 851),
        (146, 818),
        (111, 816),
        (103, 794),
        (87, 782),
        (96, 747),
        (68, 720),
        (74, 691),
        (55, 649),
        (62, 607),
        (46, 598),
        (54, 553),
        (23, 513),
        (20, 474),
    ]
    curve = waver(edge, 5.64, 4)
    top = [(x, 466 + 17 * sin((x - 20) / 1156 * pi)) for x in range(20, 1174, 12)]
    shape(
        curve + top, grad(0, 464, 0, 882, '#51442f', '#785735', '#8a6e4c', '#5a4633', '#766044', '#a48b64'), ink, 1.87
    )
    clip(curve + top)
    for i in range(10):
        yy = 481 + i * 45
        pts = [(x, yy + sin(x * 0.008 + i * 7.31) * 19 + sin(x * 0.019 + i) * 6) for x in range(5, 1201, 11)]
        line(waver(pts, 3), pick(soil), rnd(13, 54), rnd(0.5, 0.91))
    for k in range(10200):
        x = rnd(13, 1185)
        y = rnd(467, 896)
        if 137 < x < 1063 and 521 < y < 796:
            continue
        r = rnd(1, 7)
        c = pick(soil)
        if k % 12 == 1:
            xy = [
                (x + cos(i * pi / 4) * r * rnd(0.85, 1.98), y + sin(i * pi / 4) * r * rnd(0.59, 1.24)) for i in range(8)
            ]
            shape(xy, c, ('#221e13', 0.69), 0.71)
            line(xy[4:7], '#dcc58a', 0.61, 0.78)
        elif k % 4 == 0:
            seg(x, y, x + r * 1.66, y + r * 0.24, pick([ink, cream]), 0.74, 0.56)
        else:
            oval(x, y, r * rnd(0.18, 1.53), r * 0.5, c, a=0.87, theta=rnd(-1.75, 1.31))
    for x in (136, 282, 296, 367, 427, 838, 901, 992, 1088, 1120):
        root(x, 476, rnd(31, 67), rnd(0.38, 2.29), 3.7, 3)
    for x, y, d in (
        (44, 491, 0.87),
        (1108, 491, 1.66),
        (75, 536, 1.05),
        (1152, 514, 1.81),
        (130, 799, 0.66),
        (1000, 799, 2.27),
    ):
        root(x, y, 121, d, 4.7, 4)
    for i in range(13):
        pts = [(x, 820 + sin(x * 0.009 + i) * 7 + i * 3.4) for x in range(115, 1093, 8)]
        line(waver(pts, 1.34), pick([ink, cream]), 0.71, 0.32)
    pop()
    for i in range(470):
        xx, yy = pick(curve)
        dx = 1 if xx > 600 else -1
        if yy > 815:
            dx *= 0.57
        r = rnd(0.8, 5.83)
        xx += rnd(-4, 15) * dx
        yy += rnd(-3, 19)
        if i % 3 == 0:
            oval(xx, yy, r, 0.43 * r, pick(soil), ink, 0.44, theta=rnd(-0.56, 0.63))
        else:
            seg(xx, yy, xx + r * dx, yy - r * 0.41, pick(soil), rnd(0.57, 2.06), 0.94)


def masonry(x, y, w, h):
    box(x, y, w, h, '#978165', ink, 2.05, r=6)
    bricks(x, y, w, h, 34, 11, ['#7d6953', '#ad9374', '#b79970', '#a69068', '#a38865'], '#d7c798', 0.9)
    for i in range(int(w * h / 27)):
        xx = rnd(x, x + w - 1)
        yy = rnd(y, y + h)
        seg(xx, yy, xx + rnd(-3, 3), yy - rnd(-2, 3), pick([ink, cream]), 0.57, rnd(0.39, 0.8))
    seg(x + 2, y + 2, x + w - 4, y + 2, '#ddc38c', 1.85)
    seg(x + 2, y + h - 3, x + w - 4, y + h - 3, '#574433', 2.2)


def beam(x, y, w, h):
    box(x, y, w, h, '#4e4c3a', ink, 1.76)
    box(x + 3, y + 1, w - 6, h - 2, '#252d2a', '#988261', 1.14)
    for yy in range(y + 4, y + h - 5, 14):
        dot(x + 5, yy, 1.62, '#a8926d')
        dot(x + w - 5, yy, 1.62, '#a8926d')
    for yy in (y + 15, y + h - 18):
        box(x - 3, yy - 2, w + 6, 5, '#78674a', ink, 1.3)
    for yy in (y, y + h - 9):
        box(x - 7, yy, w + 14, 9, '#81765c', ink, 1.3)


def pipe(points, r):
    line(points, ink, r + 3)
    line(points, '#534032', r + 1)
    line(points, '#ac6b36', r * 0.79)
    line([(x - 1.42, y - 1.42) for x, y in points], '#e8b866', r * 0.19)


def plumbing():
    for xx in (328, 852):
        beam(xx, 523, 20, 272)
    pipe([(142, 525), (142, 506), (298, 506), (309, 515), (309, 775), (299, 792), (132, 792)], 8)
    pipe([(1056, 527), (1056, 516), (875, 516), (865, 506), (727, 506)], 7)
    for x in (158, 260, 941, 1024):
        y = 505 if x < 600 else 516
        box(x, y - 7, 6, 14, '#b78147', ebony, 1.3)
        dot(x + 3, y - 4, 1.2, light)
    for x, d in ((121, 1), (1079, -1)):
        push(x, 0, d, sy=1)
        pipe([(8, 801), (-11, 784), (-11, 547), (6, 533), (41, 533)], 9)
        for yy in (563, 590, 686, 725, 756, 773):
            box(-18, yy, 15, 7, '#ad7747', ebony, 1.43)
            seg(-17, yy + 2, -4, yy + 2, brass, 1.29)
        oval(-11, 611, 13, 13, '#62412e', ebony, 1.49)
        oval(-11, 611, 10, 10, '#dccfa7', ebony, 0.95)
        for i in range(9):
            a = pi * 0.95 + i * pi * 0.136
            seg(-11 + cos(a) * 6, 611 + sin(a) * 6, -11 + cos(a) * 9, 611 + sin(a) * 9, ebony, 0.94)
        seg(-11, 611, -6, 606, ruby, 1.26)
        dot(-11, 611, 2, ebony)
        oval(-11, 662, 15, 15, None, ebony, 5.6)
        oval(-11, 662, 15, 15, None, '#ad4930', 3.3)
        for i in range(6):
            seg(-11, 662, -11 + 15 * cos(i * pi / 3), 662 + 15 * sin(i * pi / 3), '#ab4028', 2.25)
        dot(-11, 662, 4, brass)
        pop()


def bunker():
    masonry(118, 511, 964, 303)
    box(129, 518, 942, 283, ebony, ink, 3, r=5)
    lounge(330, 523)
    vault(135, 531)
    pantry(875, 531)
    plumbing()
    for i in range(36):
        x = 145 + i * 26
        for yy in (518, 801):
            dot(x, yy, 2.8, ebony)
            dot(x - 1, yy - 1, 1.76, '#b29261')


def plate():
    start(1200, 916, 2.5)
    geology()
    bunker()
    estate()
    plate_image = pen.finish(intensity=0.94).crop((0, 100, 3000, 2290))
    pen.publish(plate_image, 'residence', [820, 1320, 2000], quality=82, avif={820: 74, 1320: 65, 2000: 63})


if __name__ == '__main__':
    plate()
