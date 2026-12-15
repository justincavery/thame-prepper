"""Film grade and export responsive plates. Operates only on local stills."""

import sys

import cv2
import numpy as np
from paths import OUTPUT, PLATES
from PIL import Image


def export(name, p, widths, quality=88, avif=None):
    for w in widths:
        k = p.resize((w, round(p.height * w / p.width)), Image.Resampling.LANCZOS)
        f = OUTPUT / (name + "-" + str(w) + ".webp")
        k.save(f, quality=quality, method=6, alpha_quality=94)
        print(f.name, k.size, f.stat().st_size, flush=True)
        if avif:
            compact = f.with_suffix(".avif")
            k.save(compact, quality=avif, speed=6)
            print(compact.name, k.size, compact.stat().st_size, flush=True)


def grade(name):
    a = cv2.imread(str(PLATES / (name + ".png")), cv2.IMREAD_UNCHANGED)[:, :, ::-1].astype("f") / 65535.0
    H, W = a.shape[:2]

    def blur(p, s):
        factor = max(1, int(s // 2.2))
        if factor > 1:
            tiny = cv2.resize(p, (W // factor, H // factor), interpolation=cv2.INTER_AREA)
            return cv2.resize(
                cv2.GaussianBlur(tiny, (0, 0), s / factor), (W, H), interpolation=cv2.INTER_LINEAR
            )
        return cv2.GaussianBlur(p, (0, 0), s)

    l = a[:, :, 1] * 0.6 + a[:, :, 0] * 0.3 + a[:, :, 2] * 0.1
    a += np.array([0.012, 0.03, 0.044], "f") * (1 - l[..., None]) ** 2
    a = (a + np.array([0, 0.006, 0.003])) * np.array([0.99, 1.0, 1.02])
    gray = l[:, :, None]
    a = a * 0.90 + gray * 0.10
    # Diffusion around bright points of light and a restrained vignette.
    head = np.maximum(l - 0.71, 0) ** 1.39
    haze = 0.78 * blur(head, W * 0.0031) + 1.4 * blur(head, W * 0.009) + 2 * blur(head, W * 0.028)
    a += haze[:, :, None] * np.array([1.66, 1.08, 0.54])[None, None, :]
    y, x = np.mgrid[0:H, 0:W].astype("f")
    a *= np.clip(1.055 - 0.154 * (((x / W - 0.5) * 2) ** 2 + ((y / H - 0.5) * 2) ** 2), 0.73, 1.03)[
        ..., None
    ]
    a += (l - blur(l, W * 0.00069))[..., None] * 0.32
    a += np.random.default_rng(8).standard_normal((H, W, 1)) * 0.0089
    p = Image.fromarray(np.uint8(np.clip(a * 255 + 0.5, 0, 255)))
    return p


def outside():
    p = Image.open(PLATES / "terrace.png")
    # 1200 x 720 in the compositing grid, with 220 units above the threshold.
    export("hill", p.crop((0, 0, 3000, 1320)), [1800, 3000], quality=86, avif=65)
    export("hill-narrow", p.crop((750, 0, 2250, 1800)), [900, 1500], quality=86, avif=65)
    export("evening", Image.open(PLATES / "sky.png"), [960, 2000], 88)


if __name__ == "__main__":
    if not sys.argv[1:]:
        raise SystemExit("Specify one or more of outside, drawing, cellar and provisions.")
    for name in sys.argv[1:]:
        if name == "outside":
            outside()
        elif name in ["drawing", "cellar"]:
            export(name, grade(name), [1440, 2400], quality=85, avif=65)
        elif name == "provisions":
            export("supper", grade(name), [800, 1440], quality=86, avif=65)
        else:
            raise SystemExit("Unknown plate " + name)
