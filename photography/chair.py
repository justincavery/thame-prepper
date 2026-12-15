"""Fit the chairman's portrait in a circular mount."""

import cv2
import numpy as np
from paths import PHOTOS
from PIL import Image
from press import export

pic = Image.open(PHOTOS / "chairman.jpg").convert("RGB")
ar = np.array(pic).astype("f")
h, w = ar.shape[:2]
y, x = np.mgrid[:h, :w]
# A print with a little negative space to accommodate the oval mat.
v = 1 - 0.5 * ((x / w - 0.55) ** 2 + (y / h - 0.52) ** 2)
t = np.clip((ar - 118) * 1.12 + 118, 0, 255)
t[:, :, 0] *= 1.02
t[:, :, 1] *= 0.948
t[:, :, 2] *= 0.84
t += (1 - v[:, :, None]) * np.array([8, 24, 20])
t = t * v[:, :, None]
t = cv2.copyMakeBorder(t[5:-8], 148, 0, 14, 14, cv2.BORDER_REPLICATE)
t = cv2.copyMakeBorder(t, 0, 72, 0, 0, cv2.BORDER_REFLECT_101)
b = cv2.GaussianBlur(t, (0, 0), 24)
f = np.maximum(0, (np.abs(np.arange(t.shape[0]) - 505) - 325) / 58).clip(0, 1)
a = t + (b - t) * f[:, None, None]
a *= (1 - 0.52 * np.clip((197 - np.arange(len(a))) / 201, 0, 1))[:, None, None]
a += np.random.default_rng(42).standard_normal((*a.shape[:2], 1)) * 1.65
im = Image.fromarray(np.uint8(np.clip(a, 0, 255)))
im = im.crop((93, 3, 953, 863))
export("chairman", im, [900], 90)
