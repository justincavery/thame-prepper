"""Small drawing tools for the Society's illustrations. All units are in plate space."""

import io
import itertools
import math
import random as rng
from functools import lru_cache

import cairocffi as cairo
import numpy as np
from PIL import Image

pi = math.pi
random = rng.random
rnd = rng.uniform
pick = rng.choice
ink = '#252f27'
cream = '#faf4df'


@lru_cache(maxsize=1024)
def channels(c):
    c = c.removeprefix('#')
    if len(c) == 3:
        c = ''.join(v * 2 for v in c)
    return tuple(int(c[i : i + 2], 16) / 255 for i in range(0, 6, 2))


def blend(c1, c2, amount=0.5):
    return '#' + ''.join(
        f'{max(0, min(255, round((a + (b - a) * amount) * 255))):02x}' for a, b in zip(channels(c1), channels(c2))
    )


def grad(x1, y1, x2, y2, *colors):
    g = cairo.LinearGradient(x1, y1, x2, y2)
    return stops(g, colors)


def radial(x, y, r, *colors):
    return stops(cairo.RadialGradient(x, y, 0.01, x, y, r), colors)


def stops(g, colors):
    for i, c in enumerate(colors):
        a = 1
        if isinstance(c, tuple):
            c, a = c
        g.add_color_stop_rgba(i / (len(colors) - 1), *channels(c), a)
    return g


def paint(c, a=1):
    if isinstance(c, tuple):
        c, alpha = c
        a *= alpha
    if isinstance(c, str):
        ctx.set_source_rgba(*channels(c), a)
    else:
        ctx.set_source(c)


def start(w, h, scale=2, seed='Thame'):
    global surface, ctx, ss
    rng.seed(seed)
    ss = scale
    surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, round(w * scale), round(h * scale))
    ctx = cairo.Context(surface)
    ctx.scale(scale, scale)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)


def finish(watercolour=True, intensity=1.0):
    data = io.BytesIO()
    surface.write_to_png(data)
    image = Image.open(data).convert('RGBA')
    if watercolour:
        image = aquatint(image, ss, intensity)
    return image


def publish(image, basename, widths, quality=88, avif=None, step=1):
    for w in widths:
        resized = image.resize((w, round(image.height * w / image.width)), Image.Resampling.LANCZOS)
        if step != 1:
            resized.putalpha(resized.getchannel('A').point(lambda v: round(v / step) * step))
        base = f'assets/art/{basename}-{w}'
        resized.save(base + '.webp', quality=quality, method=6)
        if avif:
            resized.save(base + '.avif', quality=avif[w], speed=6, subsampling='4:2:0', max_threads=3)


def aquatint(image, scale, amt):
    """Irregular pigment, dry ink edges and gentle flecking on the printed part."""
    source = np.asarray(image).copy()
    h, w, _ = source.shape
    gen = np.random.default_rng(42)

    def noise(size):
        shape = (max(2, round(h / size / scale)), max(2, round(w / size / scale)))
        return np.asarray(
            Image.fromarray(gen.standard_normal(shape, dtype=np.float32)).resize((w, h), Image.Resampling.BICUBIC)
        )

    # Small changes of pen direction at two frequencies.
    def wiggle():
        return (noise(0.56) * 0.115 + noise(2.5) * 0.24 + noise(12) * 0.36) * amt * scale

    xmap = np.minimum(w - 1, np.maximum(0, (np.arange(w, dtype=np.float32) + wiggle()).round().astype(np.int32)))
    ymap = np.minimum(
        h - 1, np.maximum(0, (np.arange(h, dtype=np.float32)[:, None] + wiggle()).round().astype(np.int32))
    )
    source = source[ymap, xmap]
    del xmap, ymap
    wash = noise(21) * 4.3 + noise(9) * 3.1 + noise(3.2) * 4.8 + noise(0.7) * 7.5 + noise(0.3) * 5.5
    gold = noise(26) * 3.2 + noise(3.5) * 2.1
    for i in range(3):
        chan = source[:, :, i].astype(np.float32)
        tone = 1 - abs(chan - 139) / 225
        source[:, :, i] = np.clip(chan + amt * tone * (wash + (1 - i) * gold), 0, 255)
    return Image.fromarray(source)


def push(x=0, y=0, s=1, angle=0, sy=None):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(angle)
    ctx.scale(s, sy if sy is not None else s)


def pop():
    ctx.restore()


def end(c=None, edge=None, lw=0.9, a=1):
    if c:
        paint(c, a)
        ctx.fill_preserve()
    if edge:
        paint(edge, a)
        ctx.set_line_width(lw)
        ctx.stroke()
    ctx.new_path()


def box(x, y, w, h, c=None, edge=None, lw=0.9, a=1, r=0):
    if r:
        r = min(r, abs(w / 2), abs(h / 2))
        ctx.new_sub_path()
        for i, (cx, cy) in enumerate([(x + w - r, y + r), (x + w - r, y + h - r), (x + r, y + h - r), (x + r, y + r)]):
            ctx.arc(cx, cy, r, (i - 1) * pi / 2, i * pi / 2)
        ctx.close_path()
    else:
        ctx.rectangle(x, y, w, h)
    end(c, edge, lw, a)


def oval(x, y, rx, ry, c=None, edge=None, lw=0.9, a=1, theta=0):
    if not rx or not ry:
        return
    ctx.save()
    ctx.translate(x, y)
    if theta:
        ctx.rotate(theta)
    ctx.scale(abs(rx), abs(ry))
    ctx.new_sub_path()
    ctx.arc(0, 0, 1, 0, 2 * pi)
    ctx.restore()
    end(c, edge, lw, a)


def dot(x, y, r, c, a=1):
    ctx.new_sub_path()
    ctx.arc(x, y, r, 0, 2 * pi)
    end(c, a=a)


def path(seq, close=True):
    ctx.move_to(*seq[0])
    for p in seq[1:]:
        if len(p) == 2:
            ctx.line_to(*p)
        else:
            ctx.curve_to(*p)
    if close:
        ctx.close_path()


def shape(seq, c=None, edge=None, lw=0.9, a=1):
    path(seq)
    end(c, edge, lw, a)


def line(seq, c=ink, lw=0.9, a=1):
    path(seq, False)
    end(None, c, lw, a)


def seg(x, y, x2, y2, c=ink, lw=0.9, a=1):
    ctx.move_to(x, y)
    ctx.line_to(x2, y2)
    end(None, c, lw, a)


def clip(seq):
    ctx.save()
    path(seq)
    ctx.clip()


def mask(x, y, w, h):
    ctx.save()
    ctx.rectangle(x, y, w, h)
    ctx.clip()


def hatch(x, y, w, h, step=3, c=ink, lw=0.48, angle=-1, a=0.44):
    mask(x, y, w, h)
    n = abs(h * angle)
    start = x - n if angle > 0 else x
    for i in range(1 + int((w + n) / step)):
        xx = start + i * step
        seg(xx, y, xx + h * angle, y + h, c, lw, a)
    pop()


def rough(x, y, x2, y2, fac=0.6, scale=2):
    dist = math.hypot(x2 - x, y2 - y)
    n = max(1, int(dist / scale))
    return (
        [(x, y)]
        + [(x + (x2 - x) * i / n + rnd(-fac, fac), y + (y2 - y) * i / n + rnd(-fac, fac)) for i in range(1, n)]
        + [(x2, y2)]
    )


def waver(points, fac=0.5, scale=3):
    vertices = []
    for a, b in itertools.pairwise(points):
        vertices.extend(rough(*a, *b, fac, scale)[:-1])
    vertices.append(points[-1])
    return vertices


def lettering(x, y, value, size, c=ink, angle=0, face='Liberation Serif', bold=False, italic=False):
    push(x, y, 1, angle)
    ctx.select_font_face(
        face,
        cairo.FONT_SLANT_ITALIC if italic else cairo.FONT_SLANT_NORMAL,
        cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL,
    )
    ctx.set_font_size(size)
    paint(c)
    xx, _yy, w, _h, _, _ = ctx.text_extents(value)
    ctx.move_to(-w / 2 - xx, 0)
    ctx.show_text(value)
    pop()


def glint(x, y, r, c='#fff6b8', a=1):
    shape(
        [
            (x - r, y),
            (x - 0.13 * r, y - 0.12 * r),
            (x, y - 1.6 * r),
            (x + 0.12 * r, y - 0.12 * r),
            (x + r, y),
            (x + 0.12 * r, y + 0.12 * r),
            (x, y + 1.6 * r),
            (x - 0.12 * r, y + 0.12 * r),
        ],
        c,
        a=a,
    )


def glow(x, y, r, c='#ffd184', strength=0.5):
    dot(x, y, r, radial(x, y, r, (c, strength), (c, strength * 0.34), (c, 0)))
