#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Mobile preview + functional QA for dandan-global (Moonlit Minimalist).

Run with:
LD_LIBRARY_PATH=/workspace/tmp/syslibs/usr/lib/x86_64-linux-gnu:/workspace/tmp/syslibs/lib/x86_64-linux-gnu \
  python3 work/dandan-global/preview_mobile.py [url]
"""
import sys, os

from playwright.sync_api import sync_playwright

URL = sys.argv[1] if len(sys.argv) > 1 else "https://dandankong95.github.io/dandan-global/"
OUT = "/workspace/screenshots"
DL = "/workspace/downloads"


def main():
    os.makedirs(OUT, exist_ok=True)
    logs = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        # ---------- mobile ----------
        pg = b.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=3,
                        is_mobile=True, has_touch=True, locale="en-US")
        pg.on("console", lambda m: logs.append(f"{m.type}: {m.text}"))
        pg.on("pageerror", lambda e: logs.append(f"pageerror: {e}"))
        pg.goto(URL, wait_until="networkidle")
        pg.wait_for_timeout(1200)
        pg.screenshot(path=f"{OUT}/dg_mobile_01_hero.png")

        # quiz: answer all seven (first option each time, deliberately mixed)
        picks = [0, 3, 2, 1, 2, 3, 0]
        pg.click("#quiz")
        pg.wait_for_timeout(500)
        pg.screenshot(path=f"{OUT}/dg_mobile_02_quiz.png")
        for i, k in enumerate(picks):
            pg.locator("#opts .opt").nth(k).click()
            pg.wait_for_timeout(360)
            if i == 2:
                pg.screenshot(path=f"{OUT}/dg_mobile_03_quiz_mid.png")
        pg.wait_for_timeout(700)
        name = pg.locator("#resName").inner_text()
        bars = pg.locator("#resBars .bar").count()
        tip = pg.locator("#resTip").inner_text()
        print("RESULT:", name, "| bars:", bars, "| tip:", tip[:60])
        pg.screenshot(path=f"{OUT}/dg_mobile_04_result.png")
        pg.locator("#result").scroll_into_view_if_needed()
        pg.wait_for_timeout(400)
        pg.screenshot(path=f"{OUT}/dg_mobile_05_result_card.png")

        # copy button
        pg.click("#copyBtn")
        pg.wait_for_timeout(400)
        print("COPY:", pg.locator("#copyBtn").inner_text(), "| preview:",
              pg.locator("#sharePreview").inner_text()[:80].replace("\n", " / "))

        # ---------- counter ----------
        pg.locator("#counter").scroll_into_view_if_needed()
        pg.wait_for_timeout(400)
        pg.click("#pasteDemo")
        pg.wait_for_timeout(500)
        print("COUNTS:", pg.locator("#sChars").inner_text(), pg.locator("#sWords").inner_text(),
              pg.locator("#sTags").inner_text(), "| lines:", pg.locator("#sLines").inner_text())
        pg.screenshot(path=f"{OUT}/dg_mobile_06_counter.png")
        pg.click('[data-clean="flatten"]')
        pg.wait_for_timeout(400)
        print("FLATTEN lines:", pg.locator("#sLines").inner_text(),
              "| undo enabled:", pg.locator("#undoBtn").is_enabled())
        pg.click("#undoBtn")
        pg.wait_for_timeout(300)
        print("UNDO lines:", pg.locator("#sLines").inner_text())
        pg.click('.tab[data-plat="youtube"]')
        pg.wait_for_timeout(300)
        print("YT limits:", pg.locator("#limits").inner_text().replace("\n", " | "))

        # full page for the deliverable preview (mobile)
        pg.screenshot(path=f"{OUT}/dg_mobile_full.png", full_page=True)

        # ---------- desktop ----------
        pg2 = b.new_page(viewport={"width": 1440, "height": 900}, device_scale_factor=2)
        pg2.on("pageerror", lambda e: logs.append(f"desktop pageerror: {e}"))
        pg2.goto(URL, wait_until="networkidle")
        pg2.wait_for_timeout(900)
        pg2.screenshot(path=f"{OUT}/dg_desktop_01_hero.png")
        pg2.locator("#quiz").scroll_into_view_if_needed()
        pg2.wait_for_timeout(300)
        pg2.screenshot(path=f"{OUT}/dg_desktop_02_quiz.png")
        pg2.locator("#counter").scroll_into_view_if_needed()
        pg2.wait_for_timeout(300)
        pg2.screenshot(path=f"{OUT}/dg_desktop_03_counter.png")
        pg2.locator("#personas").scroll_into_view_if_needed()
        pg2.wait_for_timeout(300)
        pg2.screenshot(path=f"{OUT}/dg_desktop_04_personas.png")

        print("LOGS:", logs if logs else "none")
        b.close()


if __name__ == "__main__":
    main()
