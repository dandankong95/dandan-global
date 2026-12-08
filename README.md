# Moonlit Minimalist — 2026 Spending Persona & Aesthetic Habit Toolkit

**Live:** https://dandankong95.github.io/dandan-global/

A single-page, 100% client-side toolkit in natural English, built for global search and
social sharing. No build step, no dependencies, no server.

## What's inside

| Section | What it does |
| --- | --- |
| 30-Second Spending Persona Quiz | 7 questions → 4 personas (Cozy Minimalist / Aesthetic Collector / Intentional Saver / Impulse Dreamer), score bars, copy-to-share summary, 2026 no-spend tip |
| Caption Counter & Line-break Cleaner | Character / word / hashtag / @mention counts with live limits for Instagram, TikTok, X and YouTube Shorts; flatten, space-out, invisible-character and trim cleaners |
| The four personas | Persona cards with habit + risk, for readers who skip the quiz |
| Seven rules for a lower-spend 2026 | Editorial section for search depth |
| FAQ | Accordion + FAQPage JSON-LD |
| More from the maker | Links to live sibling sites only (showroom, tarot, tools, picks, lookbook) |

## Files

- `index.html` — the whole site (CSS + JS inline, one request)
- `og.png` — 1200×630 social card (`make_assets.py` regenerates it)
- `apple-touch-icon.png`, `icon-192.png` — home-screen icons
- `robots.txt`, `sitemap.xml` — crawl hints
- `404.html` — GitHub Pages custom not-found page

## Privacy

Quiz answers and pasted caption text never leave the browser: no fetch, no cookies, no
analytics. The only third-party request is Google Fonts (documented in the page footer).

## Deploy

```bash
git clone https://github.com/dandankong95/dandan-global.git
# copy files in, then
git add -A && git commit -m "feat: Moonlit Minimalist — spending persona quiz + caption counter" && git push
```

GitHub Pages: `main` branch, `/` root.

## Notes

- Platform limits are as of December 2026 and are shown next to each meter so a visitor can
  see what is being checked.
- Ad slot intentionally left out — add an AdSense/Adsterra unit near the counter and above
  the footer once a publisher ID exists.
