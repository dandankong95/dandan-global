#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the 4-up mobile preview deliverable for dandan-global."""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from playwright.sync_api import sync_playwright

URL = "https://dandankong95.github.io/dandan-global/?v=final3"
SHOTS = "/workspace/screenshots"
OUT = "/workspace/downloads/단단콩_영문미니사이트_모바일_미리보기_2026-12-08.png"
SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SANS_R = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"


def shoot():
    os.makedirs(SHOTS, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=2,
                        is_mobile=True, has_touch=True, locale="en-US")
        pg.goto(URL, wait_until="networkidle")
        pg.wait_for_timeout(1500)
        pg.screenshot(path=f"{SHOTS}/panel_1_hero.png")

        pg.evaluate("document.getElementById('quiz').scrollIntoView({behavior:'instant',block:'start'})")
        pg.wait_for_timeout(600)
        pg.screenshot(path=f"{SHOTS}/panel_2_quiz.png")

        pg.locator("#opts .opt").nth(1).click(); pg.wait_for_timeout(400)
        pg.locator("#opts .opt").nth(2).click(); pg.wait_for_timeout(400)
        pg.locator("#opts .opt").nth(0).click(); pg.wait_for_timeout(400)
        pg.locator("#opts .opt").nth(1).click(); pg.wait_for_timeout(400)
        pg.locator("#opts .opt").nth(3).click(); pg.wait_for_timeout(400)
        pg.locator("#opts .opt").nth(0).click(); pg.wait_for_timeout(400)
        pg.locator("#opts .opt").nth(2).click(); pg.wait_for_timeout(900)
        pg.evaluate("document.querySelector('.quiz-shell').scrollIntoView({behavior:'instant',block:'start'})")
        pg.wait_for_timeout(600)
        pg.screenshot(path=f"{SHOTS}/panel_3_result.png")
        result = pg.locator("#resName").inner_text()

        pg.evaluate("document.getElementById('counter').scrollIntoView({behavior:'instant',block:'start'}); window.scrollBy(0,26)")
        pg.wait_for_timeout(600)
        pg.click("#pasteDemo"); pg.wait_for_timeout(700)
        pg.screenshot(path=f"{SHOTS}/panel_4_counter.png")
        pg.screenshot(path=f"{SHOTS}/dg_mobile_full.png", full_page=True)
        b.close()
    return result


def rounded(im, radius):
    mask = Image.new("L", im.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, im.size[0] - 1, im.size[1] - 1], radius=radius, fill=255)
    out = im.convert("RGBA")
    out.putalpha(mask)
    return out


def compose():
    panels = [
        ("panel_1_hero.png", "01 · Hero"),
        ("panel_2_quiz.png", "02 · 7-question quiz"),
        ("panel_3_result.png", "03 · Result + no-spend tip"),
        ("panel_4_counter.png", "04 · Caption counter"),
    ]
    pw, ph = 300, 649  # 390x844 scaled
    gap = 26
    pad_x, pad_top, pad_bottom = 40, 96, 56
    W = pad_x * 2 + pw * 4 + gap * 3
    H = pad_top + ph + pad_bottom
    canvas = Image.new("RGB", (W, H), (250, 246, 239))
    d = ImageDraw.Draw(canvas)

    # header
    d.ellipse([pad_x, 34, pad_x + 12, 46], fill=(165, 132, 75))
    d.text((pad_x + 22, 28), "MOONLIT MINIMALIST — MOBILE PREVIEW", font=ImageFont.truetype(SANS_B, 15), fill=(110, 88, 52))
    d.text((W - pad_x - d.textlength("dandankong95.github.io/dandan-global", font=ImageFont.truetype(SANS_R, 13)), 30),
           "dandankong95.github.io/dandan-global", font=ImageFont.truetype(SANS_R, 13), fill=(140, 134, 122))
    d.text((pad_x + 22, 48), "2026 Spending Persona & Aesthetic Habit Toolkit · 390 × 844 (iPhone-class viewport) · 2026-12-08",
           font=ImageFont.truetype(SANS_R, 12), fill=(150, 144, 132))

    for i, (fname, label) in enumerate(panels):
        im = Image.open(f"{SHOTS}/{fname}").convert("RGB").resize((pw * 2, ph * 2), Image.LANCZOS)
        im = rounded(im, 36).resize((pw, ph), Image.LANCZOS)
        x = pad_x + i * (pw + gap)
        y = pad_top
        # soft shadow
        sh = Image.new("RGBA", (pw + 24, ph + 24), (0, 0, 0, 0))
        ImageDraw.Draw(sh).rounded_rectangle([12, 12, pw + 12, ph + 12], radius=18, fill=(70, 55, 40, 40))
        sh = sh.filter(ImageFilter.GaussianBlur(9))
        canvas.paste(sh, (x - 12, y - 12), sh)
        canvas.paste(im, (x, y), im)
        d.text((x + 2, y + ph + 14), label, font=ImageFont.truetype(SANS_B, 12), fill=(78, 82, 101))

    canvas.save(OUT, optimize=True)
    print("saved", OUT, canvas.size)


if __name__ == "__main__":
    name = shoot()
    print("result persona:", name)
    compose()
