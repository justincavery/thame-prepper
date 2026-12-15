"""A still life of the Society's short-lived emergency rations."""

import math
from math import cos, pi, sin

import pen
from pen import (
    clip,
    cream,
    dot,
    glint,
    grad,
    ink,
    lettering,
    line,
    oval,
    pick,
    pop,
    push,
    radial,
    random,
    rnd,
    seg,
    shape,
    start,
    waver,
)

outline = '#38281c'
brown = '#755433'
cap = '#bf9041'
gold = '#d5ae65'
straw = '#eaca8a'
butter = '#ffe4a3'
yellow = '#e9b246'
umber = '#73411e'
dark = '#1c332d'
green = '#20402e'
paper = '#fff5d5'


def shade(x, y, rx, ry, c=outline, a=0.33):
    for i in range(10):
        oval(x, y, rx * (1 - i * 0.064), ry * (1 - i * 0.065), c, a=a / 9)
    for i in range(270):
        xx = rnd(-0.99, 0.99)
        yy = rnd(-1, 1) * math.sqrt(1 - xx * xx)
        l = rnd(2, 34)
        seg(x + rx * xx - l * 0.4, y + ry * yy, x + rx * xx + l * 0.6, y + ry * yy - 0.97, c, 0.9, rnd(0.25, 0.58))


def champagne(x, y, s, tilt):
    push(x, y, s, tilt)
    body = [
        (-73, -1),
        (-92, -12, -95, -18, -95, -37),
        (-95, -405),
        (-95, -478, -48, -501, -37, -553),
        (-26, -680),
        (-26, -710),
        (27, -710),
        (27, -677),
        (39, -548),
        (45, -498, 95, -469, 95, -405),
        (95, -38),
        (95, -18, 86, -6, 72, -1),
        (31, 12, -36, 10, -73, -1),
    ]
    shape(
        body,
        grad(
            -95,
            0,
            95,
            0,
            '#0d1d19',
            '#17362a',
            '#294030',
            '#29361f',
            '#15281c',
            '#162417',
            '#2e3520',
            '#121813',
            '#071a17',
        ),
        ink,
        3,
    )
    clip(body)
    for xx in range(-95, 96, 2):
        amount = 0.21 + random() * 0.46
        x1 = xx * 0.49
        line(
            [(x1, -563), (x1, -500, xx, -490, xx, -408), (xx, -49)],
            pick([ink, ink, '#1b220f', '#78813c']),
            rnd(0.46, 1.31),
            amount,
        )
    shape(
        [
            (-84, -406),
            (-78, -487, -38, -480, -37, -513),
            (-56, -479),
            (-85, -441, -74, -421, -77, -387),
            (-75, -40),
            (-89, -51),
        ],
        '#a5a86a',
        a=0.72,
    )
    shape(
        [(-73, -380), (-67, -426, -72, -451, -45, -469), (-61, -438, -53, -428, -55, -408), (-55, -395), (-62, -381)],
        '#e4e6ad',
        a=0.58,
    )
    for k in range(74):
        xx = rnd(-87, -53)
        yy = rnd(-418, -46)
        seg(xx, yy, xx + 0.4, yy + rnd(2, 29), '#d0d48a', 0.82, rnd(0.22, 0.7))
    seg(74, -416, 74, -40, '#8e8f4e', 3, 0.63)
    seg(78, -416, 78, -55, '#acac72', 1.25, 0.78)
    oval(0, -29, 103, 23, '#0f1810', outline, 1.83)
    oval(5, -36, 88, 14, None, '#848157', 1.83, 0.81)
    pop()
    # Foil, neck ribbon and the Society's seal.
    foil = [
        (-24, -711),
        (-28, -717, -24, -725, -16, -729),
        (9, -731, 30, -730, 27, -710),
        (32, -702),
        (37, -556),
        (45, -503),
        (0, -467),
        (-47, -502),
        (-35, -555),
        (-31, -702),
    ]
    shape(
        foil,
        grad(-44, 0, 44, 0, '#8e5c27', '#e5b763', '#fff1ad', '#d5a548', '#a87436', '#f6d582', '#9a602b'),
        outline,
        1.69,
    )
    clip(foil)
    for i in range(345):
        xx = rnd(-44, 44)
        yy = rnd(-730, -464)
        seg(
            xx,
            yy,
            xx + rnd(-2, 3),
            yy + rnd(2, 15),
            pick([brown, paper, cap, outline]),
            rnd(0.42, 1.87),
            rnd(0.24, 0.74),
        )
    for yy in (-713, -706, -686, -680, -559, -555):
        line([(-40, yy), (0, yy - 5, 39, yy, 40, yy)], ink, 1.47, 0.74)
    for step in (0, 4, 10, 35, 39):
        line([(-44, -511 - step), (0, -487 - step), (44, -511 - step)], outline, 1.45)
    shape([(-43, -518), (0, -492), (44, -518), (44, -544), (0, -521), (-42, -545)], dark, outline, 1.84)
    dot(0, -512, 16, gold)
    dot(0, -512, 12, '#844232')
    lettering(0, -506, 'T', 17, cream)
    pop()
    # An engraved shield-shaped paper label unique to this blend.
    push(0, -208)
    shield = [
        (-82, -108),
        (-43, -99, -25, -110, 0, -121),
        (23, -106, 42, -101, 82, -108),
        (76, -14),
        (75, 51, 39, 78, 0, 101),
        (-48, 75, -74, 49, -76, -14),
    ]
    shape(shield, grad(-79, 0, 79, 0, '#c7a466', '#f0d496', '#f6dc9c', '#ecd594', '#c09856'), outline, 2.13)
    for f, c, lw in ((0.956, brown, 1.96), (0.91, outline, 0.87), (0.89, '#967133', 1.57)):
        push(0, 0, f)
        shape(shield, None, c, lw)
        pop()
    for i in range(2):
        d = 1 if i else -1
        line([(44 * d, 42), (42 * d, 53, 24 * d, 67, 0, 73)], brown, 1.42)
        for k in range(7):
            xx = d * (10 + k * 5)
            yy = 69 - k * 4
            oval(xx, yy - 5, 1.8, 5.1, brown, theta=d * 0.51)
            oval(xx + 6 * d, yy, 1.64, 4.7, brown, theta=d * 1.14)
    lettering(0, -67, 'S O C I É T É', 11, ink)
    glint(0, -48, 5, ink)
    lettering(0, -12, 'Cuvée', 31, ink, italic=True)
    lettering(0, 13, 'de Thame', 26, ink, italic=True)
    lettering(0, 34, 'B R U T', 10.6, brown, bold=True)
    lettering(0, 51, '2012', 13, ink)
    pop()
    pop()


def wine(x, y, s):
    push(x, y, s)
    shade(0, 0, 98, 15)
    oval(0, -5, 83, 12, '#cfb482', outline, 1.74)
    oval(-3, -8, 81, 12, paper, ink, 0.96)
    shape(
        [(-2, -155), (-3, -42, -1, -17, -48, -10), (46, -10), (1, -18, 4, -43, 3, -155)],
        grad(-9, 0, 9, 0, '#968765', '#fefad7', '#b8a47a', '#f7eed1'),
        outline,
        1.44,
    )
    path1 = [(-82, -351), (-123, -223, -93, -214, -3, -152), (83, -201, 117, -239, 83, -351)]
    shape(
        path1,
        grad(-92, 0, 95, 0, ('#b7a16d', 0.25), (paper, 0.93), ('#edcd86', 0.8), (paper, 0.56), ('#a6874d', 0.49)),
        outline,
        1.61,
    )
    shape(
        [(-90, -292), (-99, -225, -71, -207, -3, -160), (51, -195, 98, -212, 89, -292)],
        grad(-91, 0, 91, 0, '#9b6824', '#f3c24c', '#fae48e', '#c68c2c', '#fcd87e', '#ad7320'),
        brown,
        1.48,
    )
    oval(0, -292, 90, 8, '#efd077', brown, 1.13)
    oval(0, -352, 82, 8, None, outline, 1.63)
    oval(-2, -351, 77, 5.57, None, '#c3ac7f', 1.12)
    line([(-66, -344), (-90, -238, -66, -221, -42, -191)], cream, 5.61, 0.94)
    line([(74, -343), (91, -238, 68, -222, 55, -207)], cream, 2.67, 0.92)
    for i in range(64):
        xx = rnd(-55, 53)
        yy = rnd(-286, -180 - abs(xx) * 0.92)
        oval(xx, yy, rnd(0.75, 2.57), rnd(0.87, 2.35), paper, brown, 0.5, 0.75)
    for xx, yy in ((-66, -319), (-66, -248), (54, -217), (4, -61), (-37, -6)):
        glint(xx, yy, 5, cream)
    pop()


def leaf(x, y, l, w, t, palette=('#243c28', '#536732', '#7b8b3d')):
    push(x, y, 1, t)
    contour = waver(
        [
            (0, 0),
            (0.14 * l, -w * 0.58),
            (0.42 * l, -w),
            (0.76 * l, -w * 0.58),
            (l, 0),
            (0.75 * l, w * 0.61),
            (0.39 * l, w),
            (0.12 * l, w * 0.58),
            (0, 0),
        ],
        0.82,
        3.8,
    )
    shape(contour, grad(0, -w, 0, w, *palette), ink, 0.96)
    clip(contour)
    for j in range(13):
        for d in (-1, 1):
            xx = l * (0.021 + j / 13)
            line(
                [(xx, 0), (xx + l * 0.14, w * 0.57 * d, xx + l * 0.21, w * 0.69 * d, xx + l * 0.23, w * d)],
                pick(['#c4bf72', '#b59c4f', ink]),
                rnd(0.47, 1.2),
                0.74,
            )
    pop()
    seg(0, 0, l, 0, '#c9b464', 1.3)
    pop()


def twig(x, y, s, t):
    push(x, y, s, t)
    line([(0, 1), (57, 12, 120, -32, 202, -19)], ink, 3.28)
    for j in range(6):
        xx = 28 + j * 27
        yy = -2 - j * 4
        for d in (-1, 1):
            leaf(xx, yy, rnd(48, 85), rnd(9, 17), d * rnd(0.51, 1.23))
    leaf(160, -18, 72, 16, -0.09)
    pop()


def grape(x, y, r):
    oval(
        x,
        y,
        r * 0.94,
        r,
        radial(x - r * 0.37, y - r * 0.53, r * 1.64, '#e3cf73', '#98a038', '#737424', '#333b1e'),
        ink,
        1.48,
        theta=rnd(-0.35, 0.35),
    )
    for i in range(25):
        t = rnd(-0.76, 2.67)
        d = rnd(0.32, 0.89)
        xx = x + cos(t) * r * d
        yy = y + sin(t) * r * d
        seg(xx, yy, xx + sin(t) * 3, yy - cos(t) * 3, brown, 0.81, 0.76)
    oval(x - r * 0.31, y - r * 0.43, r * 0.2, r * 0.1, butter, a=0.95, theta=-0.63)
    dot(x + r * 0.16, y - r * 0.56, 0.88, cream)


def bunch(x, y, s):
    push(x, y, s)
    shade(-3, 68, 124, 27)
    for j in range(39):
        t = j * 2.39
        d = math.sqrt((39 - j) / 39)
        grape(98 * d * cos(t), 71 * d * sin(t), rnd(14, 24))
    line([(-36, -112), (-51, -78, -17, -83, -7, -43)], brown, 5)
    line([(-29, -88), (-46, -118, -67, -84, -77, -89), (-99, -95, -84, -114, -82, -108)], ink, 1.54)
    pop()


def caviar(x, y, s):
    push(x, y, s)
    shade(1, 11, 166, 35)
    metal = grad(-143, 0, 143, 0, '#795020', '#fbd384', '#efba5e', '#fce39b', '#bd8538', '#845825', '#e8bf68')
    shape([(-141, -79), (-141, 0), (-132, 59, 132, 59, 141, 0), (141, -79)], metal, outline, 2.3)
    shape(
        [(-142, -68), (-100, -21, 92, -21, 142, -68), (141, -12), (107, 41, -109, 41, -141, -12)],
        grad(-140, 0, 142, 0, '#1b2827', '#2d4942', '#153831', '#172f2e', '#0f211d', '#274132'),
        ink,
        1.72,
    )
    for yy in (-5, 1):
        line([(-140, yy), (-128, yy + 58, 128, yy + 58, 140, yy)], brown, 1.18)
    oval(0, -79, 143, 47, metal, outline, 2.22)
    oval(0, -80, 132, 41, '#201e1b', outline, 2.51)
    for j in range(670):
        t = rnd(0, 2 * pi)
        q = random() ** 0.48
        xx = 124 * cos(t) * q
        yy = -88 + 35 * sin(t) * q
        r = rnd(2.14, 6.25)
        col = pick(['#3a4030', '#4c4a3a', '#6a6245', '#3d4333', '#373a30', '#1f2722', '#282c26'])
        dot(xx, yy, r + 0.78, '#141c18')
        dot(xx, yy, r, col)
        oval(xx - r * 0.36, yy - r * 0.53, r * 0.35, r * 0.18, pick([straw, cream, '#b3afa1']), theta=-0.46)
    for k in range(2):
        d = -1 if k else 1
        for i in range(9):
            oval(d * (78 + i * 6), -5 - i**1.25, 4, 1.67, gold, theta=-d * 0.66)
    lettering(0, -7, 'C A V I A R', 21.5, straw, bold=True)
    lettering(0, 12, 'O S C I E T R A', 10, straw)
    # Mother-of-pearl spoon.
    push(81, -92, 1, -0.63)
    shape(
        [(-14, -4), (-4, -5), (114, -8), (145, -16, 163, 10, 132, 13), (102, 7), (0, 4)],
        grad(0, -12, 0, 11, '#ebd69b', '#fff5dc', '#b9ac8b', '#e2c99a'),
        outline,
        1.52,
    )
    oval(-15, 0, 35, 14, '#efe0b3', ink, 1.76)
    oval(-20, 1, 25, 9, '#a69163', brown, 1.16)
    for i in range(45):
        xx, yy = rnd(-41, -5), rnd(-6, 5)
        dot(xx, yy, 3.3, ink)
        dot(xx - 0.88, yy - 1, 1.12, straw)
    pop()
    pop()


def pasta_nest(x, y, s, t):
    push(x, y, s, t)
    shade(0, 6, 117, 24)
    oval(0, -21, 109, 42, '#b77920', ink, 1.32)
    for k in range(34):
        a, b = rnd(56, 102), rnd(14, 28)
        xx = rnd(-14, 14)
        yy = -26 - k * 0.97
        n = rnd(-0.13, 0.14)
        pts = [
            (
                xx + a * cos(j * pi / 30),
                yy + b * sin(j * pi / 30) + 3.36 * sin(4 * j * pi / 30 + k) + n * a * cos(j * pi / 30),
            )
            for j in range(61)
        ]
        line(pts, brown, 12)
        line(pts, pick([straw, yellow, '#e6a439', '#d99c36', '#ffc651']), 10.2)
        line([(u, v - 3.8) for u, v in pts], butter, 2)
    for k in range(18):
        t = rnd(-2.2, 1.57)
        xx, yy = (103 * cos(t), -34 + 34 * sin(t))
        pts = [
            (xx * 0.69, yy - 19),
            (xx + 17 * cos(t), yy - 26, xx * 1.14, yy - 17, xx, yy + 10),
            (xx - 5, yy + 26, xx * 0.67, yy + 28, xx * 0.37, yy + 13),
        ]
        line(pts, umber, 13)
        line(pts, pick([straw, yellow, '#ffcb64', '#dea343']), 10.9)
        line(
            [(xx * 0.69 + 1, yy - 23), (xx + 15 * cos(t), yy - 30, xx * 1.14 - 1, yy - 21, xx + 1, yy + 5)],
            butter,
            2.13,
        )
    pop()


def sourdough(x, y, s, t):
    push(x, y, s, t)
    shade(0, -12, 159, 40)
    crust = [
        (-162, -28),
        (-196, -61, -152, -173, -71, -193),
        (35, -226, 126, -192, 160, -105),
        (205, 18, 119, 15, 51, 19),
        (-14, 27, -126, 11, -162, -28),
    ]
    shape(crust, radial(-64, -166, 226, '#f8cb7d', '#dc943b', '#ad6029', '#814421'), outline, 2.1)
    clip(crust)
    for i in range(50):
        yy = -222 + i * 5
        line(
            [(-186, yy), (-107, yy + 40, 30, yy + 112, 192, yy + 44)], pick([brown, straw, butter]), rnd(0.66, 2), 0.74
        )
    for i in range(2400):
        xx, yy = rnd(-174, 180), rnd(-211, 28)
        a, b = rnd(0.9, 4), rnd(0.5, 2.67)
        c = pick([butter, paper, straw, umber, brown])
        oval(xx, yy, a, b, c, a=rnd(0.26, 0.78), theta=rnd(-0.3, 0.5))
    for j in range(3):
        push(-104 + 83 * j, -137 + j * 22, 1, 0.6)
        notch = waver(
            [
                (-6, -117),
                (6, -92),
                (13, -21),
                (10, 22),
                (1, 60),
                (-5, 77),
                (-12, 39),
                (-23, -12),
                (-16, -52),
                (-8, -77),
                (-6, -117),
            ],
            2.8,
        )
        shape(notch, grad(-23, -60, 14, -60, '#4e2916', '#833e1b', '#d28836', '#ebac4f', '#ffecbc'), brown, 1.53)
        line(notch[1:7], butter, 4.78, 0.79)
        for k in range(80):
            xx, yy = rnd(-15, 8), rnd(-73, 36)
            oval(xx, yy, rnd(0.85, 2.75), rnd(1.3, 4), pick([brown, straw, umber]), a=0.77, theta=0.4)
        pop()
    pop()
    pop()


def brie(x, y, s):
    push(x, y, s)
    shade(-32, 2, 170, 33)
    shape([(-163, -53), (-168, 0), (-144, 26, -100, 36, -50, 37), (127, -8), (127, -79)], paper, outline, 1.43)
    shape(
        [(-53, 38), (-52, -22), (127, -83), (128, -4)],
        grad(0, -57, 0, 26, straw, butter, paper, '#edc473'),
        outline,
        1.67,
    )
    shape(
        [(-171, -58), (-161, -79, -116, -90, -63, -95), (128, -86), (-51, -26), (-104, -28, -156, -35, -171, -58)],
        '#f5e5bb',
        outline,
        1.93,
    )
    for i in range(88):
        xx, yy = rnd(-157, -64), rnd(-54, 8)
        seg(xx, yy, xx + rnd(-2, 3), yy + 7, brown, 0.75, 0.73)
    for i in range(114):
        xx = rnd(-30, 113)
        yy = rnd(-16, 0.6) - xx * 0.25
        dot(xx, yy, rnd(0.44, 1.6), cap, 0.8)
    line([(-52, 33), (28, 15), (126, -9)], '#a77c43', 0.92)
    pop()


def larder():
    start(1000, 832, 2.2, 'Remain prepared')
    shade(530, 691, 420, 72, brown, 0.27)
    for xx, yy, rx in [(712, 616, 245), (309, 630, 178), (749, 704, 167)]:
        shade(xx, yy, rx, 45)
    # A green-striped tea towel.
    cloth = [
        (503, 474),
        (820, 496),
        (915, 567),
        (915, 611),
        (965, 704),
        (923, 733),
        (900, 728),
        (859, 755),
        (773, 739),
        (750, 757),
        (664, 716),
        (435, 646),
    ]
    shape(cloth, grad(751, 572, 804, 752, '#aaa384', '#f4e3b6', '#f7eccd', '#cdc39c', '#877856'), outline, 1.32)
    clip(cloth)
    for j in range(15):
        xx = 470 + j * 41
        for dd, lw in ((1, 1.74), (6, 3.54), (12, 1.64)):
            line([(xx + dd, 465), (xx + 135 + dd, 636), (xx + 170 + dd, 809)], dark, lw)
    for j in range(10):
        yy = 493 + j * 36
        line([(454, yy), (1002, yy + 96)], green, 1, 0.78)
        line([(454, yy + 4), (1002, yy + 100)], green, 1, 0.78)
    pop()
    twig(689, 486, 1.28, -0.89)
    twig(730, 457, 0.93, -0.35)
    sourdough(694, 515, 1.22, -0.16)
    wine(469, 538, 1.06)
    champagne(295, 660, 0.86, -0.061)
    twig(166, 596, 1.1, -1.92)
    twig(194, 620, 0.73, -2.62)
    brie(579, 567, 1.04)
    bunch(141, 650, 0.94)
    pasta_nest(807, 599, 1.03, -0.21)
    pasta_nest(722, 691, 1.11, 0.064)
    twig(701, 732, 0.87, 0.09)
    caviar(425, 713, 1.27)
    for x, y, r in [(218, 753, 20), (262, 739, 16), (183, 735, 17)]:
        grape(x, y - 11, r)
    leaf(685, 708, 75, 18, -0.21)
    leaf(678, 713, 77, 22, 0.58)
    pen.publish(pen.finish(intensity=1.13), 'provisions', [800, 1400], quality=83)


if __name__ == '__main__':
    larder()
