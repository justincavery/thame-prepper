"""Re-light the supplied image at blue hour. Co-ordinates on 925 x 620 source."""

import sys

import cv2
import numpy as np
from paths import PHOTOS, PLATES
from PIL import Image, ImageDraw


def get(name, scale=1):
    im = Image.open(PHOTOS / (name + ".jpg"))
    if scale != 1:
        im.draft("RGB", (im.width // scale, im.height // scale))
    return np.array(im.convert("RGB"))


def pano(pic, w=960, h=480, fov=94, yaw=0, pitch=0, shift=0):
    if isinstance(pic, str):
        pic = get(pic)
    r = np.deg2rad
    z = w / 2 / np.tan(r(fov / 2))
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    y = (0.5 + shift) * h - yy
    x = xx - w * 0.5
    p = r(pitch)
    d = np.cos(p) * z - np.sin(p) * y
    q = np.cos(p) * y + np.sin(p) * z
    a = np.arctan2(x, d) + r(yaw)
    b = np.arctan2(q, np.hypot(x, d))
    s = ((0.5 + a / (2 * np.pi)) % 1) * pic.shape[1]
    t = (0.5 - b / np.pi) * pic.shape[0]
    return cv2.remap(pic, s.astype("f"), t.astype("f"), cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_WRAP)


F = 2.5
c = 527.0
xs, xe = c - 600, c + 600
ys, ye = 130, 850


def clamp(x):
    return np.clip(x, 0, 1)


def smooth(t):
    a = clamp(t)
    return a * a * (3 - 2 * a)


def apply(a, b, t):
    return a + (b - a) * t[..., None]


def rgb(*ar):
    return np.array(ar, dtype=np.float32)


def lum(img):
    return 0.23 * img[..., 0] + 0.68 * img[..., 1] + 0.09 * img[..., 2]


def tone(a, keys):
    return np.stack(
        [np.interp(a, [k[0] for k in keys], [k[ch] for k in keys]) for ch in range(1, 4)], -1
    ).astype("f")


def remap(a, x, y):
    return cv2.remap(
        a, x.astype("f"), y.astype("f"), cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REFLECT_101
    ).astype("f")


def im(a):
    return Image.fromarray(np.uint8(np.clip(a + 0.5, 0, 255)))


def blur(a, n):
    return cv2.GaussianBlur(a, (0, 0), n)


def sharp(a, b=1.1, s=1):
    return a + (a - blur(a, b)) * s


def sky(w=2400, h=1320, angle=0):
    a = pano("kloppenheim_06", w, h, 104, angle - 4, 0, 0.49).astype("f")
    y, x = np.mgrid[:h, :w].astype("f")
    y /= h
    x /= w
    # Dusk gradient, preserving the original highlights of the scattered clouds.
    l = lum(a)
    mask = 0.76 * clamp((l - blur(l, w * 0.017) + 12) / 75) + 0.24 * clamp((l - 185) / 52)
    b = a.copy()
    b[:, :, 0] = 0.94 * a[:, :, 0]
    b[:, :, 1] = 0.9 * a[:, :, 1]
    b[:, :, 2] = 0.84 * a[:, :, 2]
    b += rgb(35, 21, 11) * clamp((l - 172) / 63)[:, :, None]
    top = (
        rgb(15, 35, 52) + (l[:, :, None] - 149) * rgb(0.47, 0.42, 0.33) + mask[:, :, None] * rgb(30, 28, 21)
    )
    mid = (
        rgb(62, 95, 118) + (l[:, :, None] - 187) * rgb(0.6, 0.58, 0.52) + mask[:, :, None] * rgb(36, 30, 27)
    )
    haze = (
        rgb(235, 163, 116) + (l[:, :, None] - 221) * rgb(0.87, 1.3, 1.2) + mask[:, :, None] * rgb(24, 16, 5)
    )
    frac = smooth((y - 0.06) / 0.91)
    d = apply(top, mid, frac)
    d = apply(d, haze, smooth((y - 0.45) / 0.55) * (0.67 + 0.34 * x))
    d += rgb(76, 29, 6) * np.exp(-(((x - 0.81) / 0.26) ** 2 + ((y - 0.99) / 0.2) ** 2))[:, :, None]
    d += rgb(1.0, 0.6, 0.35) * np.maximum(a[:, :, 0] - a[:, :, 2] + 4, 0)[:, :, None] * 0.67
    d = d * 0.78 + b * 0.22
    d *= 1 - 0.15 * (((x - 0.52) * 2) ** 2 + (y - 0.74) ** 2)[:, :, None]
    d += np.random.default_rng(42).standard_normal((h, w, 1)).astype("f") * 1.1
    return im(d)


def ground(src0):
    rng = np.random.default_rng(66)
    y, x = np.mgrid[ys : ye : 1 / F, xs : xe : 1 / F].astype("f")
    h, w = x.shape
    print("Running", w, h, flush=True)

    def maskpoly(path, feather=0.2):
        img = Image.new("L", (w, h))
        draw = ImageDraw.Draw(img)
        draw.polygon([((px - xs) * F, (py - ys) * F) for px, py in path], fill=255)
        return blur(np.array(img).astype("f") / 255, feather * F)

    # The rise of the garden is partly hidden by the terrace in the centre.
    offset = x - c
    absx = abs(offset)
    land = 350 + np.maximum(0, (absx - 140) / 320) ** 1.68 * 74
    lawnY = y - land
    rough = blur(rng.standard_normal((h, w)).astype("f"), F * 0.4) * 1.3
    edge = smooth((lawnY + 1 + rough) / 1.5)
    # Shorter grass at the crest and a larger texture on the nearer slope.
    lawnp = pano("lythwood_field", 3200, 1750, 80, 113, 0, 0.002)
    ly = 1105 + lawnY * (2.18 - 0.002 * np.clip(lawnY, 0, 370))
    lx = 1530 + offset * (2.23 - 0.00083 * np.minimum(lawnY, 390)) + 0.22 * lawnY
    lawn = remap(lawnp, lx, ly)
    lawn0 = remap(src0, x + 1, lawnY * 0.85 + 353)
    a = lum(lawn)
    t = lum(lawn0)
    base = (
        0.27 * (t - blur(t, F))
        + 0.15 * (t - blur(t, F * 7))
        + 0.22 * (t - 76)
        + 0.61 * (a - 100)
        + 0.45 * (a - blur(a, F * 0.74))
    )
    base += 7 * np.cos((offset + 0.12 * lawnY) / (0.5 * lawnY.clip(min=0) ** 0.68 + 9.5)) - 0.055 * absx
    base += 4.5 * np.sin(lawnY / 10 + 0.01 * x)
    # Warm evening light along crest, long shadows in the grass.
    lighting = clamp(1.1 - 0.0031 * lawnY)
    base = base * 0.89 + 68 + lighting * 25 - 0.33 * lawnY
    base += np.exp(-(((lawnY - 15) / 16) ** 2)) * 14
    base -= 15 * smooth((absx - 138) / 242)
    grass = tone(
        base,
        [
            (0, 8, 18, 19),
            (25, 12, 25, 24),
            (60, 23, 42, 32),
            (95, 47, 63, 38),
            (120, 72, 77, 41),
            (150, 111, 101, 55),
            (212, 176, 154, 83),
        ],
    )
    grass += rgb(27, 15, 4) * np.exp(-(((x - 795) / 240) ** 2 + ((y - 374) / 34) ** 2))[:, :, None]
    grass += rng.standard_normal((h, w, 1)).astype("f") * 1.75
    # Bring out the individual blades on the bank.
    turf = get("leafy_grass")
    grf = lum(remap(turf, 1517 + offset * 2.7, lawnY * 4.5 - 139))
    grain = grf - blur(grf, F * 1.7)
    grass += (grain * 0.224 * smooth((lawnY - 5) / 43) * clamp(base / 58))[:, :, None] * rgb(1, 1.1, 0.75)

    # Set the background vegetation back by the width of the gravel drive.
    def gradetrees(trees1):
        a = lum(trees1)
        t = tone(
            a,
            [
                (0, 10, 19, 21),
                (37, 14, 26, 27),
                (82, 41, 53, 42),
                (134, 78, 79, 56),
                (180, 95, 90, 77),
                (250, 160, 139, 112),
            ],
        )
        t += (trees1 - a[:, :, None]) * rgb(0.22, 0.37, 0.35)
        return t

    # A far horizon. Retain the silhouette of the oaks on each side.
    valley = pano("hilly_terrain_01", 2840, 920, 121, 45, 0, 0.2)
    trees1 = remap(valley, 175 + (x + 73), 2 * (317 + 1.35 * (y - 346)))
    mask = clamp((178 - trees1[:, :, 2]) / 91) * smooth((y - 320) / 18)
    treesA = gradetrees(trees1) + rgb(27, 22, 22)
    treesA += np.exp(-(((x - 806) / 184) ** 2 + ((y - 341) / 55) ** 2))[:, :, None] * rgb(105, 48, 20)
    # through the hedges
    for asset, an, midX, midY, scale, dx, dy, limit in [
        ("evening_meadow", -30, 940, 362, 2.1, 251, 360, (0, 420)),
        ("lythwood_field", 118, 256, 395, 2.08, 156, 380, (-100, 430)),
        ("evening_meadow", 102, 350, 312, -2.16, 922, 394, (673, 1165)),
        ("evening_meadow", -30, 627, 355, 1.8, 771, 371, (654, 1018)),
    ]:
        p = pano(get(asset, 2), 2840, 920, 121, an, 0, 0.2)
        xx = midX + (x - dx) * scale
        yy = midY + (y - dy) * abs(scale)
        trees1 = remap(p, xx * 2, yy * 2)
        alpha = (
            smooth((x - limit[0]) / 35)
            * smooth((limit[1] - x) / 35)
            * smooth(yy / 12)
            * smooth(xx / 75)
            * smooth((1420 - xx) / 60)
        )
        if dx == 771:
            alpha *= smooth((807 - x) / 26)
        if dx == 922:
            alpha *= smooth((980 - xx) / 40)
        alpha *= smooth((219 - trees1[:, :, 2]) / 159)
        treesB = gradetrees(trees1)
        treesB += np.exp(-(((x - 800) / 93) ** 2 + ((y - 291) / 64) ** 2))[:, :, None] * rgb(69, 29, 10)
        treesA = apply(treesA, treesB, clamp(alpha / (mask + 0.002)))
        mask = np.maximum(alpha, mask)
    edge = smooth((lawnY + 1 + rough) / 1.5)
    mask = np.maximum((y > 344).astype("f"), mask)
    mask = blur(mask, 0.27 * F)
    frame = apply(treesA, grass, edge)
    del treesA, grass, trees1, lawn, lawn0, turf, grain, grf, lawnp, valley
    # Box hedges running along the edge of the drive.
    p = pano(get("evening_meadow", 3), 2840, 920, 121, -30, 0, 0.2)
    for px, py, scale in [(767, 355, 1.9), (790, 361, 3.8), (261, 353, 3.3), (319, 348, 6.1)]:
        xx = (x - px) * scale + 671
        yy = (y - py) * scale + 353
        hedge = remap(p, xx * 2, yy * 2)
        alpha = (
            smooth((xx - 528) / 55)
            * smooth((807 - xx) / 60)
            * smooth((yy - 200) / 32)
            * smooth((355 - yy) / 12)
        )
        alpha *= clamp((215 - hedge[:, :, 2]) / 143)
        b0 = gradetrees(hedge) + rgb(4, 4, 0)
        if px > 730:
            b0 += rgb(48, 22, 3) * clamp((x - px + 46) / 94)[:, :, None]
        frame = apply(frame, b0, alpha)
        mask = np.maximum(alpha, mask)

    # Gables and pots. An exact roof silhouette keeps the text behind the chimney.
    shape = [
        (315, 345),
        (315.6, 263),
        (312.4, 258),
        (318, 254),
        (327.5, 243),
        (327.5, 207),
        (327, 206),
        (328.3, 205.5),
        (337.3, 205.4),
        (339.7, 208),
        (339.7, 225),
        (342, 224.4),
        (362.2, 205.9),
        (363.4, 205.7),
        (374.5, 216.2),
        (528.8, 216.4),
        (538, 206.9),
        (539.7, 207.5),
        (550.3, 218.8),
        (573.1, 231.7),
        (586.6, 253),
        (638.1, 252.9),
        (675.5, 237.8),
        (688, 231.9),
        (699.1, 228.1),
        (751.2, 284.5),
        (744.2, 286.5),
        (742.2, 309),
        (727.2, 331.2),
        (703, 345.5),
        (659, 349.7),
        (318, 349),
    ]
    mask1 = maskpoly(shape, 0.32)
    orig = remap(src0, x, y)
    # Sharpen architectural details in the original before bringing the lights up.
    orig = sharp(orig, F * 0.55, 0.6)
    l = lum(orig)
    facade = orig * rgb(0.54, 0.49, 0.53) + rgb(7, 14, 18)
    # Trim and chimneys.
    white = smooth((l - 165) / 70)
    facade += rgb(18, 23, 19) * white[:, :, None]
    # Detail on the brickwork
    facade += (l - blur(l, F * 3.0))[:, :, None] * rgb(0.14, 0.14, 0.12)
    fade = smooth((y - 235) / 13) * clamp((l - 33) / 79)
    facade += (
        np.exp(-(((x - 738) / 237) ** 2 + ((y - 243) / 95) ** 2))[:, :, None]
        * rgb(42, 19, 4)
        * (0.5 + fade * 0.5)[:, :, None]
    )
    facade -= rgb(21, 15, 12) * clamp((y - 245) / 75)[:, :, None]
    # Interior lights behind the glazing bars. Preserve uneven glass reflections.
    lights = np.zeros_like(l)
    warm = np.zeros_like(l)
    win1 = [
        (347, 253, 380, 274, 0.78),
        (435, 250, 469, 287, 0.92),
        (520, 253, 554.5, 274.5, 0.20),
        (593, 264, 613, 280, 0.60),
        (688, 261, 709, 278, 0.74),
        (330.3, 303, 335.5, 328, 1),
        (347.4, 303.4, 370.3, 327.5, 1),
        (385, 304, 392, 328, 0.95),
        (429, 305, 435.2, 326.8, 1),
        (466, 305, 472.6, 326.8, 1),
        (507, 303.5, 514.5, 327.5, 1),
        (530, 303, 551, 327.5, 1),
        (564, 306, 570, 327, 0.9),
        (623, 307, 629.9, 325, 0.74),
        (675, 304.5, 684.3, 327.7, 0.76),
        (697.8, 305, 717.2, 327.3, 0.86),
    ]
    for x0, y0, x1, y1, v in win1:
        mid = (x1 + x0) * 0.5
        glass = (
            clamp((x - x0 + 0.3) * 2)
            * clamp((x1 - x + 0.3) * 2)
            * clamp((y - y0 + 0.3) * 2)
            * clamp((y1 - y + 0.3) * 2)
        )
        pane = clamp((177 - l) / 137)
        m = glass * pane
        if v < 0.4:
            continue
        # Different interior levels and positions of table lamps.
        loc = (x - mid) / max(5, x1 - x0)
        elevation = (y - y0) / (y1 - y0)
        spot = 0.4 + 0.53 * np.exp(-(((loc + 0.23) / 0.25) ** 2 + ((elevation - 0.64) / 0.48) ** 2))
        f = v * (0.58 + spot * 0.55 + 0.06 * np.cos(x * 1.7) + 0.035 * np.cos(y * 0.82))
        lights = np.maximum(lights, m**0.88 * f)
        warm = np.maximum(warm, glass * v)
    glow = blur(warm, F * 5.2)
    amber = tone(
        lights,
        [
            (0, 54, 38, 27),
            (0.25, 139, 85, 41),
            (0.5, 201, 125, 63),
            (0.72, 236, 163, 91),
            (0.91, 252, 205, 127),
            (1.03, 255, 228, 166),
        ],
    )
    facade = apply(facade, amber, clamp(lights * 1.7))
    facade += rgb(21, 5, 0) * warm[:, :, None]
    facade += glow[:, :, None] * rgb(57, 22, 8)
    facade += blur(warm, F * 1.2)[:, :, None] * rgb(4, 4, 0)
    # Keep the low garden wall and sweep of gravel in front of the steps.
    wall = maskpoly(
        [
            (295, 345),
            (314, 338),
            (318, 339),
            (573, 340),
            (645, 339),
            (712, 339),
            (747, 352),
            (680, 354),
            (650, 352),
            (336, 351),
            (293, 349),
        ],
        1.2,
    ) * (1 - mask1)
    paving = orig * rgb(0.49, 0.43, 0.48) + rgb(8, 12, 16)
    frame = apply(frame, paving, wall)
    frame = apply(frame, facade, mask1)
    # Bring the original shrubberies back into the foreground.
    hedge = maskpoly(
        [
            (655, 353),
            (660, 335),
            (668, 328),
            (681, 327),
            (694, 330),
            (715, 325),
            (737, 314),
            (765, 320),
            (782, 339),
            (778, 355),
            (750, 360),
        ],
        2,
    )
    hedge *= smooth((orig[:, :, 1] - orig[:, :, 2] - 8) / 36)
    frame = apply(frame, gradetrees(orig) + rgb(19, 13, 2), hedge)
    mask = np.maximum.reduce([mask, mask1, wall, hedge])
    # Coach lights, pools of reflected light on red brick, and a few terrace lights.
    for px, py, energy in [
        (423, 305, 1),
        (478.5, 305, 1),
        (588, 306, 0.75),
        (635, 306, 0.56),
        (302, 333, 0.67),
        (668, 334, 0.55),
        (393, 341, 0.46),
        (490, 341, 0.48),
    ]:
        rad = (x - px) ** 2 + (y - py) ** 2
        halo = np.exp(-rad / 192) * energy
        lamp = (np.exp(-rad / 12) * 0.87 + np.exp(-rad / 1.82) * 2.2) * energy
        frame += rgb(61, 27, 6) * halo[..., None] + rgb(251, 170, 61) * lamp[..., None]
        frame += (
            rgb(55, 23, 4)
            * (np.exp(-(((x - px) / 12) ** 2) - ((y - 338) / 27) ** 2) * energy * clamp((y - py) / 12))[
                ..., None
            ]
        )
    frame += rgb(22, 11, 3) * (np.exp(-(((x - 810) / 141) ** 2) - ((y - 298) / 88) ** 2))[..., None]
    frame += rgb(64, 27, 6) * (np.exp(-(((x - 450) / 66) ** 2) - ((y - 344) / 19) ** 2))[..., None]
    frame += rng.standard_normal((h, w, 1)).astype("f") * 2.0
    # Let highlights roll off gently.
    frame = np.minimum(frame, 238) + 17 * (1 - np.exp(-np.maximum(frame - 238, 0) / 17))
    mask = clamp(mask)
    return im(np.concatenate([frame, (mask * 255)[:, :, None]], -1))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Pass the 925 × 620 source photograph as the only argument.")
    with Image.open(sys.argv[1]) as image:
        if image.size != (925, 620):
            raise SystemExit("The roof and window masks require the original 925 × 620 crop.")
        original = np.asarray(image.convert("RGB"), dtype=np.float32)
    ground(original).save(PLATES / "terrace.png")
    sky().save(PLATES / "sky.png")
