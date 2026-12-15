"""Engraved labels for the reserve. Lettering in the Society's own typefaces."""

import io
import math

import cairosvg
from fontTools.ttLib import TTFont
from paths import PLATES, PROJECT, WORK
from PIL import Image, ImageDraw, ImageFont, ImageOps


def face(file):
    font = TTFont(PROJECT / "assets/fonts" / (file + ".woff2"))
    font.flavor = None
    path = WORK / "fonts" / (file + ".ttf")
    font.save(path)
    return str(path)


bodoni = face("bodoni-moda-600")
italic = face("newsreader-italic-400")
sans = face("dmsans-normal-400")
crest = Image.open(
    io.BytesIO(cairosvg.svg2png(url=str(PROJECT / "assets/crest.svg"), output_width=950, output_height=950))
).convert("RGBA")
gold = "#edcb86"
cream = "#fff0c9"
pine = "#112f2c"


def draw_crest(canvas, x, y, size, light=gold, dark=pine):
    c = crest.resize((size, size), Image.Resampling.LANCZOS)
    temp = ImageOps.colorize(c.convert("L"), light, dark, blackpoint=70, whitepoint=202)
    canvas.paste(temp, (x - size // 2, y - size // 2), c.getchannel("A"))


def lettering(canvas, x, y, strg, file, size, spacing=0, fill=cream):
    font = ImageFont.truetype(file, size)
    d = ImageDraw.Draw(canvas)
    if not spacing:
        d.text((x, y), strg, font=font, anchor="mm", fill=fill)
        return
    w = sum(font.getlength(l) for l in strg) + (len(strg) - 1) * spacing
    x -= w / 2
    for ch in strg:
        d.text((x, y), ch, font=font, fill=fill, anchor="lm")
        x += font.getlength(ch) + spacing


def arc(canvas, strg, r, theta, delta, size, rev=False):
    for i, c in enumerate(strg):
        a = theta + delta * (i - (len(strg) - 1) / 2)
        x = 600 + r * math.sin(math.radians(a))
        y = 600 - r * math.cos(math.radians(a))
        q = Image.new("RGBA", (232, 232))
        lettering(q, 116, 112, c, bodoni, size, fill=gold)
        q = q.rotate(-a + (180 if rev else 0), resample=Image.Resampling.BICUBIC)
        canvas.paste(q, (round(x - 116), round(y - 116)), q)


def caviar():
    p = Image.new("RGB", (1200, 1200), pine)
    d = ImageDraw.Draw(p)
    for i, r in enumerate([587, 574, 556, 541, 452, 445, 424]):
        d.ellipse((600 - r, 600 - r, 600 + r, 600 + r), outline=gold, width=(4, 9, 2, 2, 2, 6, 2)[i])
    for i in range(120):
        x = 600 + 433 * math.sin(i * math.pi / 60)
        y = 600 - 433 * math.cos(i * math.pi / 60)
        d.ellipse((x - 2, y - 2, x + 2, y + 2), fill=gold)
    arc(p, "THAME PREPPERS SOCIETY", 497, 0, 7.045, 66)
    arc(p, "EMERGENCY RATIONS", 496, 180, -7.42, 61, True)
    draw_crest(p, 600, 390, 299)
    for x in [113, 1087]:
        d.polygon([(x - 21, 622), (x, 591), (x + 21, 622), (x, 653)], fill=gold)
    lettering(p, 600, 644, "Oscietra", italic, 187)
    lettering(p, 600, 779, "CAVIAR", bodoni, 67, 16, gold)
    d.line((524, 850, 676, 850), gold, 2)
    lettering(p, 600, 925, "30 g", italic, 49, 6)
    p.save(PLATES / "rations.png")


def wine():
    p = Image.new("RGB", (1140, 1010), "#e9dcc0")
    d = ImageDraw.Draw(p)
    for j, w, c in [(14, 5, "#a5814b"), (28, 3, pine), (43, 2, "#94774c")]:
        d.rectangle((j, j, p.width - j, p.height - j), outline=c, width=w)
    draw_crest(p, 570, 177, 228, pine, "#e9dcc0")
    lettering(p, 570, 383, "Cuvée de Thame", bodoni, 104, fill=pine)
    lettering(p, 570, 532, "BRUT RÉSERVE", sans, 44, 12, "#8a6c38")
    d.line((400, 709, 741, 709), "#957241", 2)
    lettering(p, 570, 796, "Society Selection", italic, 70, fill=pine)
    lettering(p, 570, 908, "OXFORDSHIRE   •   2012", sans, 26, 10, pine)
    p.save(PLATES / "cuvee.png")


caviar()
wine()
