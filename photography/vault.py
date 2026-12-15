"""The Chiltern, lower level. A ribbed brick vault over two oak bottle galleries."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import random
from math import cos, pi, sin, sqrt
from random import choice, uniform

from library import flute
from workshop import (
    bevel,
    box,
    bulb,
    darkwood,
    ebony,
    flame,
    geo,
    gold,
    grain,
    lens,
    light,
    line,
    linen,
    marble,
    material,
    orb,
    panel,
    photo,
    polish,
    prop,
    put,
    render,
    rod,
    shader,
    steel,
    turn,
    walnut,
    wood,
)

brick = grain("Brick", "castle_brick_02_red", 0.51, (0.63, 0.69, 0.68), 0.85, 0.55)
stone = grain("Stone", "concrete_wall_006", 0.31, (1.97, 1.94, 1.72), 0.76, 0.66)
chalk = grain("Arch", "plastered_wall_04", 0.57, (0.71, 0.63, 0.54), 0.58, 0.4)
oiled = grain("Cellar oak", "walnut_veneer", (0.17, 0.18, 0.18), (0.64, 0.62, 0.48), 0.43, 0.2, True)
iron = material("Ironwork", "31291f", 0.28, 0.6)
glass_dk = [
    material("Vintage " + str(j), c, 0.18, 0.094)
    for j, c in enumerate(["1e2110", "23251a", "11150c", "181111", "151511", "091011"])
]
foils = [
    material("Foil " + str(j), c, 0.33, 0.32)
    for j, c in enumerate(["493224", "5a1511", "73211b", "1d1714", "152015", "c99743", "998051"])
]
w = 2.58
spring = 2.27
rise = 1.84


def masonry():
    tile = grain("Limestone", "marble_01", 0.51, (0.24, 0.255, 0.3), 0.25, 0.84)
    box(0, 0.8, -0.091, 6.41, 12.85, 0.18, tile, 0.002)
    box(0, 6.82, 2.1, 6.62, 0.24, 4.23, brick)
    box(0, -5.45, 2.1, 6.62, 0.24, 4.23, brick)
    for s in [-1, 1]:
        box(s * 2.85, 0.81, 1.18, 0.15, 12.1, 2.42, brick)
        for z, dx, d, h, m in [
            (0.08, 2.54, 0.48, 0.16, stone),
            (0.179, 2.55, 0.47, 0.045, chalk),
            (2.18, 2.48, 0.46, 0.104, walnut),
            (2.25, 2.51, 0.53, 0.041, gold),
        ]:
            box(s * dx, 0.9, z, d, 11.9, h, m, 0.005)
    m = photo("Vaulted brick", "../photos/castle_brick_02_red.jpg")
    tree = m.node_tree
    b = tree.nodes.new("ShaderNodeBump")
    b.inputs["Distance"].default_value = 0.047
    b.inputs["Strength"].default_value = 0.68
    tex = next(n for n in tree.nodes if n.type == "TEX_IMAGE")
    tree.links.new(tex.outputs["Color"], b.inputs["Height"])
    tree.links.new(b.outputs["Normal"], shader(m).inputs["Normal"])
    vs = []
    fs = []
    uv = []
    for i in range(129):
        a = pi * i / 128
        for y in [-5.47, 6.94]:
            vs.append((w * cos(a), y, spring + rise * sin(a)))
            uv.append((i / 128 * 3.1, y / 2.26))
        if i:
            fs.append((i * 2 - 2, i * 2 - 1, i * 2 + 1, i * 2))
    put("Barrel vault", geo("Barrel vault", vs, fs, m, uv, True), (0, 0, 0))
    for j in range(6):
        y = 6.54 - 2.27 * j
        for s in [-1, 1]:
            box(s * 2.441, y, 1.1, 0.414, 0.331, 2.2, stone, 0.01)
            for z, h, thickness, d in [
                (0.15, 0.295, 0.5, 0.397),
                (0.351, 0.11, 0.46, 0.36),
                (0.44, 0.043, 0.423, 0.361),
                (2.104, 0.094, 0.49, 0.367),
                (2.182, 0.062, 0.5, 0.388),
                (2.26, 0.097, 0.524, 0.43),
            ]:
                box(s * 2.449, y, z, thickness, d, h, chalk, 0.007)
            if j in [1, 2, 3]:
                for z in [1.73, 1.39]:
                    box(s * 2.133, y, z, 0.265, 0.022, 0.03, iron)
                box(s * 2.201, y, 1.56, 0.066, 0.099, 0.46, iron, 0.015)
                for z in (1.358, 1.74):
                    rod(s * 2.025, y, z, 0.083, 0.05, gold)
                rod(s * 2.025, y, 1.552, 0.064, 0.346, linen, 0)
                for k in range(6):
                    angle = k * pi / 3
                    rod(
                        s * 2.025 + 0.069 * cos(angle),
                        y + 0.069 * sin(angle),
                        1.558,
                        0.005,
                        0.35,
                        gold,
                        N=8,
                    )
                light((s * 1.98, y, 1.65), 10, 0.12, (1, 0.61, 0.284))
        arch(0, y, spring, w + 0.036, rise + 0.016, 0.386, 0.34, 31, stone)


def arch(x, y, z, r, h, t, d, count, m):
    for i in range(count):
        v = []
        for dep in [-d * 0.5, d * 0.5]:
            for a, l in [
                ((i + 0.008) * pi / count, 0),
                ((i + 1 - 0.008) * pi / count, 0),
                ((i + 1 - 0.008) * pi / count, t),
                ((i + 0.008) * pi / count, t),
            ]:
                v.append((x + (r - l) * cos(a), dep, z + (h - l) * sin(a)))
        fs = [(0, 1, 2, 3), (4, 7, 6, 5), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (0, 3, 7, 4)]
        b = put("Voussoir", geo("Arch stones", v, fs, m), (0, y, 0))
        bevel(b, 0.005, 2)


def hatch():
    # A heavy oak door and an inset brass grille.
    arch(0, 6.535, 1.5, 1.25, 1.25, 0.25, 0.375, 17, chalk)
    for s in [-1, 1]:
        box(s * 1.125, 6.544, 0.75, 0.25, 0.376, 1.5, chalk)
        box(s * 1.125, 6.544, 1.47, 0.31, 0.4, 0.107, marble)
    for k in range(13):
        x = (k - 6) * 0.152
        h = 1.515 + sqrt(1.02**2 - x * x)
        box(x, 6.516, h / 2, 0.15, 0.13, h, panel, 0.004)
    for z in (0.292, 1.676, 2.064):
        width = 2 if z < 2 else 1.53
        box(0, 6.43, z, width, 0.053, 0.085, ebony)
        for k in range(-4, 5):
            orb(k * width / 9, 6.4, z, 0.017, gold)
    for x in [-0.86, 0.86]:
        box(x, 6.441, 0.976, 0.044, 0.024, 1.92, ebony)
        for z in [0.48, 0.84, 1.22, 1.54]:
            orb(x, 6.418, z, 0.017, gold)
    rod(0, 6.376, 1.105, 0.451, 0.052, iron, rot=(pi / 2, 0, 0), N=64)
    rod(0, 6.341, 1.105, 0.407, 0.032, wood, rot=(pi / 2, 0, 0), N=64)
    rod(0, 6.26, 1.105, 0.11, 0.11, gold, rot=(pi / 2, 0, 0), N=48)
    pts = []
    for k in range(73):
        a = pi * k / 36
        pts.append((0.341 * cos(a), 6.214, 1.105 + 0.341 * sin(a)))
        if k % 12 == 0:
            line([(0, 6.214, 1.105), pts[-1]], 0.017, gold)
    line(pts, 0.028, polish)
    light((0, 5.1, 2.7), 28, 0.91, (0.91, 0.73, 0.49), (0, 6.38, 1.51))
    for s in [-1, 1]:
        prop("wine_barrel_01", s * 1.639, 5.64, 0.01, 1.34, s * 14)
        prop("brass_candleholders", s * 1.64, 5.64, 1.139, 1.16, 0, "holder_02")
        light((s * 1.64, 5.64, 1.61), 4, 0.047, (1, 0.47, 0.12))


def racks():
    # Two galleries of oak bins and an eye-level display shelf.
    profile = [
        (0, 0),
        (0.032, 0),
        (0.038, 0.004),
        (0.039, 0.011),
        (0.038, 0.198),
        (0.036, 0.212),
        (0.025, 0.229),
        (0.014, 0.238),
        (0.013, 0.286),
        (0.015, 0.29),
        (0.015, 0.299),
        (0, 0.3),
    ]
    for s in [-1, 1]:
        for j in range(5):
            y = 5.406 - 2.27 * j
            box(s * 2.696, y, 1.18, 0.05, 1.97, 2.02, darkwood)
            for z, d, h in [
                (0.222, 0.386, 0.067),
                (1.198, 0.448, 0.051),
                (1.675, 0.398, 0.064),
                (2.114, 0.394, 0.071),
            ]:
                box(s * 2.501, y, z, d, 1.99, h, oiled)
                box(s * (2.501 - d / 2), y, z, 0.007, 1.982, 0.011, gold, 0.002)
            for k in range(7):
                box(s * 2.499, y - 0.93 + k * 0.31, 0.713, 0.379, 0.021, 0.937, oiled)
                box(s * 2.499, y - 0.93 + k * 0.31, 1.882, 0.379, 0.021, 0.397, oiled)
            for k in range(4):
                z = 0.26 + k * 0.302
                box(s * 2.511, y, z, 0.36, 1.932, 0.019, oiled)
            for k in range(6):
                yy = y - 0.775 + k * 0.31
                # Bottles rest in pairs and triples. Vary how far each protrudes.
                for h in range(4):
                    for row in range(3 if h != 3 else 4):
                        count = 3 - row % 2
                        for q in range(count):
                            if random.random() < 0.155:
                                continue
                            height = (0.322 + h * 0.302 if h < 3 else 1.776) + row * 0.079
                            ty = yy + 0.091 * (q - (count - 1) * 0.5)
                            rot = (0, -s * pi / 2, 0)
                            off = uniform(-0.043, 0)
                            turn(s * (2.637 + off), ty, height, profile, choice(glass_dk), rot, 16)
                            rod(s * (2.363 + off), ty, height, 0.0167, 0.068, choice(foils), rot=rot, N=12)
                for b in [-1, 1]:
                    iy = yy + b * 0.069
                    label, centre = choice([("burgundy", 0.41), ("bordeaux", 0.21), ("champagne", 0.6)])
                    prop(
                        "wine_bottles_01",
                        s * 2.426,
                        iy,
                        1.223,
                        uniform(1.06, 1.16),
                        -s * 60 + uniform(-19, 32),
                        label,
                        (centre, 0, 0),
                    )
            box(s * 2.323, y, 1.63, 0.047, 1.856, 0.021, linen)
            light((s * 2.28, y, 1.617), 9, 1.744, (1, 0.632, 0.323), (s * 2.477, y, 1.333), 0.057)
            # Reflected lighting in the vault
            box(s * 2.36, y, 2.24, 0.056, 1.862, 0.035, linen)
            light((s * 2.307, y, 2.35), 13, 1.554, (1, 0.481, 0.243), (s * 2.405, y, 2.93), 0.12)
            light((s * 2.011, y, 2.088), 7, 1.071, (0.89, 0.58, 0.322), (s * 2.42, y, 0.847), 0.28)


def pendant(y, top):
    r = 0.266
    z = top - 0.94
    rod(0, y, 3.717, 0.013, 1.087, iron)
    for dz, rad, h, m in [
        (0, 0.157, 0.041, gold),
        (-0.058, 0.083, 0.074, iron),
        (0.05, 0.242, 0.051, iron),
        (0.084, r, 0.031, gold),
        (0.62, r, 0.044, gold),
        (0.667, 0.245, 0.023, iron),
        (0.834, 0.077, 0.068, gold),
    ]:
        rod(0, y, z + dz, rad, h, m, N=8)
    orb(0, y, z - 0.106, 0.043, polish)
    for i in range(8):
        a = pi * i / 4
        x1 = r * cos(a)
        dy = r * sin(a)
        line([(x1, y + dy, z + 0.074), (x1, y + dy, z + 0.63), (0, y, z + 0.831)], 0.011, iron)
        if i % 2 == 0:
            rod(x1 * 0.571, y + dy * 0.571, z + 0.253, 0.016, 0.232, polish)
            orb(x1 * 0.571, y + dy * 0.571, z + 0.423, 0.022, bulb, 0.052)
    light((0, y, z + 0.414), 29, 0.212, (1, 0.559, 0.259))
    light((0, y, z + 0.7), 12, 0.537, (1, 0.618, 0.356), (0, y, 4.1))


def stool(x, y):
    seat = grain("Club leather", "brown_leather", 1.8, (0.12, 0.42, 0.49), 0.42, 0.054)
    turn(
        x,
        y,
        0.76,
        [
            (0, -0.056),
            (0.232, -0.056),
            (0.249, -0.04),
            (0.251, 0.021),
            (0.239, 0.051),
            (0.221, 0.055),
            (0.16, 0.06),
            (0, 0.061),
        ],
        seat,
        N=64,
    )
    for i in range(4):
        a = pi * 0.25 + i * pi / 2
        dx = x + 0.16 * cos(a)
        dy = y + 0.16 * sin(a)
        turn(
            dx,
            dy,
            0,
            [
                (0.023, 0.01),
                (0.021, 0.055),
                (0.024, 0.131),
                (0.031, 0.158),
                (0.026, 0.197),
                (0.022, 0.271),
                (0.029, 0.445),
                (0.033, 0.53),
                (0.041, 0.61),
                (0.038, 0.651),
                (0.037, 0.706),
            ],
            wood,
        )
        rod(dx, dy, 0.033, 0.026, 0.067, polish)
        rod(dx, dy, 0.601, 0.04, 0.019, gold)
    line(
        [(x + 0.193 * cos(pi * i / 48), y + 0.193 * sin(pi * i / 48), 0.243) for i in range(97)],
        0.014,
        polish,
        4,
    )
    rod(x, y, 0.68, 0.231, 0.064, darkwood, 0.004, N=64)
    rod(x, y, 0.708, 0.241, 0.013, gold, N=64)
    for i in range(42):
        r = i * 2 * pi / 42
        orb(x + 0.249 * cos(r), y + 0.249 * sin(r), 0.739, 0.006, gold, n=10)


def taste():
    y = -0.77
    prop("round_wooden_table_01", 0, y, 0, 1.007)
    rod(0, y, 1.015, 0.715, 0.023, walnut, N=96)
    rod(0, y, 1, 0.71, 0.005, polish, N=96)
    rod(0.09, y + 0.04, 1.033, 0.243, 0.012, steel)
    turn(
        0.09, y + 0.04, 1.039, [(0.24, 0), (0.246, 0.009), (0.242, 0.012), (0.235, 0.012), (0.233, 0)], gold
    )
    for s in [-1, 1]:
        stool(s * 1.029, y - 0.13)
        light((s * 1.781, y + 0.564, 0.76), 10, 0.91, (0.394, 0.637, 1.0), (0.19, y + 1.77, 0.04), 0.41)
    prop("wine_bottles_01", 0.057, y + 0.034, 1.039, 1.15, 11, "bordeaux", (0.21, 0, 0))
    prop("wine_bottles_01", 0.203, y + 0.066, 1.039, 1.139, -36, "champagne", (0.6, 0, 0))
    prop("brass_candleholders", -0.381, y + 0.095, 1.029, 0.964, 7, "holder_03", (0.4, 0, 0))
    for i in range(6):
        a = pi * i / 3 + 0.122
        orb(-0.381 + 0.162 * cos(a), y + 0.095 + 0.162 * sin(a), 1.748, 0.009, flame, 0.023)
    orb(-0.381, y + 0.095, 1.829, 0.009, flame, 0.021)
    light((-0.38, y + 0.095, 1.774), 7.4, 0.091, (1, 0.39, 0.119))
    for x, yy in ((0.439, -0.12), (0.327, -0.36)):
        flute(x, y + yy, 1.035)
    light((0.93, y - 0.38, 1.64), 10, 0.106, (1, 0.791, 0.57), (0.04, y, 1.33), 0.6)
    light((0, y, 2.44), 29, 0.938, (1, 0.72, 0.44), (0, y, 1))


if __name__ == "__main__":
    masonry()
    hatch()
    racks()
    pendant(0.866, 3.41)
    pendant(4.62, 3.68)
    taste()
    light((0, -3.872, 2.18), 29, 2.11, (0.57, 0.745, 1.0), (0, 0.328, 0.87))
    light((0, 3.36, 3.7), 35, 1.8, (0.451, 0.685, 0.905), (0, 2.24, 0.1))
    lens((0, -4.26, 1.5), (0, 3.5, 1.633), 21.9, (0, -0.2, 1.38), 3.2)
    name, width, samples = sys.argv[-3:]
    render(name, int(width), round(int(width) * 0.61), int(samples), -0.14)
