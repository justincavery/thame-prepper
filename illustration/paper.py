"""Small tiling laid-paper grain, also used over the dark green sections."""

import random as rng

import numpy as np
from PIL import Image, ImageDraw


def paper():
    gen = np.random.default_rng(16)
    rng.seed(16)
    grain = gen.normal(124, 29, (224, 224))
    for scale, amp in [(112, 16), (56, 12), (16, 7)]:
        layer = Image.fromarray(gen.normal(0, amp, (scale, scale)).astype('float32'))
        grain += np.array(layer.resize((224, 224), Image.Resampling.BICUBIC))
    texture = Image.fromarray(np.clip(grain, 0, 255).astype('uint8'))
    draw = ImageDraw.Draw(texture)
    for i in range(520):
        xx, yy = rng.randint(0, 222), rng.randint(0, 222)
        draw.line((xx, yy, xx + rng.randint(-2, 3), yy + rng.randint(-1, 1)), fill=rng.randint(12, 244))
    texture.save('assets/art/laid-paper.webp', quality=80, method=6)


if __name__ == '__main__':
    paper()
