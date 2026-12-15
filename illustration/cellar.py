"""The drawing room, wine vault and larder on the Society plate."""

from math import cos, pi, sin

from garden import bricks, leaf_patch, yew
from pen import (
    blend,
    box,
    cream,
    dot,
    glint,
    glow,
    grad,
    hatch,
    ink,
    lettering,
    line,
    mask,
    oval,
    pick,
    pop,
    push,
    radial,
    rnd,
    seg,
    shape,
)

brass = '#c99b4d'
light = '#f9d690'
ebony = '#231e1a'
umber = '#51321e'
teak = '#815137'
ruby = '#833a2c'


def metal(x, y, w, h, alias=brass):
    box(x, y, w, h, grad(x, 0, x + w, 0, '#805632', alias, '#fff1c1', alias, '#65432e'), ebony, 0.7)


def bottle(x, y, s=1, c='#203329', label=True, foil=True, angle=0):
    push(x, y, s, angle)
    shape(
        [
            (-5, 0),
            (-5.3, -1, -5.7, -1.7, -5.7, -4),
            (-5.7, -24),
            (-5.7, -29, -2.4, -28, -2.1, -33),
            (-2.1, -41),
            (2.1, -41),
            (2.1, -33),
            (2.35, -28, 5.7, -29, 5.7, -24),
            (5.7, -4),
            (5.7, -2, 5.6, -1, 5, 0),
        ],
        grad(-6, 0, 6, 0, ebony, c, blend(c, '#93934c', 0.48), c, ebony),
        ebony,
        1.05,
    )
    if label:
        col = pick(['#c8af70', '#e9d8a4', '#d4bd7d', '#ddac60', '#e1b155'])
        shape([(-5.3, -20), (5.3, -20), (5.3, -11), (0, -7), (-5.3, -11)], col, ebony, 0.44)
        oval(0, -16, 1.4, 1.8, pick([ruby, '#483732', '#bb955c']))
        seg(-3, -13, 3, -13, umber, 0.68)
    box(-2.7, -43, 5.4, 3, brass if foil else '#932f28', ebony, 0.6)
    if foil:
        shape(
            [(-2.2, -40), (2.2, -40), (2.55, -32), (4, -28), (0, -26), (-4, -28), (-2.55, -32)],
            grad(-3, 0, 3, 0, '#af7647', '#f7dc8e', '#946441'),
            ebony,
            0.37,
        )
        seg(-2.5, -34, 2.4, -34, '#674528', 1.62)
    seg(-3.85, -23, -3.85, -6, '#e1efd1', 0.79, 0.65)
    seg(-1.3, -39, -1.3, -30, '#fef4bd', 0.71, 0.86)
    pop()


def glass(x, y, s=1, angle=0, drink='#eead48', coupe=False):
    push(x, y, s, angle)
    oval(0, 0, 5.95, 1.07, ('#eed69a', 0.26), '#fff1ce', 0.88)
    seg(0, 0, 0, -12, '#ffecb8', 1.34)
    if coupe:
        shape([(-11, -20), (-10, -8, 10, -8, 11, -20)], ('#ead6a0', 0.38), cream, 1)
        shape([(-9, -17), (-7, -10, 7, -10, 9, -17)], drink)
    else:
        shape([(-5, -33), (-5, -18, -4.2, -12, 0, -11), (4.2, -12, 5, -18, 5, -33)], ('#cfb887', 0.36), '#f8f2d5', 0.9)
        shape([(-4.4, -27), (-4.4, -18, -3.6, -13, 0, -12), (3.6, -13, 4.4, -18, 4.4, -27)], drink)
        oval(0, -33, 5, 0.96, None, cream, 0.81)
        oval(0, -27, 4.6, 1, '#ffdf89')
        seg(-3.4, -30, -2.5, -18, '#fff5ce', 0.84)
        for i in range(8):
            dot(rnd(-2, 2), rnd(-25, -15), 0.41, cream)
    pop()


def shelf(x, y, w, c=teak):
    box(x, y, w, 4, c, ebony, 1)
    seg(x, y + 0.3, x + w, y + 0.3, brass, 0.83)
    seg(x + 1, y + 5, x + w - 1, y + 5, ebony, 2.5, 0.89)


def turned_leg(x, y, h, w=5):
    push(x, y, w / 5, sy=h / 48)
    shape(
        [
            (-4, 0),
            (4, 0),
            (2, 5),
            (7, 13, 3, 15, 2, 18),
            (1, 25, 6, 29, 1, 39),
            (3, 43),
            (3, 47),
            (-3, 47),
            (-2, 40),
            (-6, 31, -2, 23, -2, 18),
            (-6, 11, -2, 9, -2, 5),
        ],
        grad(-4, 0, 4, 0, '#482b20', '#d68c4e', '#714529', '#442719'),
        ebony,
        0.84,
    )
    for yy in (0, 5, 18, 36, 45):
        box(-3, yy, 6, 2, '#8e5632', ebony, 0.72)
    pop()


def shelf_unit(x, y, w, h):
    box(x, y, w, h, grad(x, 0, x + w, 0, '#4c2b1d', '#a86233', '#503221'), ebony, 1.3)
    box(x + 6, y + 6, w - 12, h - 14, grad(x, y, x + w, y + h, '#151817', '#231f16', '#351e18', '#161a16'), ebony, 0.94)
    for i in range(5):
        yy = y + (h - 11) * (i + 1) / 5 + 5
        xx = x + 8
        while xx < x + w - 11:
            bw = rnd(2, 5.5)
            bh = rnd(13, (h - 20) / 5 - 2)
            col = pick(
                [
                    '#732e21',
                    '#704631',
                    '#6a3c21',
                    '#9a552d',
                    '#4d3e2d',
                    '#213937',
                    '#3e4c32',
                    '#a27a49',
                    '#943e25',
                    '#854623',
                    '#42271b',
                ]
            )
            box(xx, yy - bh, bw, bh, col, ebony, 0.66, r=0.56)
            for dy in (yy - bh + 1.6, yy - bh + 3.2, yy - 3.7):
                seg(xx + 0.26, dy, xx + bw - 0.28, dy, '#d7ad60', 0.65, rnd(0.46, 0.93))
            seg(xx + 0.64, yy - 1, xx + 0.64, yy - bh + 1.28, '#fab35e', 0.58, 0.44)
            xx += bw + 0.65
        shelf(x + 2, yy, w - 4, '#814022')
    for xx in (x, x + w / 2 - 2, x + w - 7):
        box(xx, y + 2, 7, h, '#693621', ebony, 1)
        seg(xx + 1.26, y + 4, xx + 1.26, y + h, brass, 1)
        seg(xx + 4, y + 3, xx + 4, y + h, ebony, 0.81)
        box(xx - 1, y + 4, 9, 5, teak, ebony, 0.77)
    for i in range(3):
        shelf(x - 2 + i, y - 4 + i * 3, w + 4 - 2 * i)
    box(x + 4, y + 8, w - 8, h - 12, grad(0, y, 0, y + h, ('#24180b', 0.4), ('#442622', 0), ('#1f180e', 0.38)))


def portrait(x, y, w, h):
    push(x, y, w / 100, sy=h / 62)
    for i, c in enumerate([umber, '#ebc173', '#936934', '#d4a352', '#775834', '#efd184', umber]):
        box(i, i, 100 - 2 * i, 62 - 2 * i, c, ebony, 0.56)
    for i in range(32):
        dot(3 + i * 3, 3, 1, light)
        dot(3 + i * 3, 59, 0.8, light)
    for i in range(19):
        dot(3, 3 + i * 3, 1, light)
        dot(97, 3 + i * 3, 0.83, light)
    for x1 in [4, 96]:
        for y1 in [4, 58]:
            glint(x1, y1, 3.8, '#f1da8f')
    mask(7, 7, 86, 48)
    box(7, 7, 86, 48, grad(0, 7, 0, 55, '#425f59', '#9b9177', '#deb275', '#fac276', '#859154', '#393c23'))
    for i in range(10):
        oval(rnd(22, 72), rnd(13, 25), rnd(4, 21), rnd(1, 3), '#eed1a1', a=0.53)
    for i in range(2):
        pts = [(x1, 33 + i * 7 + 6 * sin(x1 * 0.068 - i)) for x1 in range(7, 98, 4)]
        shape(pts + [(97, 54), (7, 54)], ['#767445', '#4b502e'][i], ink, 0.52)
    for i in range(16):
        oval(rnd(27, 65), rnd(39, 53), rnd(3, 18), rnd(0.38, 1), '#d7a564', a=0.6)
    for xx, yy in ((18, 24), (27, 33), (81, 24), (76, 37)):
        seg(xx, yy, xx, 53, '#392c1d', 3)
        leaf_patch(xx, yy, 11, 13, 0, yew, 0.98)
    pop()
    pop()


def fixture(x, y, scale=1):
    push(x, y, scale)
    metal(-2, 1, 4, 24)
    for r in (7, 14, 24, 28, 32):
        oval(0, r, 4.4, 3, brass, ebony, 0.9)
    for d in (-1, 1):
        for j in range(1, 4):
            w = d * j * 14
            yy = 13 + j * 3
            points = [(0, 26), (w * 0.48, 17, w * 0.98, yy + 22, w, yy)]
            line(points, ebony, 3.2)
            line(points, '#d29a43', 1.86)
            oval(w, yy, 5, 1.84, brass, ebony, 0.92)
            box(w - 1.6, yy - 10, 3.2, 10, '#ffe9b7', '#d6ae5d', 0.54)
            glow(w, yy - 12, 22, '#ffbc47', 0.55)
            shape([(w - 1.8, yy - 12), (w, yy - 18), (w + 1.9, yy - 12), (w, yy - 9)], '#fffcc9')
            line([(w, yy + 1), (w * 0.76, yy + 18, w * 0.31, 36, 2, 35)], '#ffe1a0', 0.72)
            for q in range(5):
                x2 = w * (1 - 0.18 * q)
                y2 = yy + 1 + q * 3.86 + sin(q * pi / 4) * 4
                dot(x2, y2, 1.29, '#ffe3a3')
        for k in range(5):
            xx = d * (3 + 2 * k)
            shape([(xx, 30), (xx + 1.7, 40 - k), (xx, 45 - k), (xx - 1.7, 40 - k)], '#ebce87', brass, 0.53)
    oval(0, 40, 4.7, 3.2, brass, ebony, 0.7)
    glint(0, 46, 3.8)
    pop()


def fairy_lights(x, y, w, h, n):
    line([(x, y), (x + w * 0.21, y + 1.32 * h, x + w * 0.79, y + 1.32 * h, x + w, y)], '#392817', 1.43)
    for i in range(n):
        t = (i + 0.41) / n
        cx = x + w * (0.63 * t * (1 - t) ** 2 + 2.37 * t * t * (1 - t) + t**3)
        cy = y + 3.96 * t * (1 - t) * h
        dy = rnd(2, 6)
        seg(cx, cy, cx, cy + dy, ebony, 1.26)
        glow(cx, cy + dy, 11, '#ffae43', 0.65)
        dot(cx, cy + dy, 2.1, '#ffe484')
        dot(cx - 0.36, cy + dy - 0.53, 1.1, '#fffeda')
        if i % 4 == 0:
            glint(cx, cy + dy, 4.6)


def floor_lamp(x, y, s):
    push(x, y, s)
    metal(-2, -93, 4, 93)
    for yy in (-3, -13, -86, -93, -113):
        oval(0, yy, 5, 4, brass, ebony, 1)
    oval(0, 0, 14, 3, brass, ebony, 1.1)
    glow(0, -107, 62, '#ffc554', 0.58)
    shape(
        [(-12, -123), (12, -123), (21, -95), (-21, -95)],
        grad(-21, 0, 21, 0, '#c38b4c', '#ffe795', '#fff8c3', '#f7ba64', '#ba7c38'),
        ebony,
        1.33,
    )
    for i in range(13):
        seg(-12 + i * 2, -122, -21 + i * 3.5, -95, '#b56e39', 0.68, 0.7)
    seg(-21, -97, 21, -97, umber, 0.9)
    for xx in range(-19, 21, 3):
        seg(xx, -94, xx, -89, brass, 1.2)
    pop()


def hearth(x, y):
    push(x, y)
    box(-74, -174, 148, 174, grad(-74, 0, 74, 0, '#233a31', '#3e5142', '#48553b', '#313c28', '#172e28'), ebony, 1)
    for d in (-1, 1):
        for k in range(3):
            xx = d * (65 + k * 4)
            seg(xx, -171, xx, -71, pick([ebony, brass, teak]), 1.45)
    portrait(-50, -152, 100, 66)
    box(-59, -70, 118, 71, '#a97847', ebony, 1.4)
    for yy in (-71, -64, -57):
        box(-61, yy, 122, 5, '#c69c6c', ebony, 1)
        seg(-59, yy, 59, yy, '#e4c08b', 0.92)
    for x1 in (-51, 51):
        box(x1 - 7, -50, 14, 52, '#b28b5b', ebony, 0.96)
        for i in range(4):
            seg(x1 - 5 + 3 * i, -49, x1 - 5 + 3 * i, -3, '#72503a', 0.8)
        box(x1 - 11, -52, 22, 6, '#be915a', ebony, 0.82)
    box(-42, -51, 84, 53, grad(0, -48, 0, 1, '#1c1b15', '#2e1a16', '#a44821'), ebony, 1.36, r=2)
    for j in range(68):
        xx = rnd(-31, 31)
        yy = rnd(-10, -1)
        shape(
            [(xx - 6, yy), (xx + rnd(-14, 12), yy - rnd(9, 34)), (xx + 5, yy - rnd(0, 5))],
            pick(['#ff8b27', '#ffc756', '#e85a19', '#ffdb72', '#ef8b34', '#feef8d']),
            a=0.65,
        )
    glow(0, -16, 63, '#ff8f2b', 0.44)
    box(-68, -1, 136, 6, '#b19163', ebony, 1.3)
    for xx in range(-37, 39, 9):
        seg(xx, 1, xx, -14, ebony, 2.22)
    for yy in (-11, -5):
        seg(-38, yy, 38, yy, ebony, 1.55)
    for d in (-1, 1):
        xx = d * 48
        shape(
            [(xx - 4, -73), (xx - 2, -81), (xx - 9, -95), (xx + 9, -95), (xx + 2, -81), (xx + 4, -73)],
            '#c4a25a',
            ebony,
            0.94,
        )
        oval(xx, -95, 8.73, 2, '#e8c67d', ebony, 0.71)
    pop()


def armchair(x, y, s=1, flip=1, red='#743223'):
    push(x, y, s * flip, sy=s)
    shadowred = blend(red, '#231514', 0.6)
    bright = blend(red, '#eca473', 0.36)
    oval(0, -4, 81, 12, '#1e1510', a=0.58)
    for xx in (-54, 41):
        turned_leg(xx, -31, 30, 8)
    shape(
        [
            (-52, -24),
            (-60, -65, -91, -123, -64, -139),
            (-56, -153, -9, -152, -4, -137),
            (5, -126, -7, -118, -3, -111),
            (9, -87),
            (41, -76),
            (56, -67),
            (55, -29),
        ],
        grad(-74, -95, 34, -87, shadowred, red, bright, red, shadowred),
        ebony,
        1.89,
    )
    line([(-56, -71), (-62, -125, -61, -136, -44, -139), (-27, -143, -20, -136, -11, -128)], bright, 1.5)
    for i in range(5):
        for j in range(5):
            xx = -56 + 11 * j + 5 * (i % 2)
            yy = -128 + i * 13
            line([(xx - 4, yy - 7), (xx, yy), (xx + 5, yy - 6)], shadowred, 1.27)
            line([(xx - 4, yy + 6), (xx, yy), (xx + 4, yy + 5)], bright, 0.91)
            dot(xx, yy, 1.84, shadowred)
    box(-37, -67, 96, 39, grad(0, -69, 0, -30, bright, red, shadowred), ebony, 1, r=12)
    box(-55, -44, 112, 25, grad(0, -44, 0, -19, red, shadowred), ebony, 1.43, r=5)
    for i in range(15):
        dot(-49 + i * 7.16, -24, 1.39, brass)
    pop()


def arm(x, y, s=1, flip=1, red='#743223'):
    push(x, y, s * flip, sy=s)
    dark = blend(red, '#21161c', 0.51)
    shine = blend(red, '#f6b388', 0.42)
    shape(
        [
            (-65, -25),
            (-70, -50),
            (-88, -70, -73, -93, -54, -83),
            (-39, -78, -25, -72, -19, -74),
            (-9, -71, -8, -57, -20, -50),
            (-20, -26),
        ],
        grad(-72, 0, -23, 0, dark, red, shine, red, dark),
        ebony,
        1.3,
    )
    oval(-44, -62, 21, 17, grad(-64, -60, -22, -60, dark, red, shine, red, dark), ebony, 1.29)
    line([(-60, -59), (-61, -79, -32, -86, -24, -65)], shine, 1.57)
    for i in range(13):
        dot(-44 + 18 * cos(i * 0.49), -62 + 14 * sin(i * 0.49), 1.2, brass)
    box(-60, -33, 38, 10, red, ebony, 0.9, r=4)
    pop()


def face(x, y, scale, lady=False):
    # Side portrait, looking inwards towards the toast.
    push(x, y, scale)
    skin = grad(-15, 0, 16, 0, '#bf7951', '#e1a079', '#f1b58b', '#f2bf8e')
    outline = '#482d21'
    shape([(-13, -3), (-7, 12), (-11, 24), (7, 25), (8, 11), (13, 8), (13, -5)], skin, outline, 1.3)
    shape(
        [
            (-13, -16),
            (-7, -28, 13, -21, 14, -13),
            (16, -9),
            (15, -5),
            (19, -1),
            (15, 1),
            (15, 5),
            (14, 6, 15, 9, 13, 11),
            (10, 15, -1, 12, -4, 9),
            (-10, 6, -14, 2, -13, -16),
        ],
        skin,
        outline,
        1.22,
    )
    oval(9, 1, 4.95, 3.25, '#d57957', a=0.68)
    for i in range(3):
        seg(5 + i, -14 + i * 1.6, 12, -14 + i * 1.6, outline, 0.51, 0.51)
    line([(6, -7.2), (9, -9, 12, -8.4, 13, -7.8)], outline, 1.26)
    line([(7.2, -4), (9, -6.2, 11, -6.26, 12.4, -4.94)], outline, 1.1)
    line([(8.4, 2.4), (9.5, 4.72, 12, 5.4, 14.4, 4.1)], '#7e3120', 1.04)
    line([(9.4, 4.25), (11, 6.45, 12, 7, 14.5, 5.9)], outline, 0.71)
    seg(5.5, -3, 3.2, -2.3, outline, 0.5)
    seg(4.4, -4, 2.3, -4.32, outline, 0.5)
    if not lady:
        seg(-6, -4, 6, -5, ebony, 0.98)
        oval(10, -4, 5.2, 4.77, ('#eff2df', 0.18), ebony, 0.94)
        line([(14, -5), (15, -6), (16.5, -5)], ebony, 1)
        shape(
            [(4.7, 1.34), (8, 1, 12, -1, 15, 2), (16, 3.4), (10, 2.1, 10, 5.5, 5.1, 3.65)], '#f1e4c4', '#826346', 0.48
        )
    else:
        line([(10, 4), (12, 5, 13, 6, 15, 4.6)], '#b12e29', 1.61)
        seg(8, -5.2, 5.8, -6.1, outline, 0.8)
    for l in (-1, 1):
        seg(2 + l, -1 + l, 1 + l, 1 + l, outline, 0.48, 0.8)
    hair = grad(-12, -24, 5, 3, '#fdf1cf', '#eee0bf', '#bdb399', '#a39983')
    if lady:
        oval(-16, -14, 11, 10, hair, outline, 0.98)
        oval(-13, 0, 9, 8, hair, outline, 1.04)
        shape(
            [
                (-16, -7),
                (-25, -16, -15, -24, -8, -24),
                (-3, -27, 6, -26, 11, -22),
                (20, -24, 21, -14, 14, -13),
                (9, -17, 2, -17, -1, -7),
                (-5, -6, -2, 6, -10, 5),
                (-18, 10, -19, -1, -16, -7),
            ],
            hair,
            outline,
            0.98,
        )
        for xx, yy in [(-18, -5), (-13, -17), (-10, -22), (-1, -23), (6, -21), (13, -18), (-12, -4)]:
            line([(xx - 3, yy + 4), (xx - 9, yy - 3, xx + 3, yy - 6, xx + 3, yy + 2)], '#877961', 0.78)
            line([(xx - 3, yy + 3), (xx, yy + 5, xx + 5, yy - 1, xx + 1, yy - 1)], cream, 0.96)
    else:
        shape(
            [
                (-13, 5),
                (-20, 1, -17, -6, -19, -13),
                (-21, -18, -16, -22, -10, -22),
                (-2, -27, 10, -24, 11, -19),
                (4, -18, 1, -18, -2, -12),
                (-5, -11, -4, -6, -6, -2),
                (-10, -3, -10, 3, -13, 5),
            ],
            hair,
            outline,
            0.99,
        )
        for i in range(6):
            line([(-16 + i * 0.4, -6 - i), (-18, -19, -5, -19 - i, 2, -21)], '#8b806d', 0.56)
        seg(-1, -21, 6, -21, cream, 1.24)
    oval(-6.2, -0.4, 3.35, 4.76, '#e7a77b', outline, 0.67)
    line([(-7, -2), (-5, -4, -3, 1, -6, 1)], outline, 0.77)
    if lady:
        dot(-6.6, 4.2, 2.45, '#fbebc5')
        dot(-7.23, 3.6, 1, cream)
    pop()


def member(x, y, s=1, lady=False):
    push(x, y, s * (-1 if lady else 1), sy=s)
    jacket = '#35584b' if lady else '#93683c'
    jdark = blend(jacket, '#141913', 0.58)
    jlight = blend(jacket, '#e2ca8b', 0.38)
    skin = '#efb381'
    if lady:
        shape(
            [(16, -50), (34, -45), (27, -16), (30, -5), (52, -4), (55, -8), (46, -14), (54, -45), (36, -57)],
            skin,
            ebony,
            1.08,
        )
        shape([(28, -14), (50, -10), (58, -6), (55, -2), (24, -2), (22, -12)], '#422621', ebony, 0.92)
        shape(
            [
                (-16, -53),
                (53, -62),
                (78, -33),
                (68, -29),
                (68, -11),
                (90, -8),
                (91, -4),
                (57, -3),
                (31, -36),
                (-5, -38),
            ],
            skin,
            ebony,
            1.3,
        )
        shape(
            [(65, -15), (67, -8, 76, -9, 84, -10), (95, -10, 99, -2, 91, -1), (65, -1), (63, -7), (58, -3), (60, -15)],
            ebony,
        )
        shape(
            [
                (-27, -74),
                (17, -71),
                (60, -70),
                (69, -66, 78, -57, 76, -48),
                (72, -26),
                (60, -19),
                (35, -25),
                (-25, -49),
            ],
            grad(15, -71, 12, -31, jlight, jacket, jdark),
            ebony,
            1.2,
        )
        for i in range(5):
            line([(15 + i * 8, -66), (46 + i * 3, -60, 39 + i * 5, -47, 59 + i * 3, -31)], jlight, 1.1, 0.69)
    else:
        shape(
            [(18, -48), (64, -55), (67, -14), (79, -12), (94, -9), (96, -5), (51, -4), (45, -13), (41, -44)],
            '#36352b',
            ebony,
            1.15,
        )
        shape([(50, -15), (70, -14), (84, -11), (99, -8), (98, -4), (50, -4)], '#482d20', ebony, 1.13)
        shape(
            [
                (-26, -71),
                (10, -77),
                (42, -69),
                (78, -76, 80, -61, 71, -44),
                (56, -12),
                (92, -9),
                (88, -2),
                (37, -2),
                (31, -17),
                (40, -43),
                (-26, -47),
            ],
            grad(-8, -70, 0, -11, '#4b5041', '#30372e', '#26302c', '#1d1b14'),
            ebony,
            1.3,
        )
        line([(11, -53), (42, -64, 58, -65, 63, -63), (47, -17)], '#9e8d65', 1.1, 0.76)
        seg(41, -17, 55, -16, '#a18b68', 1, 0.76)
        shape([(34, -15), (61, -15), (72, -12, 96, -11, 94, -3), (84, -1), (35, -1), (31, -6)], '#35231c', ebony, 1.3)
        seg(72, -8, 88, -6, '#ce9e6d', 0.94)
    face(-6, -140, 1.16, lady)
    shape(
        [
            (-35, -60),
            (-32, -82, -50, -115, -19, -124),
            (-1, -113),
            (10, -122),
            (22, -118, 23, -91, 25, -79),
            (36, -62),
            (28, -54),
            (10, -54),
            (4, -64),
            (-17, -55),
        ],
        grad(-34, -80, 20, -90, jdark, jacket, jlight, jacket, jdark),
        ebony,
        1.48,
    )
    if lady:
        shape([(-19, -123), (-4, -119, 5, -119, 9, -123), (15, -112, 11, -101, 1, -99)], skin, ebony, 0.82)
        for i in range(12):
            xx = -19 + 2.9 * i
            yy = -118 + 15.2 * sin(pi * i / 11)
            dot(xx, yy, 2.06, cream)
            dot(xx + 0.8, yy + 0.7, 0.8, '#c8b880')
        for _ in range(24):
            xx = rnd(-20, 18)
            yy = rnd(-94, -68)
            dot(xx, yy, rnd(0.54, 1.58), '#b0a761', 0.66)
    else:
        shape([(-17, -120), (-10, -125), (4, -119), (9, -126), (13, -118), (15, -85)], cream, ebony, 1.1)
        shape([(-17, -122), (-24, -110), (-15, -109), (-21, -105), (16, -79)], jacket, ebony, 1.2)
        shape([(11, -123), (17, -116), (14, -111), (21, -109), (16, -83)], jacket, ebony, 1.2)
        shape([(1, -116), (11, -112), (13, -117), (14, -108), (7, -111), (1, -107)], '#812e22', ebony, 0.89)
        dot(11, -74, 1.38, brass)
        dot(5, -81, 1.29, brass)
        hatch(-29, -107, 36, 38, 5.1, '#e3bf84', 0.63, 0.43, 0.63)
        hatch(-29, -107, 36, 38, 5.1, '#382c1e', 0.75, -0.53, 0.61)
    # Raised glass and gently curled hand.
    glass(66, -100, 1.05, 0.27)
    shape(
        [
            (49, -100),
            (58, -108),
            (63, -108),
            (64, -114),
            (67, -114),
            (66, -110),
            (73, -110),
            (76, -108),
            (74, -104),
            (74, -100),
            (61, -95),
            (57, -88),
        ],
        skin,
        ebony,
        1.07,
    )
    for i in range(3):
        seg(70, -108 + i * 2.7, 73, -108 + i * 2.7, '#85502f', 0.7)
    shape([(43, -96), (51, -106), (62, -93), (53, -83)], cream, ebony, 0.73)
    shape(
        [
            (-33, -95),
            (-34, -111, -17, -113, -9, -96),
            (-4, -81),
            (13, -78, 25, -82, 45, -102),
            (59, -86),
            (45, -70, 16, -53, -11, -63),
            (-24, -65, -32, -77, -33, -95),
        ],
        grad(0, -105, 0, -62, jlight, jacket, jdark),
        ebony,
        1.18,
    )
    line([(-27, -94), (-18, -89, -19, -78, -10, -76), (-5, -74, 9, -77, 14, -76)], jlight, 1.34, 0.76)
    if not lady:
        for i in range(8):
            seg(-28 + i * 3, -88 + i * 1.5, -21 + i * 3, -76 + i * 0.87, jdark, 0.86)
        for i in range(3):
            dot(47 - i * 3.5, -84 + i * 3, 1.47, brass)
    else:
        for i in range(6):
            dot(48 + i * 1.94, -101 + i * 2.47, 1.47, light)
    # The far hand rests on the knee.
    shape(
        [(15, -65), (25, -71), (36, -71), (42, -69), (44, -64), (44, -60), (40, -61), (36, -66), (28, -63), (24, -64)],
        skin,
        ebony,
        0.9,
    )
    seg(38, -69, 41, -64, '#945535', 0.68)
    glint(78, -129, 4.2)
    pop()


def drinks(x, y, s=1):
    push(x, y, s)
    oval(0, -3, 64, 7, '#281b15', a=0.7)
    for xx in (-36, 36):
        turned_leg(xx, -48, 45, 6.8)
    turned_leg(0, -46, 47, 10)
    oval(0, -47, 59, 10, '#764322', ebony, 1.4)
    oval(0, -51, 61, 9, '#a76535', ebony, 1.23)
    oval(0, -53, 59, 8, '#694127', light, 0.96)
    bottle(-23, -58, 1.29, angle=-0.27)
    # Silver ice pail and ring handles.
    shape(
        [(-44, -80), (-10, -80), (-16, -54), (-37, -54)],
        grad(-44, 0, -12, 0, '#776845', '#cdbb91', '#fff3c8', '#908365', '#d1c9a0', '#fff2c4'),
        ebony,
        1.1,
    )
    for xx in (-42, -12):
        oval(xx, -72, 4, 5, None, brass, 1.55)
    seg(-41, -77, -12, -77, '#746548', 1.05)
    oval(-27, -54, 11, 2.43, '#c6af7a', ebony, 0.83)
    glass(1, -55, 0.82)
    oval(25, -53, 21, 3.1, '#e0cba0', ebony, 1)
    box(14, -60, 22, 6, '#313b35', brass, 0.95)
    oval(25, -60, 11, 3.13, '#192421', brass, 0.86)
    for _ in range(45):
        dot(rnd(17, 33), rnd(-63, -59), 0.69, pick([brass, '#bec9be', ebony]), 0.63)
    seg(34, -61, 46, -69, '#dfcfab', 1.56)
    glint(-35, -72, 4)
    pop()


def carpet(x, y, w, h):
    for i, col in enumerate(['#873b28', '#c99251', '#733327', '#263939', '#f0b76c', '#762e23']):
        d = 3 * i
        shape(
            [
                (x + d + 64, y + d * 0.49),
                (x + w - d - 64, y + d * 0.49),
                (x + w - d, y + h - d * 0.67),
                (x + d, y + h - d * 0.67),
            ],
            col,
            ebony,
            0.55,
        )
    for j in range(5):
        for i in range(12):
            xx = x + 78 + i * (w - 156) / 11
            yy = y + 11 + j * (h - 22) / 4
            shape(
                [(xx - 13, yy), (xx, yy - 4), (xx + 13, yy), (xx, yy + 4)],
                pick(['#b77940', '#384039', '#b98155']),
                '#ca9454',
                0.85,
            )
            oval(xx, yy, 3.25, 1.7, '#d3a868')
    for i in range(38):
        xx = x + 27 + i * (w - 56) / 38
        glint(xx, y + h - 5, 2.68, '#b89d58')


def lounge(x, y, s=1):
    push(x, y, s)
    # 540 by 272 opening. Receding panels give the elevation a little depth.
    box(0, 0, 540, 272, grad(0, 0, 0, 272, '#1b201c', '#3d2517', '#654628', '#382519'), ebony, 1.6)
    for i in range(12):
        yy = 8 + i * 20
        box(6, yy, 528, 12, '#472d1b', ebony, 1)
    shape([(0, 0), (540, 0), (496, 44), (44, 44)], '#644224', ebony, 1.2)
    for x1 in range(70, 530, 48):
        line([(x1, 0), (x1 + (270 - x1) * 0.144, 46)], ebony, 2.7)
    box(32, 26, 476, 184, '#403520', ebony, 1.35)
    for yy in (21, 28, 33):
        shelf(23, yy, 494)
    for xx in (20, 506):
        box(xx, 34, 14, 190, '#633c23', ebony, 1.28)
        seg(xx + 3, 35, xx + 3, 220, brass, 2)
    for xx in (38, 349):
        shelf_unit(xx, 46, 153, 167)
    shape(
        [(0, 272), (34, 208), (506, 208), (540, 272)], grad(0, 208, 0, 272, '#3b251a', '#9b6736', '#54341f'), ebony, 1
    )
    for i in range(13):
        xx = i * 45
        seg(xx, 272, xx + (270 - xx) * 0.2, 208, ebony, 0.82)
    for yy in (212, 219, 232, 248, 269):
        seg(10, yy, 528, yy, ebony, 0.62)
    carpet(46, 214, 448, 53)
    hearth(270, 210)
    for j in range(3):
        fairy_lights(3 + j * 178, 9, 178, 35 if j != 1 else 26, 15)
    fixture(270, 8, 1.25)
    for xx in (55, 485):
        floor_lamp(xx, 222, 1.19)
    for xx, flip, cc in [(131, 1, '#753020'), (409, -1, '#863627')]:
        armchair(xx, 249, 1.1, flip, cc)
        member(xx + flip * 15, 244, 1.05, flip < 0)
        arm(xx, 249, 1.1, flip, cc)
    drinks(270, 259, 1.12)
    for xx in (59, 479):
        glow(xx, 100, 78, '#eeaa47', 0.27)
    for xx in (0, 533):
        box(xx, 1, 7, 270, '#281e15', ebony, 1)
    pop()


def pendant(x, y, s=1):
    push(x, y, s)
    seg(0, 0, 0, 34, ebony, 2.4)
    glow(0, 54, 61, '#ffb444', 0.46)
    dot(0, 49, 6, '#ffe7a4')
    shape(
        [(-19, 47), (-12, 33, 11, 33, 19, 47)],
        grad(-19, 0, 19, 0, '#2c221b', '#b67a31', '#ebc36a', '#6a4021', '#351e14'),
        ebony,
        1.3,
    )
    box(-3, 33, 6, 6, brass, ebony, 0.94, r=1)
    seg(-19, 47, 19, 47, brass, 2)
    pop()


def barrel(cx, cy, s):
    push(cx, cy, s)
    shape(
        [
            (-40, -8),
            (-44, -19, -44, -60, -38, -72),
            (-35, -76, 26, -76, 37, -72),
            (43, -66, 46, -12, 39, -6),
            (24, 0, -23, 0, -40, -8),
        ],
        grad(-41, -38, 42, -37, '#55351d', '#bc8642', '#865422', '#492b17'),
        ebony,
        1.4,
    )
    for i in range(12):
        xx = -38 + i * 6.66
        line([(xx, -71), (xx * 1.14, -57, xx * 1.16, -29, xx, -6)], ebony, 0.91)
        seg(xx + 1, -62, xx + 2, -39, '#e3aa5e', 0.56)
    oval(0, -71, 37, 5, '#8e5c2f', ebony, 1.46)
    for yy in (-65, -49, -23, -10):
        w = 42 if yy in (-49, -23) else 39
        shape(
            [(-w, yy), (0, yy + 6, w - 5, yy + 1, w, yy), (w, yy + 6), (0, yy + 13, -w + 1, yy + 6, -w, yy + 6)],
            '#313934',
            ebony,
            1,
        )
        for i in range(5):
            dot(-36 + i * 17, yy + 4, 1.12, brass)
    metal(-4, -39, 8, 7)
    pop()


def crate(x, y, s):
    push(x, y, s)
    for i in range(6):
        bottle(10 + i * 12, -21, rnd(0.69, 1.01))
    box(0, -28, 80, 28, '#b4844d', ebony, 1.52)
    for i in range(3):
        seg(1, -8.7 * i - 2, 79, -8.7 * i - 2, umber, 1.27)
    for i in range(18):
        xx = rnd(3, 62)
        yy = rnd(-26, -1)
        seg(xx, yy, xx + rnd(2, 15), yy + 0.45, teak, 0.69)
    for xx in (3, 70):
        box(xx, -28, 7, 28, '#cc9e59', ebony, 0.76)
        dot(xx + 3, -6, 1, ebony)
        dot(xx + 3, -22, 1, ebony)
    box(20, -22, 40, 16, '#e6c690', umber, 0.6)
    lettering(40, -11, 'BRUT', 8, umber, bold=True)
    pop()


def vault(x, y):
    push(x, y)
    box(0, 0, 190, 258, '#382518', ebony, 1.66)
    bricks(0, 0, 190, 258, 23, 11, ['#7e4126', '#4a2818', '#73462b', '#513725'], '#bd8444', 0.77)
    box(18, 37, 154, 204, grad(0, 35, 0, 237, '#2b1c16', '#302116', '#121512'), ebony, 1.37)
    mask(16, 31, 158, 210)
    for j in range(7):
        for i in range(6):
            xx = 25 + i * 29 + (j % 2) * 14.5
            yy = 52 + j * 14.5
            for cx, cy in [(xx - 4.2, yy - 3.1), (xx + 4.2, yy - 3.1), (xx, yy + 4.52)]:
                dot(cx, cy, 4.91, ebony)
                dot(cx, cy, 3.8, pick(['#283127', '#202923', '#303122']))
                dot(cx - 0.55, cy - 0.46, 1.79, pick(['#a15e39', '#c89256', '#9b6f3a', '#7f4831']))
                dot(cx - 1.6, cy - 1.7, 0.76, light)
    for i in range(-4, 8):
        for d in (-1, 1):
            seg(24 + i * 29, 37, 24 + i * 29 + d * 112, 149, ebony, 4)
            seg(24 + i * 29, 37, 24 + i * 29 + d * 112, 149, '#986035', 1.8)
    pop()
    shelf(13, 145, 164)
    for i in range(12):
        bottle(25 + i * 12.7, 196, rnd(0.78, 1.03), label=True, foil=bool(i % 2))
    shelf(12, 195, 166)
    for xx in (12, 169):
        box(xx, 35, 8, 205, '#673718', ebony, 1.3)
        seg(xx + 2, 37, xx + 2, 239, '#ac7939', 1.7)
    shelf(10, 33, 170)
    box(0, 0, 190, 258, radial(95, 86, 158, ('#d58139', 0.09), ('#371d12', 0.22), ('#160f0e', 0.66)))
    pendant(95, 0, 1.06)
    barrel(51, 245, 1.17)
    crate(89, 247, 1.06)
    bottle(41, 160, 1.36)
    bottle(62, 160, 1.12, '#462716')
    pop()


def jar(x, y, s=1, c='#9a4822'):
    push(x, y, s)
    box(-8, -22, 16, 22, grad(-8, 0, 8, 0, '#56351e', c, blend(c, '#fbd678', 0.39), c, umber), ebony, 0.82, r=2.46)
    box(-8.8, -23, 17.6, 4, brass, ebony, 1, r=1)
    box(-7, -15, 14, 9, '#ebd79f', umber, 0.67, r=1)
    oval(0, -10, 2.4, 2.98, c)
    seg(-6, -18, -6, -2, '#ffebc6', 1, 0.67)
    pop()


def tin(x, y, s=1):
    push(x, y, s)
    box(-15, -12, 30, 12, grad(-15, 0, 15, 0, '#162226', '#394c41', '#24352d', '#1b2320'), ebony, 1.05, r=2)
    for yy in (-12, -1):
        box(-15, yy, 30, 2, brass, ebony, 0.52)
    oval(0, -6, 7, 3.11, '#ccad60', umber, 0.7)
    dot(0, -6, 1.6, umber)
    pop()


def pantry(x, y):
    push(x, y)
    box(0, 0, 190, 258, grad(0, 0, 0, 255, '#2c1f18', '#ac7647', '#2f261c'), ebony, 1.58)
    for i in range(18):
        xx = 12 + i * 9.7
        seg(xx, 19, xx, 210, ebony, 1.25)
    for row in range(3):
        yy = 79 + row * 43
        if row == 1:
            for j in range(4):
                bottle(29 + j * 12, yy - 1, 0.88, '#6d311e', foil=True)
            for i in range(3):
                for j in range([2, 3, 2][i]):
                    tin(88 + i * 29, yy - 2 - 12 * j, 0.94)
        elif row == 2:
            for j in range(6):
                jar(28 + j * 19, yy - 1, rnd(0.91, 1.44), pick(['#945c1a', '#9f472f', '#6b6324', '#a56033']))
            for i in range(5):
                oval(145, yy - 5.2 * i - 3, 19.5, 4, '#ecd694', ebony, 1.37)
                oval(145, yy - 5.2 * i - 4, 17, 1.8, '#fff0cc', '#a07f4d', 0.87)
        else:
            for j in range(7):
                jar(33 + j * 21, yy - 2, rnd(0.87, 1.18), pick(['#765726', '#ce8037', '#a66228', '#512922']))
        shelf(5, yy, 177)
    for xx in (6, 174):
        box(xx, 13, 9, 175, '#805736', ebony, 1.28)
        seg(xx + 2, 15, xx + 2, 179, brass, 1.4)
    shelf(7, 33, 176)
    shelf(7, 38, 176)
    box(8, 174, 174, 81, '#65432b', ebony, 1.72)
    for j in range(3):
        xx = 13 + j * 56
        box(xx, 181, 51, 65, '#846038', ebony, 1.24)
        box(xx + 6, 186, 39, 54, '#5e422c', ebony, 1.24)
        dot(xx + 43, 213, 3, light)
    box(0, 0, 190, 258, radial(95, 106, 153, ('#ff9843', 0.05), ('#331c13', 0.24), ('#150f0a', 0.67)))
    pendant(95, 0, 1.01)
    # A tea trolley, ready for a little emergency service.
    for xx in (54, 143):
        metal(xx, 189, 4, 58)
        oval(xx + 1, 248, 5.5, 6, ebony, brass, 1)
    for yy in (194, 235):
        box(47, yy, 110, 5, '#986c3c', ebony, 1)
        seg(48, yy, 156, yy, light, 1.35)
    for j in range(2):
        tin(75 + 34 * j, 234)
        tin(75 + 34 * j, 222)
    # Silver cloche and tea service.
    shape(
        [(58, 191), (58, 156, 110, 156, 111, 191)],
        grad(58, 0, 111, 0, '#6c6555', '#bcb595', '#efe4bb', '#847963', '#ddd2ab', '#8c8163'),
        ebony,
        1.3,
    )
    oval(84, 191, 30, 3, '#c1b087', ebony, 1.14)
    oval(84, 164, 5, 3, brass, ebony, 0.96)
    glint(71, 175, 5)
    oval(131, 187, 13, 9, '#ead3ac', ebony, 0.9)
    line([(140, 182), (156, 177, 150, 192, 140, 188)], '#f7e1ae', 2.24)
    oval(131, 180, 13, 2.5, '#663625', '#e6c790', 1.2)
    pop()
