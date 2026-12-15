"""The Chiltern, upper level. Metres, facing the fireplace along +Y."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from math import cos, pi, radians, sin
from random import choice, randint, uniform

import bpy
from mathutils import Matrix, Vector
from workshop import (
    black,
    box,
    bulb,
    darkwood,
    ebony,
    flame,
    geo,
    glass,
    gold,
    grain,
    inventory,
    lens,
    light,
    lightstone,
    line,
    linen,
    marble,
    material,
    orb,
    panel,
    photo,
    picture,
    polish,
    prop,
    put,
    render,
    rod,
    setmaterial,
    shader,
    steel,
    tea,
    tint,
    turn,
    walnut,
    wood,
)


def cabinet(x, y, w, bottom, top):
    z = (bottom + top) / 2
    box(x, y, z, w, 0.06, top - bottom, panel)
    for d, trim in ((0.046, wood), (0.072, gold)):
        for f in [-1, 1]:
            box(x + f * (w / 2 - d), y - 0.038, z, 0.012, 0.014, top - bottom - 2 * d, trim)
            box(x, y - 0.038, z + f * ((top - bottom) / 2 - d), w - 2 * d, 0.014, 0.012, trim)


def surround():
    floor = grain("Parquet", "herringbone_parquet", 0.38, (0.52, 0.38, 0.26), 0.34, 0.21)
    box(0, -1.5, -0.05, 9.4, 8.2, 0.1, floor)
    rug = photo("Ushak carpet", "carpet.jpg", rough=0.98)
    box(0, -0.96, 0.009, 4.97, 3.54, 0.018, darkwood)
    picture(0, -0.96, 0.0185, 4.98, 3.55, rug)
    box(0, 2.4, 2, 9.5, 0.18, 4, wood)
    box(0, -5.7, 2, 9.5, 0.18, 4, wood)
    box(0, -1.5, 3.89, 9.5, 8.1, 0.18, darkwood)
    for s in [-1, 1]:
        box(s * 4.35, -1.5, 1.95, 0.18, 8.1, 3.9, panel)
        for z, d, h, m in [
            (0.09, 0.22, 0.18, darkwood),
            (0.2, 0.25, 0.04, walnut),
            (0.235, 0.22, 0.03, gold),
            (0.93, 0.22, 0.06, walnut),
            (0.98, 0.26, 0.04, wood),
            (1.02, 0.24, 0.02, gold),
            (3.25, 0.25, 0.04, gold),
            (3.29, 0.3, 0.06, wood),
            (3.33, 0.35, 0.04, walnut),
            (3.39, 0.38, 0.07, darkwood),
        ]:
            box(s * 4.31, -1.5, z, d, 8, h, m)
        for j in range(7):
            y = 1.86 - j * 1.04
            for z, h in [(1.98, 1.68), (0.57, 0.53)]:
                for f in [-1, 1]:
                    box(s * 4.245, y + f * 0.42, z, 0.044, 0.024, h, wood)
                    box(s * 4.245, y, z + f * h / 2, 0.044, 0.84, 0.024, wood)
                box(s * 4.245, y, 3.04, 0.04, 0.86, 0.036, gold)
            if j in [1, 3] and s == 1:
                prop("fancy_picture_frame_02", s * 4.22, y, 1.98, 1.24, -90 * s)
            if s == -1 and j == 1:
                prop("ornate_mirror_01", s * 4.22, y, 2, 1.54, -90 * s)
    for x in [-4.18, -2.62, -1.23, 1.23, 2.62, 4.18]:
        box(x, 2, 1.74, 0.19, 0.58, 3.48, wood, 0.013)
        for f in [-1, 1]:
            box(x + 0.065 * f, 1.7, 1.74, 0.018, 0.02, 3.29, gold)
        for z, w, d, h, m in [
            (0.09, 0.27, 0.68, 0.18, darkwood),
            (0.22, 0.25, 0.64, 0.06, walnut),
            (0.27, 0.223, 0.62, 0.034, gold),
            (3.22, 0.21, 0.65, 0.045, walnut),
            (3.25, 0.25, 0.68, 0.027, gold),
            (3.3, 0.29, 0.69, 0.07, wood),
        ]:
            box(x, 2, z, w, d, h, m, 0.008)
    for z, d, h, m in [
        (3.38, 0.66, 0.08, walnut),
        (3.444, 0.74, 0.05, wood),
        (3.48, 0.78, 0.024, gold),
        (3.535, 0.84, 0.08, darkwood),
        (3.62, 0.92, 0.1, walnut),
    ]:
        box(0, 2, z, 8.56, d, h, m, 0.008)
    # Coffers above the library
    for x in [-4.14, -2.78, -1.4, 0, 1.4, 2.78, 4.14]:
        box(x, -1.56, 3.68, 0.17, 7.6, 0.24, walnut)
        box(x, -1.56, 3.565, 0.25, 7.6, 0.038, wood)
        box(x, -1.56, 3.546, 0.17, 7.6, 0.012, gold)
    for y in [1.52, 0.05, -1.42, -2.89, -4.36]:
        box(0, y, 3.66, 8.5, 0.16, 0.28, walnut)
        box(0, y, 3.54, 8.5, 0.23, 0.04, wood)
        box(0, y, 3.51, 8.5, 0.17, 0.014, gold)


def library():
    books = inventory("book_encyclopedia_set_01")
    covers = [
        tint(books[0][1].materials[0], x)
        for x in [
            (1, 0.48, 0.28),
            (0.19, 0.28, 0.29),
            (0.079, 0.36, 0.53),
            (0.12, 0.21, 0.23),
            (0.62, 0.73, 0.77),
            (0.47, 0.48, 0.32),
            (0.62, 0.11, 0.08),
            (0.17, 0.23, 0.22),
        ]
    ]
    for s in [-1, 1]:
        for i, (x, w) in enumerate([(1.93 * s, 1.21), (3.4 * s, 1.37)]):
            for f in [-1, 1]:
                cabinet(x + f * w / 4, 1.81, w / 2 - 0.012, 0.15, 0.8)
                orb(x + f * 0.08, 1.759, 0.6, 0.019, polish)
            for z, h, m in [
                (0.09, 0.18, walnut),
                (0.83, 0.066, wood),
                (0.859, 0.018, gold),
                (0.887, 0.039, walnut),
            ]:
                box(x, 2.01, z, w, 0.64, h, m, 0.005)
            # Bound volumes, sets, small gaps and a few much used shelves.
            for j in range(6):
                z = 0.91 + j * 0.402
                if j:
                    box(x, 2.071, z - 0.02, w, 0.46, 0.04, walnut, 0.006)
                if i == 1 and j in [0, 2, 4]:
                    if j == 0 or (s < 0 and j == 2):
                        for b in range(10):
                            if j == 0 and b in (3, 8):
                                continue
                            label, centre = choice(
                                [("burgundy", 0.41), ("bordeaux", 0.21), ("champagne", 0.6)]
                            )
                            prop(
                                "wine_bottles_01",
                                x + (b - 4.5) * 0.117,
                                2.008,
                                z,
                                uniform(0.95, 1.075),
                                uniform(-37, 35),
                                label,
                                (centre, 0, 0),
                            )
                        continue
                    if s == 1 and j == 4:
                        prop("brass_vase_02", x + 0.14, 2, z, 0.619)
                        prop("antique_ceramic_vase_01", x - 0.065, 2, z, 0.569)
                        continue
                    prop(
                        "antique_ceramic_vase_01" if j == 2 else "horse_statue_01",
                        x,
                        2.04,
                        z,
                        0.77 if j == 2 else 1.33,
                        s * 15,
                    )
                    continue
                q = x - w / 2 + 0.015
                top = x + w / 2 - 0.004
                while q < top - 0.05:
                    colour = choice(covers)
                    tall = uniform(0.246, 0.345)
                    for k in range(randint(3, 10)):
                        l = uniform(0.029, 0.059)
                        if q + l > top:
                            break
                        label, data, mat = choice(books)
                        points = [mat @ v.co for v in list(data.vertices)[::8]]
                        lo = min(v.x for v in points)
                        hi = max(v.x for v in points)
                        obj = put("Volume", data, (0, 0, 0))
                        obj.matrix_world = (
                            Matrix.Translation(Vector((q, 2 + uniform(-0.024, 0.016), z)))
                            @ Matrix.Diagonal((l / (hi - lo), 1.27, tall / 0.237, 1))
                            @ Matrix.Translation(Vector((-lo, 0, 0)))
                            @ mat
                        )
                        setmaterial(obj, 0, colour)
                        q += l + 0.002
                    q += uniform(0.001, 0.025)
            for z in [1.32, 2.12, 2.93, 3.32]:
                box(x, 1.84, z - 0.029, w, 0.022, 0.021, gold)
            # warm pool from each library light
            box(x, 1.587, 3.338, 0.63, 0.03, 0.044, gold)
            box(x, 1.587, 3.31, 0.58, 0.03, 0.011, linen)
            light((x, 1.44, 3.23), 9, 0.71, (1.0, 0.64, 0.35), (x, 2, 2.28), 0.16)


def fireplace():
    # Green chimney breast, pale limestone bolection surround
    box(0, 1.98, 2.16, 2.29, 0.6, 2.42, panel)
    for s in [-1, 1]:
        box(s * 0.82, 1.98, 0.49, 0.63, 0.64, 0.98, panel)
    for w, h, m, d in [(2.132, 1.868, wood, 0.032), (2.065, 1.82, gold, 0.013)]:
        for f in [-1, 1]:
            box(f * w / 2, 1.655, 2.345, d, 0.037, h, m)
            box(0, 1.655, 2.345 + h / 2 * f, w, 0.037, d, m)
    prop("fancy_picture_frame_01", 0, 1.65, 2.27, 2.38)
    box(0, 1.452, 2.933, 0.66, 0.077, 0.03, gold)
    for s in [-1, 1]:
        box(s * 0.22, 1.56, 2.936, 0.018, 0.24, 0.02, gold)
    box(0, 1.455, 2.92, 0.59, 0.049, 0.008, linen)
    light((0, 1.38, 2.89), 4.1, 0.54, (1, 0.69, 0.36), (0, 1.58, 2.1), 0.05)
    box(0, 1.5, 0.045, 2.1, 0.88, 0.09, marble, 0.014)
    box(0, 1.592, 0.092, 1.46, 0.67, 0.018, black, 0.003)
    box(0, 2.078, 0.587, 1.29, 0.04, 1.06, black)
    for s in [-1, 1]:
        box(0.568 * s, 1.75, 0.565, 0.115, 0.59, 0.98, black)
        box(s * 0.773, 1.577, 0.573, 0.39, 0.32, 1.022, marble, 0.013)
        box(s * 0.748, 1.4, 0.61, 0.211, 0.085, 0.86, lightstone, 0.01)
        for i in range(-2, 3):
            rod(s * 0.748 + i * 0.036, 1.36, 0.63, 0.01, 0.704, marble)
        for z, w, d, h, m in [
            (0.155, 0.354, 0.443, 0.139, lightstone),
            (0.244, 0.303, 0.458, 0.04, marble),
            (0.98, 0.273, 0.44, 0.037, marble),
            (1.035, 0.307, 0.477, 0.076, lightstone),
        ]:
            box(s * 0.741, 1.538, z, w, d, h, m, 0.006)
        box(s * 0.517, 1.519, 0.56, 0.035, 0.16, 0.91, gold)
        box(s * 0.561, 1.497, 0.56, 0.031, 0.18, 0.91, black)
    for z, w, d, h, m in [
        (0.999, 1.14, 0.28, 0.036, gold),
        (1.095, 1.89, 0.412, 0.161, marble),
        (1.19, 1.967, 0.43, 0.045, lightstone),
        (1.23, 2.02, 0.46, 0.05, marble),
        (1.28, 2.113, 0.504, 0.05, lightstone),
    ]:
        box(0, 1.552, z, w, d, h, m, 0.008)
    fire = photo("Logs", "ember.jpg", 2.45)
    picture(0, 1.843, 0.547, 1.035, 0.867, fire, True)
    for s in [-1, 1]:
        rod(0.399 * s, 1.297, 0.254, 0.014, 0.305, gold)
        orb(0.399 * s, 1.297, 0.42, 0.032, polish)
    for z in [0.189, 0.248, 0.322]:
        rod(0, 1.297, z, 0.011, 0.819, ebony, rot=(0, pi / 2, 0))
    light((0, 1.305, 0.434), 28, 0.26, (1.0, 0.252, 0.049))
    prop("mantel_clock_01", 0, 1.5, 1.306, 1.11)
    for s in [-1, 1]:
        prop("brass_candleholders", s * 0.761, 1.508, 1.306, 1.06, 0, "holder_02")
        light((s * 0.761, 1.48, 1.73), 1.2, 0.047, (1, 0.47, 0.12))


def chandelier():
    parts = prop("Chandelier_03", 0, -0.7, 3.806, 1.49)
    a = parts[0]
    # The glTF has the decorative glass and the fittings in separate slots.
    # Split the candle bulbs on the two tiers from the brass frame.
    a.data.materials.append(bulb)
    bpy.context.view_layer.update()
    for p in a.data.polygons:
        if p.material_index:
            continue
        pos = a.matrix_world @ p.center
        r = (Vector((pos.x, pos.y + 0.7))).length / 1.49
        z = (pos.z - 3.806) / 1.49
        if (r > 0.304 and z > -0.733) or (0.156 < r < 0.27 and z > -0.658):
            p.material_index = 2
    setmaterial(a, 1, glass)
    a.data.update()
    light((0, -0.7, 2.76), 47, 0.38, (1, 0.635, 0.37))
    light((0, -0.7, 2.32), 25, 1.12, (1, 0.66, 0.42), (0, -0.72, 0.23))


def lamp(x, y, z):
    # A small hand-pleated silk reading lamp
    turn(
        x,
        y,
        z,
        [
            (0, 0),
            (0.114, 0),
            (0.114, 0.022),
            (0.096, 0.029),
            (0.083, 0.041),
            (0.063, 0.043),
            (0.022, 0.093),
            (0.018, 0.403),
            (0.042, 0.425),
            (0.026, 0.466),
            (0.018, 0.468),
        ],
        gold,
    )
    orb(x, y, z + 0.257, 0.095, wood, 0.148)
    vs = []
    fs = []
    N = 112
    for k in range(N):
        a = k * 2 * pi / N
        for r, q in [(0.245, 0.39), (0.164, 0.665)]:
            s = r + (0.009 if k % 2 else 0)
            vs.append((s * cos(a), s * sin(a), q))
        j = k * 2
        n = (k * 2 + 2) % (N * 2)
        fs.append((j, n, n + 1, j + 1))
    sh = put("Pleated silk", geo("Silk", vs, fs, linen), (x, y, z))
    sh.visible_shadow = False
    for h, r in [(0.391, 0.247), (0.664, 0.166)]:
        turn(x, y, z, [(r, h), (r, h + 0.009)], gold)
    orb(x, y, z + 0.696, 0.024, polish)
    light((x, y, z + 0.52), 19, 0.137, (1, 0.51, 0.216))


def flute(x, y, z):
    turn(
        x,
        y,
        z,
        [
            (0.0001, 0),
            (0.036, 0),
            (0.036, 0.0018),
            (0.014, 0.0038),
            (0.005, 0.007),
            (0.003, 0.018),
            (0.0023, 0.091),
            (0.0031, 0.106),
            (0.01, 0.114),
            (0.025, 0.121),
            (0.032, 0.132),
            (0.033, 0.15),
            (0.028, 0.218),
            (0.027, 0.218),
            (0.031, 0.15),
            (0.03, 0.135),
            (0.024, 0.125),
            (0.014, 0.12),
            (0.003, 0.118),
        ],
        glass,
        N=40,
    )
    turn(
        x,
        y,
        z,
        [
            (0, 0.119),
            (0.011, 0.119),
            (0.023, 0.126),
            (0.029, 0.136),
            (0.0309, 0.15),
            (0.0288, 0.179),
            (0, 0.179),
        ],
        tea,
        N=30,
    )


def furnishings():
    for s in [-1, 1]:
        prop("ArmChair_01", 1.22 * s, 0.494 + s * 0.11, 0.014, 1.04, -s * 33 - 11)
        prop("sofa_02", s * 1.95, -1.214, 0.02, 1.346, -s * 77)
        prop("side_table_tall_01", s * 2.087, 0.614, 0.0, 1.14)
        lamp(s * 2.087, 0.614, 0.868)
        prop("potted_plant_01", s * 3.59, 0.48, 0, 1.63 if s > 0 else 1.22, -s * 43)
        if s > 0:
            prop("potted_plant_01", s * 3.36, 0.213, 0, 0.98, 65)
        for i in range(2 if s < 0 else 1):
            pillow = prop(
                "throw_pillows_01",
                s * (1.744 + 0.087 * i),
                -0.49 - 0.39 * i + (s - 1) * 0.243,
                0.561,
                1.0,
                -s * 73 - 18 * i,
                "pillow02",
                (0.21, 0, 0),
            )[0]
            setmaterial(
                pillow,
                0,
                tint(pillow.data.materials[0], (0.46, 0.51, 0.36) if s > 0 else (0.21, 0.41, 0.69)),
            )
    prop("gothic_coffee_table", 0, -0.98, 0.02, (0.92, 0.68, 0.83))
    tray = 0.496
    rod(0, -0.88, tray, 0.294, 0.012, steel)
    turn(
        0,
        -0.88,
        tray,
        [(0.294, 0.0), (0.296, 0.014), (0.295, 0.024), (0.293, 0.024), (0.291, 0.014), (0.29, 0.0)],
        polish,
    )
    # Chilled bottle in a silver bucket
    turn(
        0.154,
        -0.872,
        tray + 0.009,
        [
            (0, 0),
            (0.07, 0),
            (0.075, 0.008),
            (0.077, 0.024),
            (0.101, 0.173),
            (0.103, 0.178),
            (0.103, 0.181),
            (0.099, 0.181),
            (0.097, 0.175),
            (0.072, 0.01),
            (0, 0.01),
        ],
        steel,
        N=64,
    )
    for k in (0, 1):
        cx = 0.154 + (0.096 if k else -0.096)
        ring = [
            (cx + 0.013 * sin(j * pi / 11), -0.907, 0.634 + 0.023 * cos(j * pi / 11)) for j in range(23)
        ]
        line(ring, 0.003, gold)
    turn(0.154, -0.872, tray + 0.009, [(0.099, 0.159), (0.10, 0.166)], polish)
    prop("wine_bottles_01", 0.155, -0.87, tray + 0.025, 1.116, -17, "champagne", (0.6, 0, 0))
    for k in range(13):
        x = 0.154 + 0.064 * cos(k * 2 * pi / 13)
        y = -0.87 + 0.064 * sin(k * 2 * pi / 13)
        box(x, y, 0.674 + uniform(-0.004, 0.008), 0.028, 0.028, 0.028, glass, 0.005, uniform(0, 90))
    flute(-0.035, -0.921, tray + 0.01)
    flute(-0.169, -0.824, tray + 0.01)
    prop("brass_candleholders", -0.451, -0.928, tray - 0.009, 1.14, -7, "holder_01", (-0.4, 0, 0))
    light((-0.451, -0.928, 0.925), 1, 0.033, (1, 0.41, 0.154))
    for k in range(3):
        angle = 9 - 4 * k
        for dz in [0, 0.038]:
            box(
                0.381,
                -1.243,
                0.491 + 0.042 * k + dz,
                0.305,
                0.234,
                0.004,
                [walnut, panel, black][k],
                0.001,
                angle,
            )
        box(0.381, -1.243, 0.51 + 0.042 * k, 0.297, 0.226, 0.035, marble, 0.001, angle)
        box(
            0.235,
            -1.243 - 0.147 * sin(radians(angle)),
            0.51 + 0.042 * k,
            0.01,
            0.234,
            0.041,
            [walnut, panel, black][k],
            0.003,
            angle,
        )
    box(0.381, -1.243, 0.616, 0.15, 0.003, 0.001, gold, 0, 1)
    box(0.381, -1.28, 0.616, 0.09, 0.003, 0.001, gold, 0, 1)


def fairy_lights():
    flex = material("Flex", "342d1e", 0.67)
    warm = material("Fairy lights", "ffbd67", 0.2, emit=37)
    for s in [-1, 1]:
        pts = []
        for i in range(39):
            t = i / 38
            x = s * (1.116 + 3.073 * t)
            z = 3.345 - (0.21 + s * 0.031) * sin(t * pi) + 0.022 * s * sin(t * 4 * pi)
            pts.append((x, 1.388, z))
            if i % 2 == 1:
                drop = uniform(0.021, 0.055)
                rod(x, 1.388, z - drop / 2, 0.0038, drop, flex, N=6)
                orb(x, 1.388, z - drop, 0.013, warm, 0.017, 10)
        line(pts, 0.004, flex, 1)
    for s in [-1, 1]:
        for dx in [-0.115, 0, 0.115]:
            orb(s * 0.761 + dx, 1.504, 1.716 if dx else 1.732, 0.0069, flame, 0.016)
    orb(-0.451, -0.928, 0.903, 0.0078, flame, 0.019)
    for s in [-1, 1]:
        # A readable glint on the champagne glasses
        light((s * 0.8, -1.47, 0.941), 3, 0.064, (1, 0.74, 0.461), (0, -0.8, 0.56), 0.48)


def render_library():
    surround()
    library()
    fireplace()
    chandelier()
    furnishings()
    fairy_lights()
    for m in list(bpy.data.materials):
        if "flame" in m.name:
            p = shader(m)
            p.inputs["Emission Color"].default_value = (1, 0.46, 0.096, 1)
            p.inputs["Emission Strength"].default_value = 31
    # Soft bounce from the open door and two recessed side lights
    light((0, -4.19, 2.46), 51, 3.1, (0.59, 0.812, 1.0), (0, 0.3, 1.1))
    for s in [-1, 1]:
        light((s * 3, -0.744, 3.27), 18, 0.68, (1, 0.51, 0.225), (s * 3, 1.4, 0.65))
        light((s * 3.6, -2.16, 1.7), 14, 0.56, (1, 0.64, 0.358), (s * 1.6, -1, 0.87))
    name, width, samples = sys.argv[-3:]
    lens((0, -5.24, 1.38), (0, 1.6, 1.49), 22.4, (0, 0.96, 1.56), 4.3)
    render(name, int(width), round(int(width) * 0.61), int(samples), 0.36)


if __name__ == "__main__":
    render_library()
