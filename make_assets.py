#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""OG image + touch icon for dandan-global (Moonlit Minimalist)."""
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import math, os

HERE = os.path.dirname(os.path.abspath(__file__))
SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS_R = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"

def f(path, size):
    return ImageFont.truetype(path, size)

def moon_layer(w):
    """RGBA moon disc with soft radial glow (transparent background)."""
    layer = Image.new("RGBA", (w, w), (0, 0, 0, 0))
    r = int(w * 0.30)
    cx = cy = w // 2
    # glow: stacked translucent discs
    glow = Image.new("RGBA", (w, w), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    for i in range(34, 0, -1):
        t = i / 34
        rr = int(r * (1 + 0.28 * t))
        a = int(30 * (1 - t) ** 1.9)
        gd.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=(244, 230, 200, a))
    glow = glow.filter(ImageFilter.GaussianBlur(w * 0.055))
    layer = Image.alpha_composite(layer, glow)
    # disc with vertical gradient
    disc = Image.new("RGBA", (w, w), (0, 0, 0, 0))
    dd = ImageDraw.Draw(disc)
    for y in range(cy - r, cy + r + 1):
        t = (y - (cy - r)) / (2 * r)
        col = (int(255 - 26 * t), int(249 - 44 * t), int(232 - 72 * t), 255)
        dd.line([(cx - r, y), (cx + r, y)], fill=col)
    mask = Image.new("L", (w, w), 0)
    ImageDraw.Draw(mask).ellipse([cx - r, cy - r, cx + r, cy + r], fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(1.2))
    layer.paste(disc, (0, 0), mask)
    # craters, clipped to disc
    crat = Image.new("RGBA", (w, w), (0, 0, 0, 0))
    cd = ImageDraw.Draw(crat)
    for (ox, oy, rr, a) in [(-0.18, 0.16, 0.11, 26), (0.12, 0.26, 0.07, 20), (-0.02, -0.14, 0.05, 16)]:
        x = cx + int(ox * 2 * r); y = cy + int(oy * 2 * r)
        cd.ellipse([x - int(rr * 2 * r), y - int(rr * 2 * r), x + int(rr * 2 * r), y + int(rr * 2 * r)],
                   fill=(150, 118, 76, a))
    crat.putalpha(Image.composite(crat.getchannel("A"), Image.new("L", (w, w), 0), mask))
    layer = Image.alpha_composite(layer, crat)
    return layer

def make_og():
    W, H = 1200, 630
    img = Image.new("RGB", (W, H), (250, 246, 239))
    d = ImageDraw.Draw(img)
    # left text block bg, right night panel
    night_x = 760
    panel = Image.new("RGB", (W - night_x, H), (14, 18, 32))
    pd = ImageDraw.Draw(panel)
    # vertical gradient
    for y in range(H):
        t = y / H
        c = (int(24 - 12 * t), int(29 - 12 * t), int(48 - 18 * t))
        pd.line([(0, y), (W - night_x, y)], fill=c)
    # stars
    import random
    random.seed(7)
    for _ in range(90):
        x = random.randint(0, W - night_x - 1); y = random.randint(0, H - 1)
        a = random.randint(40, 160)
        s = random.choice([1, 1, 1, 2])
        pd.ellipse([x, y, x + s, y + s], fill=(250, 245, 230))
    # orbit rings
    cx, cy = 220, H // 2
    for rr, dash in [(196, False), (250, True)]:
        if dash:
            for deg in range(0, 360, 6):
                a0 = math.radians(deg); a1 = math.radians(deg + 3)
                pd.line([(cx + rr * math.cos(a0), cy + rr * math.sin(a0)),
                         (cx + rr * math.cos(a1), cy + rr * math.sin(a1))],
                        fill=(120, 118, 130), width=1)
        else:
            pd.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], outline=(70, 70, 84), width=1)
    mw = 440
    moon = moon_layer(mw)
    panel = panel.convert("RGBA")
    panel.alpha_composite(moon, (cx - mw // 2, cy - mw // 2))
    panel = panel.convert("RGB")
    img.paste(panel, (night_x, 0))
    # seam line
    d.line([(night_x, 0), (night_x, H)], fill=(226, 216, 200), width=1)

    # small brand mark
    d.ellipse([62, 54, 74, 66], fill=(165, 132, 75))
    d.text((86, 48), "MOONLIT MINIMALIST", font=f(SANS_B, 15), fill=(120, 96, 56))
    d.text((86, 70), "2026 SPENDING PERSONA & HABIT TOOLKIT", font=f(SANS_R, 12), fill=(139, 135, 150))

    # headline
    d.text((60, 150), "Your spending", font=f(SERIF_B, 66), fill=(25, 29, 43))
    d.text((60, 224), "has a personality.", font=f(SERIF_B, 66), fill=(25, 29, 43))
    d.text((60, 306), "Meet yours.", font=f(SERIF_I, 62), fill=(164, 128, 74))

    # rule
    d.line([(62, 400), (538, 400)], fill=(214, 202, 182), width=1)
    # subcopy lines
    subs = [
        "A 30-second quiz that names your 2026 money habit —",
        "four personas, one very specific no-spend tip.",
    ]
    y = 420
    for s in subs:
        d.text((62, y), s, font=f(SANS_R, 19), fill=(78, 82, 101)); y += 30
    # chips
    chips = ["7 questions", "4 personas", "no upload", "free"]
    x = 62
    for c in chips:
        tw = d.textlength(c, font=f(SANS_R, 13))
        d.rounded_rectangle([x, y + 14, x + tw + 26, y + 44], radius=15, outline=(214, 202, 182), width=1, fill=(255, 253, 249))
        d.text((x + 13, y + 21), c, font=f(SANS_R, 13), fill=(78, 82, 101))
        x += tw + 38

    # url bottom left
    d.text((62, H - 54), "dandankong95.github.io/dandan-global", font=f(SANS_R, 14), fill=(139, 135, 150))

    img.save(os.path.join(HERE, "og.png"), optimize=True)

def make_icon():
    S = 512
    img = Image.new("RGB", (S, S), (18, 21, 36))
    d = ImageDraw.Draw(img)
    # rounded square
    mask = Image.new("L", (S, S), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, S - 1, S - 1], radius=int(S * 0.22), fill=255)
    bg = Image.new("RGB", (S, S), (18, 21, 36))
    bd = ImageDraw.Draw(bg)
    for y in range(S):
        t = y / S
        bd.line([(0, y), (S, y)], fill=(int(30 - 12 * t), int(34 - 12 * t), int(56 - 20 * t)))
    # crescent: big circle minus offset circle
    m = Image.new("L", (S, S), 0)
    md = ImageDraw.Draw(m)
    pad = int(S * 0.17)
    md.ellipse([pad, pad, S - pad, S - pad], fill=255)
    md.ellipse([pad + int(S * 0.17), pad - int(S * 0.03), S - pad + int(S * 0.17), S - pad - int(S * 0.03)], fill=0)
    moon = Image.new("RGB", (S, S), (244, 230, 200))
    out = Image.composite(moon, bg, m)
    out.putalpha(mask)
    out.save(os.path.join(HERE, "apple-touch-icon.png"))
    # also 192/512 pngs for favicon-ish use
    out.resize((192, 192), Image.LANCZOS).save(os.path.join(HERE, "icon-192.png"), optimize=True)

if __name__ == "__main__":
    make_og()
    make_icon()
    print("ok")
