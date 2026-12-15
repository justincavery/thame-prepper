"""Still life, the committee's emergency rations for two."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import math
import random
from math import cos, pi, radians, sin, sqrt
from random import choice, uniform

import bpy
from mathutils import Matrix, Vector
from workshop import (
    black,
    box,
    bulb,
    darkwood,
    flame,
    geo,
    glass,
    grain,
    lens,
    light,
    line,
    material,
    orb,
    photo,
    polish,
    prop,
    put,
    render,
    rod,
    shader,
    turn,
)

enamel = material("Deep green enamel", "12312e", 0.26, 0.134, bump=0.000026, scale=1600)
amber = material("Wine glass", "14231b", 0.18, 0.04, glass=0.097, bump=0.000011, scale=2048)
foil = material("Foil", "af8139", 0.28, 0.732, bump=0.000093, scale=740)
rim = material("Gilded trim", "e1a74f", 0.22, 0.872, bump=0.000019, scale=1567)
silver = material("Burnished silver", "f1e7db", 0.266, 0.93, bump=0.000086, scale=2174)
mother = material("Mother of pearl", "eee4cc", 0.23, 0.155, bump=0.000005, scale=2441)
champagne = material("Brut", "ffd986", 0.031, 0.0, glass=0.948)
shader(champagne).inputs["IOR"].default_value = 1.335


def disk(x, y, z, r, m, rot=0):
    n = 160
    vertices = [(r * cos(t * 2 * pi / n), r * sin(t * 2 * pi / n), 0) for t in range(n)]
    uv = [(0.5 + u[0] / (2 * r), 0.5 + u[1] / (2 * r)) for u in vertices]
    return put("Label", geo("Label", vertices, [tuple(range(n))], m, uv), (x, y, z), rot)


def bottle(x, y):
    # Punt, shoulders, neck and foil
    profile = [
        (0, 0.024),
        (0.032, 0.0),
        (0.04, 0.0),
        (0.043, 0.002),
        (0.044, 0.008),
        (0.0447, 0.021),
        (0.0447, 0.114),
    ]
    for j in range(28):
        t = j / 27
        profile.append((0.0448 - 0.0285 * (3 * t * t - 2 * t**3), 0.121 + 0.11 * t))
    profile += [
        (0.015, 0.254),
        (0.014, 0.279),
        (0.015, 0.28),
        (0.018, 0.285),
        (0.017, 0.291),
        (0.017, 0.3),
        (0.013, 0.3),
        (0.013, 0.277),
        (0.012, 0.233),
        (0, 0.22),
    ]
    turn(x, y, 0, profile, amber, N=96)
    turn(
        x,
        y,
        0,
        [
            (0.0268, 0.182),
            (0.0164, 0.227),
            (0.0155, 0.242),
            (0.0147, 0.279),
            (0.019, 0.285),
            (0.018, 0.309),
            (0.017, 0.311),
            (0, 0.312),
        ],
        foil,
        N=96,
    )
    turn(x, y, 0, [(0.027, 0.182), (0.0266, 0.186)], enamel, N=96)
    for k in range(34):
        a = k * 2 * pi / 34
        line(
            [
                (x + 0.015 * cos(a), y + 0.015 * sin(a), 0.279),
                (x + 0.019 * cos(a), y + 0.019 * sin(a), 0.289),
                (x + 0.018 * cos(a), y + 0.018 * sin(a), 0.308),
            ],
            0.0003,
            rim,
        )
    # Paper follows the actual cylinder
    label = photo("Head cellarer", "cuvee.png", rough=0.58)
    vs = []
    uv = []
    fs = []
    for j in range(57):
        t = j / 56
        a = (t - 0.5) * 2.59 + 0.197
        for z in (0.028, 0.12):
            vs.append((x + 0.04491 * sin(a), y - 0.04491 * cos(a), z))
            uv.append((t, 0 if z < 0.1 else 1))
        if j:
            fs.append((j * 2 - 2, j * 2, j * 2 + 1, j * 2 - 1))
    put("Paper", geo("Label", vs, fs, label, uv, True), (0, 0, 0))


def coupe(x, y, z, stem, level):
    # Handblown shallow coupes on long engraved stems
    bowl = [
        (0.0024, -0.01),
        (0.0037, -0.007),
        (0.0045, -0.002),
        (0.01, 0),
        (0.019, 0.0016),
        (0.026, 0.004),
        (0.033, 0.008),
        (0.038, 0.013),
        (0.042, 0.019),
        (0.045, 0.026),
        (0.046, 0.032),
        (0.0463, 0.039),
        (0.0463, 0.046),
        (0.0461, 0.047),
        (0.0456, 0.047),
        (0.0452, 0.046),
    ]
    stemware = [
        (0, 0),
        (0.008, 0.002),
        (0.029, 0.0002),
        (0.032, 0.0),
        (0.034, 0.0007),
        (0.034, 0.0013),
        (0.031, 0.002),
        (0.012, 0.003),
        (0.006, 0.0044),
        (0.004, 0.006),
        (0.0033, 0.009),
        (0.0024, 0.019),
        (0.002, 0.059),
        (0.002, 0.071),
    ]
    stemware.extend((r, h + stem) for r, h in bowl)
    stemware.extend((r - 0.0016, h + 0.002 + stem) for r, h in reversed(bowl[3:-4]))
    stemware += [(0, stem + 0.004)]
    turn(x, y, z, stemware, glass, N=104)
    liquid = [(0, 0.0045)] + [(r - 0.00166, h + 0.0021) for r, h in bowl[3:11] if h + 0.0021 < level]
    turn(
        x,
        y,
        z + stem,
        liquid + [(0.04437, level + 0.00035), (0.0405, level), (0.0, level)],
        champagne,
        N=96,
    )
    for k in range(142):
        h = uniform(0.012, level)
        a = uniform(0, 2 * pi)
        r = sqrt(random.random()) * min(0.04, 0.015 + 0.95 * h)
        orb(x + r * cos(a), y + r * sin(a), z + stem + h, uniform(0.0001, 0.00038), glass, n=7)


def roe(x, y, z):
    # Shallow tin and glossy roe, with a folded rim catching the window light
    turn(
        x,
        y,
        z,
        [
            (0, 0),
            (0.036, 0),
            (0.038, 0.0004),
            (0.039, 0.0011),
            (0.039, 0.0026),
            (0.038, 0.0031),
            (0.038, 0.021),
            (0.039, 0.0218),
            (0.0392, 0.0226),
            (0.0387, 0.0234),
            (0.0378, 0.0234),
            (0.037, 0.022),
            (0.0368, 0.002),
            (0, 0.002),
        ],
        rim,
        N=160,
    )
    turn(x, y, z, [(0.0384, 0.0032), (0.0384, 0.0207)], enamel, N=160)
    for dz in (0.0048, 0.0189):
        turn(x, y, z, [(0.03848, dz), (0.03848, dz + 0.00036)], rim, N=128)
    caviars = []
    for hue in ["241a0f", "201d11", "322910", "1a160f", "141311", "12100f", "0e100e", "28241d"]:
        m = material("Oscietra", hue, uniform(0.146, 0.246), 0.078, glass=0.152, bump=0.000012, scale=2958)
        bs = shader(m)
        bs.inputs["Coat Weight"].default_value = 0.372
        bs.inputs["Coat Roughness"].default_value = 0.112
        caviars.append(m)
    rod(x, y, z + 0.016, 0.036, 0.01, black, 0.000076, N=96)
    for layer in range(3):
        for j in range(-14, 15):
            for i in range(-13, 14):
                dx = (i + (0.5 if j % 2 else 0)) * 0.00308 + uniform(-0.00036, 0.00036)
                dy = j * 0.00277 + uniform(-0.00033, 0.00033)
                r = math.hypot(dx, dy)
                if layer == 2 and r > uniform(0.020, 0.036):
                    continue
                if r > 0.0358:
                    continue
                size = uniform(0.00137, 0.00178)
                h = (
                    0.0195
                    + 0.00254 * layer
                    + 0.003 * max(0, 1 - (r / 0.034) ** 2)
                    + uniform(-0.00085, 0.00082)
                )
                a = orb(x + dx, y + dy, z + h, 0.0015, choice(caviars), n=10)
                a.scale = (size / 0.0015, uniform(0.94, 1.083), uniform(0.969, 1.147))


def lid(x, y, z):
    a = radians(57)
    t = (a, 0, radians(-13))
    normal = Matrix.Rotation(t[2], 4, "Z") @ Matrix.Rotation(a, 4, "X") @ Vector((0, 0, 1))
    turn(
        x,
        y,
        z,
        [
            (0, 0),
            (0.039, 0),
            (0.0395, 0.00063),
            (0.0396, 0.0051),
            (0.0394, 0.0056),
            (0.0389, 0.0058),
            (0.0385, 0.0058),
            (0.0373, 0.0045),
            (0.0365, 0.0044),
            (0, 0.0044),
        ],
        rim,
        t,
        N=164,
    )
    label = photo("The Reserve", "rations.png", rough=0.239)
    pos = Vector((x, y, z)) + normal * 0.0046
    disk(*pos, 0.03677, label, t)


def spoon(x, y, z):
    # Carved mother-of-pearl. The committee would never use silver on caviar.
    vs = []
    fs = []
    for i in range(51):
        t = i / 50
        if t < 0.343:
            r = 0.0125 * sqrt(max(0, 1 - ((t - 0.163) / 0.186) ** 2)) + 0.00018
            h = 0.001 + 0.005 * (t / 0.184 - 1) ** 2
        else:
            r = 0.0041 + 0.0046 * math.exp(-(((t - 0.92) / 0.135) ** 2))
            r *= min(1, sqrt(max(0, 1 - ((max(t, 0.95) - 0.95) / 0.051) ** 2)))
            h = 0.00546 + 0.0038 * sin((t - 0.345) * pi * 2 - 0.052)
        for k in range(11):
            a = k / 5 - 1
            q = h + 0.00484 * (a * r / 0.0125) ** 2 if t < 0.343 else h - 0.0017 * a * a
            vs.append((t * 0.118, a * r, q))
            if i and k:
                n = i * 11 + k
                fs.append((n - 12, n - 1, n, n - 11))
    o = put("Pearl spoon", geo("Spoon", vs, fs, mother, smooth=True), (x, y, z), -19)
    b = o.modifiers.new("Body", "SOLIDIFY")
    b.thickness = 0.0018
    b = o.modifiers.new("Carve", "SUBSURF")
    b.levels = 2
    b.render_levels = 2
    for i in range(9):
        orb(
            x + 0.019 + uniform(-0.007, 0.007),
            y - 0.006 + uniform(-0.004, 0.003),
            z + 0.0025 + uniform(-0.00022, 0.0003),
            0.00169,
            choice([m for m in bpy.data.materials if "Oscietra" in m.name]),
        )


def linen_fold():
    linen = material("Damask", "d9c9ae", 0.78, bump=0.00019, scale=1611)
    bs = shader(linen)
    bs.inputs["Sheen Weight"].default_value = 0.21
    vs = []
    fs = []
    for j in range(43):
        for i in range(65):
            t = i / 64
            v = j / 42
            h = (
                0.0037
                + 0.017 * math.exp(-(((t - 0.01 + v * 0.083) / 0.054) ** 2))
                + 0.0041 * sin(t * 17 + 2 * v)
                + 0.0023 * cos(t * 51 - v * 9)
                + 0.005 * v
            )
            vs.append((0.41 * t, 0.152 * v, max(0.001, h)))
            n = j * 65 + i
            if j and i:
                fs.append((n - 66, n - 65, n, n - 1))
    o = put("Ivory linen", geo("Damask", vs, fs, linen, smooth=True), (-0.209, -0.39, 0.001), 7)
    solid = o.modifiers.new("Edges", "SOLIDIFY")
    solid.thickness = 0.00181
    sub = o.modifiers.new("Cloth", "SUBSURF")
    sub.levels = 2
    sub.render_levels = 2


def table():
    planks = grain(
        "Serving table", "black_walnut_veneer_01", (0.914, 1.36, 1.41), (0.161, 0.121, 0.133), 0.359, 0.0091
    )
    box(0, 0, -0.038, 2, 2, 0.076, planks, 0.001, 8)
    linen_fold()
    # a worn, silver salver
    x = 0.0
    y = -0.091
    turn(
        x,
        y,
        0.002,
        [
            (0, 0),
            (0.093, 0),
            (0.097, 0.002),
            (0.099, 0.004),
            (0.108, 0.007),
            (0.112, 0.009),
            (0.113, 0.012),
            (0.112, 0.013),
            (0.108, 0.011),
            (0.098, 0.007),
            (0.09, 0.006),
            (0, 0.006),
        ],
        silver,
        N=144,
    )
    turn(x, y, 0.002, [(0.111, 0.012), (0.1115, 0.0133), (0.1122, 0.0131)], polish, N=144)
    for i in range(180):
        t = i * 2 * pi / 180
        orb(x + 0.105 * cos(t), y + 0.105 * sin(t), 0.012, 0.0013, rim, n=10)
    bottle(-0.078, 0.028)
    coupe(0.053, 0.047, 0, 0.125, 0.0327)
    coupe(0.123, 0.167, 0, 0.131, 0.034)
    lid(-0.057, -0.039, 0.04137)
    roe(0.023, -0.082, 0.008)
    spoon(-0.072, -0.118, 0.009)
    # Second row, deliberately soft through a wide aperture
    for x, y, z in (
        (-0.227, 0.239, 0.23),
        (0.229, 0.296, 0.24),
        (-0.169, 0.245, 0.18),
        (0.305, 0.356, 0.169),
    ):
        prop("brass_candleholders", x, y, 0, z / 0.36, 0, "holder_01", (-0.4, 0, 0))
        orb(x, y, z, 0.0046, flame, 0.011)
        light((x, y, z + 0.004), 0.091, 0.015, (1, 0.56, 0.14))
    box(0, 1.15, 0.62, 3, 0.23, 1.42, darkwood)
    for i in range(25):
        x = uniform(-0.36, 0.26)
        orb(x, uniform(0.322, 0.585), uniform(0.026, 0.147), uniform(0.0015, 0.0044), bulb)
    for x, y, z in ((-0.019, 0.198, 0.176), (-0.196, 0.118, 0.185), (0.189, 0.19, 0.146)):
        prop("brass_candleholders", x, y, 0, z / 0.36, 0, "holder_01", (-0.4, 0, 0))
        orb(x, y, z, 0.0037, flame, 0.011)
        light((x, y, z + 0.004), 0.031, 0.012, (1, 0.56, 0.14))
    for k in range(5):
        r = 0.091 - 0.00084 * k
        turn(0.0, -0.091, 0.002, [(r, 0.006), (r + 0.000136, 0.0062), (r + 0.00024, 0.006)], rim, N=160)
    light((-0.194, -0.109, 0.311), 0.923, 0.214, (1.0, 0.876, 0.676), (-0.01, -0.04, 0.08), 0.278)
    light((0.207, 0.132, 0.231), 0.93, 0.162, (1.0, 0.612, 0.306), (0.03, 0.02, 0.08), 0.177)
    light((0.214, -0.132, 0.158), 0.27, 0.035, (0.69, 0.815, 1.0), (0.0, 0.0, 0.118), 0.281)
    light((-0.167, 0.19, 0.207), 0.46, 0.052, (1.0, 0.688, 0.32), (0.03, 0.023, 0.163), 0.258)
    light((0.012, -0.203, 0.245), 0.14, 0.21, (1.0, 0.947, 0.904), (0.04, -0.104, 0.08), 0.124)


if __name__ == "__main__":
    table()
    lens((0.078, -0.478, 0.269), (-0.004, -0.047, 0.063), 55, (0, -0.071, 0.042), 6.2)
    name, width, samples = sys.argv[-3:]
    render(name, int(width), round(int(width) * 7 / 6), int(samples), 0.11, clamp=8)
