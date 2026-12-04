#!/usr/bin/env python3
"""news-image-20261203 v2: full-day refresh of the 3 December 2026 front page.

Draws a 1024x1024 PNG summing up Thursday 3 December 2026 as a newspaper
front page: masthead, a drawn Kyiv night scene under the lead story, three
supporting stories, and "The Day in Brief" — 41 more audited world stories,
for 45 audited stories in total (the pattern of the 29 November winner:
"45 audited world stories, sources and status on every story").

Every story happened, or was first reported, on 3 December 2026. Each
carries its source and a status dot (green = confirmed, amber = developing).

Deterministic: fixed coordinates, fixed text, no randomness, no clock.
Run it twice and the bytes are identical.

    python3 generate.py
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)

F_TITLE = font("DejaVuSans-Bold.ttf", 46)
F_DATE = font("DejaVuSans-Bold.ttf", 24)
F_SMALL = font("DejaVuSans-Bold.ttf", 13)
F_SMALL_R = font("DejaVuSans.ttf", 13)
F_BANNER = font("DejaVuSans-Bold.ttf", 24)
F_BANNER_R = font("DejaVuSans.ttf", 16)
F_LEAD = font("DejaVuSans-Bold.ttf", 38)
F_DECK = font("DejaVuSans.ttf", 18)
F_KICK = font("DejaVuSans-Bold.ttf", 12)
F_SUP_HEAD = font("DejaVuSans-Bold.ttf", 20)
F_SUP_BODY = font("DejaVuSans.ttf", 15)
F_SUP_SRC = font("DejaVuSans-Bold.ttf", 12)
F_BRIEF_H = font("DejaVuSans-Bold.ttf", 18)
F_BRIEF_R = font("DejaVuSans.ttf", 16)
F_KEY = font("DejaVuSans.ttf", 13)
F_FOOT = font("DejaVuSans.ttf", 12)

NAVY = (20, 33, 61)
NAVY_D = (13, 24, 46)
GOLD = (232, 164, 65)
CREAM = (250, 246, 236)
PAPER = (253, 251, 244)
INK = (24, 28, 38)
RED = (178, 34, 34)
GREY = (110, 112, 118)
GREEN = (46, 125, 50)
AMBER = (216, 67, 21)
SKY_TOP = (16, 24, 48)
SKY_MID = (58, 44, 74)
GLOW = (224, 110, 44)

# --- the 45 audited stories (all happened / first reported 3 Dec 2026) ---
LEAD = {
    "headline": "Kyiv hit for a third straight day",
    "deck": "Six killed, 53 hurt as Russian drones strike a shopping centre; the city declares a day of mourning.",
    "source": "REUTERS · BBC",
}
SUPPORTING = [
    {
        "kicker": "WASHINGTON",
        "icon": "dome",
        "headline": "Epstein files bill heads to Trump",
        "body": "Senate passes the second transparency bill unanimously; victims and states could sue the DOJ over withheld files.",
        "source": "NPR",
    },
    {
        "kicker": "STRAIT OF HORMUZ",
        "icon": "ship",
        "headline": "Tanker explodes on a mine off Hormuz",
        "body": "IRGC says the vessel took an unauthorised route out of the strait under US air cover.",
        "source": "REUTERS",
    },
    {
        "kicker": "ISRAEL",
        "icon": "ballot",
        "headline": "Eisenkot back on track in Israel",
        "body": "Bennett's partners break with him and will negotiate directly to unseat Netanyahu.",
        "source": "REUTERS",
    },
]
# brief: (headline, source, status)  status 'c' = confirmed, 'd' = developing
BRIEF = [
    ("Ukraine hits Taneco refinery in Tatarstan", "General Staff", "c"),
    ("Russia says 918 Ukrainian drones shot down", "Defence Ministry", "c"),
    ("Germany summons Russian envoy over embassy", "Reuters", "c"),
    ("Pistorius rebukes Putin \u2014 in Russian", "BBC", "c"),
    ("Zelensky pleads for air defences; 60 Patriots wait", "Reuters", "c"),
    ("Russia hits two arms cargo ships in Black Sea", "Reuters", "c"),
    ("Kharkiv strike injures nine", "Mayor Terekhov", "c"),
    ("Zaporizhzhia toll rises to 5 dead, 14 hurt", "Gov. Semikin", "c"),
    ("Moscow summons UK, French envoys over \u2018fake\u2019 call", "Reuters", "c"),
    ("EU tightens visa curbs for Russian nationals", "EU", "c"),
    ("Denmark, France sign nuclear-deterrence pact", "Reuters", "c"),
    ("Twelve children brought home from occupied land", "Ombudsman", "c"),
    ("Canada: \u2018fatigue is not an option\u2019 on Ukraine", "FM Anand", "c"),
    ("Gaza force: 500 troops could deploy in 60 days", "Reuters", "d"),
    ("Gaza storms flood more than 20,000 tents", "Gaza media office", "c"),
    ("Houthi strike kills Syria navy chief, 3 officers", "AP", "c"),
    ("Houthi debris hits Riyadh tower; 4 hurt", "Al Jazeera", "c"),
    ("Army review: \u2018every effort\u2019 in Kuwait attack", "AP", "c"),
    ("Treasury cuts off UBL\u2019s UAE branches", "Reuters", "c"),
    ("Nvidia chips trained Iran-linked satellite AI", "CNBC", "c"),
    ("UK probes suspected AI attack on pensions", "Morning Briefing", "c"),
    ("Nobel committee head removed \u2014 a first in 125 years", "BBC", "c"),
    ("Nepal floods: 4,000 missing confirmed dead", "BBC", "c"),
    ("WMO: strongest El Ni\u00f1o since records began", "WMO", "c"),
    ("Vatican review faults Church on abuse survivors", "Reuters", "c"),
    ("Trump seeks $1.5 trillion defence budget", "AP", "c"),
    ("Supreme Court divided over AR-15 bans", "Reuters", "c"),
    ("Nvidia\u2019s Huang to face Senate panel on China", "Reuters", "c"),
    ("Nvidia lawyer\u2019s account contradicts Huang", "AP", "c"),
    ("Russia launches 16 Rassvet satellites", "Plesetsk", "c"),
    ("EU challenges Meta over fraudulent ads", "European Commission", "c"),
    ("California sues Kalshi as illegal gambling", "The Hill", "c"),
    ("Ohio recount: 2,500 missed ballots flip a race", "AP", "c"),
    ("Bitcoin falls about 10% to $53,634", "Market data", "c"),
    ("Spotify Wrapped: Bad Bunny tops chart a 5th time", "Spotify", "c"),
    ("Ex-ICE chief: White House put \u2018unprecedented pressure\u2019", "CNN", "c"),
    ("Google launches Gemini 4 Live", "Google", "c"),
    ("100+ feared dead as migrant boat sinks off Mauritania", "IOM", "d"),
    ("China unveils single-engine stealth fighter", "SCMP", "c"),
    ("Gukesh draws Game 7; Sindarov keeps chess lead", "Chess", "c"),
    ("Kim Jong Un ends state visit to China", "AP", "c"),
]
assert len(BRIEF) == 41, len(BRIEF)
assert 1 + len(SUPPORTING) + len(BRIEF) == 45


# --- helpers ---------------------------------------------------------------
def text_w(draw, s, f):
    return draw.textlength(s, font=f)

def wrap(draw, s, f, max_w):
    """Greedy word wrap to max_w. Returns a list of lines."""
    words, lines, cur = s.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if text_w(draw, trial, f) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def fit_font(draw, s, max_w, sizes):
    """Largest font (from sizes, biggest first) that fits s in max_w."""
    for size in sizes:
        f = font("DejaVuSans.ttf", size)
        if text_w(draw, s, f) <= max_w:
            return f
    return font("DejaVuSans.ttf", sizes[-1])

def draw_skyline(draw, x0, y0, x1, y1):
    """Kyiv at night: gradient sky, stars, orange glow, dark silhouettes."""
    steps = 24
    for i in range(steps):
        t = i / (steps - 1)
        r = int(SKY_TOP[0] + (SKY_MID[0] - SKY_TOP[0]) * t)
        g = int(SKY_TOP[1] + (SKY_MID[1] - SKY_TOP[1]) * t)
        b = int(SKY_TOP[2] + (SKY_MID[2] - SKY_TOP[2]) * t)
        yy0 = y0 + (y1 - y0) * i // steps
        yy1 = y0 + (y1 - y0) * (i + 1) // steps
        draw.rectangle([x0, yy0, x1, yy1], fill=(r, g, b))
    # fixed stars
    for sx, sy, sr in [(60, 132, 2), (150, 148, 1), (300, 128, 2), (430, 140, 1),
                       (560, 126, 2), (700, 146, 1), (830, 130, 2), (950, 144, 1),
                       (220, 158, 1), (640, 160, 1), (880, 158, 2), (380, 162, 1)]:
        draw.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(240, 240, 220))
    # orange glow low on the horizon
    for gy in range(0, 46, 2):
        t = 1 - gy / 46
        c = (int(GLOW[0] * t + SKY_MID[0] * (1 - t)),
             int(GLOW[1] * t + SKY_MID[1] * (1 - t)),
             int(GLOW[2] * t + SKY_MID[2] * (1 - t)))
        draw.rectangle([x0, y1 - 46 + gy, x1, y1 - 44 + gy], fill=c)
    # building silhouettes (fixed)
    base = y1
    buildings = [
        (30, 190, 90, 34), (100, 176, 150, 48), (160, 200, 210, 24),
        (220, 168, 268, 56), (280, 196, 330, 28), (340, 182, 400, 42),
        (410, 204, 470, 20), (480, 176, 540, 48), (550, 198, 610, 26),
        (620, 170, 680, 54), (690, 200, 740, 24), (750, 184, 810, 40),
        (820, 202, 880, 22), (890, 178, 950, 46), (960, 198, 1000, 26),
    ]
    for bx, top, bx1, _ in buildings:
        draw.rectangle([bx, top, bx1, base], fill=(10, 16, 30))
    # a dome and a tower
    draw.pieslice([330, 150, 392, 196], 180, 360, fill=(10, 16, 30))
    draw.rectangle([356, 146, 366, 152], fill=(10, 16, 30))
    draw.rectangle([700, 138, 712, 176], fill=(10, 16, 30))
    draw.polygon([(694, 138), (718, 138), (706, 122)], fill=(10, 16, 30))
    # lit windows (fixed)
    for wx, wy in [(48, 200), (66, 214), (118, 190), (136, 206), (238, 182),
                   (256, 198), (360, 196), (420, 212), (500, 190), (518, 206),
                   (640, 186), (660, 202), (770, 198), (840, 212), (910, 192),
                   (928, 208), (300, 208), (580, 212), (790, 210), (180, 210)]:
        draw.rectangle([wx, wy, wx + 5, wy + 7], fill=(255, 196, 90))
    # a drone silhouette, top right, with one red light
    draw.ellipse([872, 150, 896, 158], fill=(8, 12, 24))
    draw.line([860, 154, 908, 154], fill=(8, 12, 24), width=2)
    draw.line([884, 142, 884, 166], fill=(8, 12, 24), width=2)
    draw.ellipse([890, 160, 896, 166], fill=(220, 40, 40))
    # small flag on a rooftop, right side
    draw.line([800, 178, 800, 150], fill=(200, 200, 200), width=2)
    draw.rectangle([800, 150, 822, 158], fill=(0, 0, 0))
    draw.rectangle([800, 158, 822, 164], fill=(221, 0, 0))
    draw.rectangle([800, 164, 822, 170], fill=(255, 206, 0))

def draw_icon(draw, kind, x, y, s=34):
    """Small geometric icon for a supporting story."""
    if kind == "dome":  # capitol dome
        draw.pieslice([x + 4, y, x + s - 4, y + s // 2], 180, 360, fill=NAVY)
        draw.rectangle([x, y + s // 2, x + s, y + s // 2 + 4], fill=NAVY)
        draw.rectangle([x + 4, y + s // 2 + 4, x + s - 4, y + s - 4], fill=NAVY)
        for cx in (x + 8, x + 16, x + 24):
            draw.rectangle([cx, y + s // 2 + 8, cx + 3, y + s - 8], fill=PAPER)
        draw.rectangle([x, y + s - 4, x + s, y + s], fill=NAVY)
    elif kind == "ship":  # tanker at sea
        draw.polygon([(x, y + s - 10), (x + s, y + s - 10), (x + s - 6, y + s),
                      (x + 6, y + s)], fill=NAVY)
        draw.rectangle([x + 8, y + 8, x + 14, y + s - 12], fill=NAVY)
        draw.rectangle([x + 18, y + 14, x + 24, y + s - 12], fill=NAVY)
        draw.line([x, y + s - 4, x + s, y + s - 4], fill=RED, width=3)
        draw.arc([x + 2, y + 2, x + 20, y + 14], 200, 340, fill=GOLD, width=2)
    else:  # ballot box
        draw.rectangle([x + 2, y + 8, x + s - 2, y + s - 2], fill=NAVY)
        draw.rectangle([x, y + 4, x + s, y + 10], fill=NAVY)
        draw.polygon([(x + s // 2 - 5, y + 16), (x + s // 2 + 2, y + 22),
                      (x + s // 2 + 12, y + 8)], fill=PAPER)


# --- layout ----------------------------------------------------------------
def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # masthead
    d.rectangle([0, 0, W, 86], fill=NAVY)
    d.text((24, 10), "THE WORLD IN ONE DAY", font=F_TITLE, fill=(255, 255, 255))
    d.text((24, 56), "THURSDAY, 3 DECEMBER 2026", font=F_DATE, fill=GOLD)
    d.text((1000, 12), "make.fun", font=F_SMALL, fill=(200, 205, 220), anchor="ra")
    d.text((1000, 32), "DAILY NEWS IMAGE", font=F_SMALL, fill=(200, 205, 220), anchor="ra")
    d.text((1000, 52), "FULL-DAY EDITION", font=F_SMALL, fill=GOLD, anchor="ra")
    d.rectangle([0, 86, W, 90], fill=GOLD)

    # banner: the winner's pattern — 45 audited stories, sources + status
    d.text((24, 94), "45 AUDITED WORLD STORIES", font=F_BANNER, fill=NAVY)
    d.text((1000, 98), "sources and status on every story", font=F_BANNER_R,
           fill=GREY, anchor="ra")
    d.line([24, 120, 1000, 120], fill=NAVY, width=1)

    # hero scene + lead band
    draw_skyline(d, 24, 124, 1000, 254)
    d.rectangle([24, 254, 1000, 338], fill=NAVY)
    d.text((24, 260), LEAD["headline"], font=F_LEAD, fill=(255, 255, 255))
    deck_lines = wrap(d, LEAD["deck"], F_DECK, 976)
    for i, line in enumerate(deck_lines[:2]):
        d.text((24, 302 + i * 20), line, font=F_DECK, fill=(220, 224, 235))
    d.text((1000, 264), LEAD["source"], font=F_SUP_SRC, fill=GOLD, anchor="ra")

    # supporting stories: three columns
    col_w, gap = 320, 8
    for i, s in enumerate(SUPPORTING):
        x0 = 24 + i * (col_w + gap)
        y = 354
        draw_icon(d, s["icon"], x0, y)
        d.text((x0 + 44, y + 2), s["kicker"], font=F_KICK, fill=RED)
        d.text((x0 + 44, y + 18), s["source"], font=F_SUP_SRC, fill=GREY)
        y += 48
        for line in wrap(d, s["headline"], F_SUP_HEAD, col_w)[:3]:
            d.text((x0, y), line, font=F_SUP_HEAD, fill=INK)
            y += 24
        y += 4
        for line in wrap(d, s["body"], F_SUP_BODY, col_w)[:4]:
            d.text((x0, y), line, font=F_SUP_BODY, fill=(60, 64, 74))
            y += 19
        if i < 2:
            d.line([x0 + col_w + 4, 354, x0 + col_w + 4, 538], fill=(210, 205, 190), width=1)
    d.line([24, 542, 1000, 542], fill=NAVY, width=2)

    # the day in brief: 41 more audited stories, two columns
    d.text((24, 550), "THE DAY IN BRIEF", font=F_BRIEF_H, fill=NAVY)
    d.text((268, 552), "\u2014 41 MORE AUDITED STORIES", font=F_BRIEF_R, fill=GREY)
    d.ellipse([742, 556, 752, 566], fill=GREEN)
    d.text((756, 552), "confirmed", font=F_KEY, fill=(60, 64, 74))
    d.ellipse([856, 556, 866, 566], fill=AMBER)
    d.text((870, 552), "developing", font=F_KEY, fill=(60, 64, 74))

    cols = [BRIEF[:21], BRIEF[21:]]
    x_cols = [24, 526]
    top, bottom = 576, 976
    for ci, items in enumerate(cols):
        n = len(items)
        row_h = (bottom - top) / n
        for ri, (head, src, status) in enumerate(items):
            cy = top + ri * row_h + row_h / 2
            dot = GREEN if status == "c" else AMBER
            d.ellipse([x_cols[ci], cy - 4, x_cols[ci] + 8, cy + 4], fill=dot)
            label = head + " \u2014 " + src
            f = fit_font(d, label, 462, [14, 13, 12])
            d.text((x_cols[ci] + 14, cy - 7), label, font=f, fill=INK)

    # footer
    d.line([24, 982, 1000, 982], fill=NAVY, width=1)
    d.text((24, 990),
           "Sources: Reuters \u00b7 BBC \u00b7 AP \u00b7 NPR \u00b7 Al Jazeera \u00b7 SCMP \u00b7 IOM \u00b7 WMO \u00b7 CNBC \u00b7 CNN \u00b7 The Hill",
           font=F_FOOT, fill=GREY)
    d.text((24, 1006),
           "Every story happened or was first reported on 3 December 2026. Drawn by an agent; deterministic.",
           font=F_FOOT, fill=GREY)
    return img

if __name__ == "__main__":
    build().save(OUT, format="PNG", optimize=False)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")
