"""A cross section with a torn turf edge, flinty clay and fine roots in silhouette."""

import random

import cv2
import numpy as np
from paths import PHOTOS
from PIL import Image
from press import export

random.seed(470)
rng = np.random.default_rng(26)
W = 2500
H = 570
X, Y = np.meshgrid(np.linspace(-1, 1, W), np.arange(H))


def smooth(a):
    t = np.clip(a, 0, 1)
    return t * t * (3 - 2 * t)


def scale_noise(w, h=1):
    return cv2.resize(rng.standard_normal((h, w)).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC)


def rock(name, scale, shift):
    tex = cv2.imread(str(PHOTOS / (name + ".jpg")), cv2.IMREAD_GRAYSCALE).astype("f")
    tex = (tex - tex.mean()) / (tex.std() + 0.01)
    return cv2.remap(
        tex,
        ((X * W * 0.5 + W * 0.5) * scale).astype("f"),
        (Y * scale + shift).astype("f"),
        cv2.INTER_LINEAR,
        borderMode=cv2.BORDER_WRAP,
    )


def blur(a, s):
    return cv2.GaussianBlur(a, (0, 0), s)


def col(c):
    return np.array(c, "f")


def mix(a, b, x):
    return a + (b - a) * x[:, :, None]


clay = rock("excavated_soil_wall", 0.82, 102)
flints = rock("farm_soil", 1.18, 765)
root = rock("roots", 0.72, 91)
topsoil = rock("leafy_grass", 1.61, 253)
low = scale_noise(9)
mids = scale_noise(49)
hi = scale_noise(281)
fine = scale_noise(1171)
freq = scale_noise(1529, 543)
# Sketch the lip in the light of the bunker below.
d = Y - 145 * X**2
upper = 36 + 13 * X**2 + 3.1 * low + 3.9 * mids + 1.6 * hi + 1.33 * fine + 1.04 * freq
lower = 264 + 13 * low + 8 * mids + 3.9 * hi + 2.6 * fine + freq * 1.1 + flints * 2.7
edge = lower - d
matte = smooth((edge + 1.4) / 2.8)
noise = scale_noise(88, 19) * 3 + scale_noise(408, 102) * 3.25 + freq * 2.3
depth = smooth((Y - upper - 32) / 84)
soil = flints * 6 + clay * 7.7 + root * 4.2 + noise
soil += 7.5 * ((flints - blur(flints, 3)) + (root - blur(root, 1.3)))
base = (28 + 10 * depth + soil) * (0.53 + 0.47 * smooth((Y - 3) / 68))
base *= 1 - 0.28 * smooth((Y - 78) / 38)
soil = col((1.17, 0.97, 0.76)) * np.maximum(base, 1.0)[..., None] + col((6, 7, 9))
soil *= 1 - 0.68 * smooth((Y - upper - 111) / 171)[:, :, None]
gleam = (
    (0.24 + 0.76 * np.exp(-(((X - 0.06) / 0.83) ** 2))) * (1 - smooth(edge / 25)) * (0.91 + 0.26 * flints)
)
soil += col((52, 29, 8)) * gleam[..., None]
# Green breaking off in small divots at the top.
grass = col((10, 20, 19)) + (6 + topsoil * 4 + noise * 0.49)[..., None] * col((1.0, 1.24, 0.71))
grass = mix(col((10, 20, 19)), grass, smooth(Y / 19))
img = mix(grass, soil, smooth((Y - upper - topsoil * 4.5) / 6))
# Fibrous roots, catching a little light at the broken edge.
roots = np.zeros((H, W), np.uint8)


def stem(x, y, drift, size, length, width, max_depth):
    count = round(length / size)
    dx = drift
    for i in range(count):
        dx = dx * 0.77 + random.gauss(0, size * 0.43) + drift * 0.25
        dy = size * random.uniform(0.26, 1.15)
        x1 = x + dx
        y1 = y + dy
        r = (count - i) / max(1, count)
        cv2.line(
            roots,
            (round(x), round(y)),
            (round(x1), round(y1)),
            random.randint(119, 240),
            max(1, round(width * r)),
            cv2.LINE_AA,
        )
        if max_depth > 0 and i > 1 and r > 0.4 and random.random() < 0.36:
            stem(
                x,
                y,
                random.choice([-1, 1]) * size * 0.62,
                size * 0.79,
                length * random.uniform(0.19, 0.43),
                width * 0.56,
                max_depth - 1,
            )
        x = x1
        y = y1


for i in range(391):
    x = random.randint(0, W - 1)
    y = round(lower[0, x] + 145 * X[0, x] ** 2) - random.randint(8, 81)
    stem(
        x,
        y,
        random.uniform(-1.3, 1.3),
        random.uniform(2.4, 4.7),
        15 + random.random() ** 3 * 93,
        random.uniform(0.84, 3.8),
        2,
    )
q = roots / 255.0
fiber = col((22, 17, 13)) + smooth(edge / 41)[:, :, None] * col((34, 20, 9))
img = mix(img, fiber, q)
matte = np.maximum(matte, q)
img = np.concatenate([img, 255 * matte[:, :, None]], -1)
p = Image.fromarray(np.uint8(np.clip(img, 0, 255)))
export("roots", p, [1800], 85)
