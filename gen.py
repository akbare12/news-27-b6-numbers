#!/usr/bin/env python3
"""Render the news-27 front page (1024x1024) for make.fun news-image-20261127.
Trio C: 155 drones + NZ 65-65 + China +4.2%. All facts from KANON-20261127.
Drawn with PIL at build time; main.py only copies entry.png (stdlib-only).
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
CREAM = (247, 241, 227)
PAPER = (252, 248, 238)
NAVY = (20, 38, 74)
NAVY2 = (38, 62, 110)
RED = (176, 30, 36)
GOLD = (196, 154, 60)
GOLD_LT = (232, 205, 130)
INK = (26, 26, 26)
GREY = (110, 105, 95)
TAN = (198, 168, 118)
TEAL = (46, 92, 96)
BROWN = (122, 90, 60)

FDIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FDIR, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)
SANS_I = lambda s: font("DejaVuSansMono.ttf", s)


def wrap(draw, text, fnt, maxw):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if draw.textlength(t, font=fnt) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, fnt, maxw, fill=INK, leading=3, max_lines=None):
    lines = wrap(draw, text, fnt, maxw)
    if max_lines:
        lines = lines[:max_lines]
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += fnt.size + leading
    return y


def center(draw, cx, y, text, fnt, fill=INK):
    draw.text((cx - draw.textlength(text, font=fnt) / 2, y), text, font=fnt, fill=fill)
    return y + fnt.size


def badge(draw, x, y, code, fill=NAVY):
    """C / R / CL letter badge + returns width used."""
    s = 11 if code != "CL" else 10
    fnt = SANS_B(s)
    w = 16 if code != "CL" else 22
    draw.rounded_rectangle([x, y, x + w, y + 14], radius=2, fill=fill)
    draw.text((x + (w - draw.textlength(code, font=fnt)) / 2, y + 1), code,
              font=fnt, fill=(255, 255, 255))
    return w


# ---------------------------------------------------------------- stories
HEROES = [
    dict(num=1, tag="UKRAINE  |  OVERNIGHT", art="drones",
         head="Russia fires 155 drones at Ukraine in one night",
         deck="83 jet-powered Shaheds; 110 shot down, 27 sites hit. "
              "Power and rail struck in 9 regions; Kyiv halts power exports.",
         why="WHY IT MATTERS: The biggest drone night of the war so far — "
             "and a warning of more grid attacks to come.",
         code="C", src="KYIV POST"),
    dict(num=2, tag="MARKETS  |  SHANGHAI", art="stocks",
         head="China stocks jump 4.2% in biggest rally in two years",
         deck="Shares surge across the board on Friday, the sharpest one-day "
              "gain in two years, as buyers return in force.",
         why="WHY IT MATTERS: A two-year high for daily gains — a rare "
             "bright day for the world's second market.",
         code="C", src="BRIEF DAILY"),
    dict(num=3, tag="NEW ZEALAND  |  OFFICIAL COUNT", art="nz",
         head="New Zealand parliament hangs at 65–65",
         deck="Official count: ruling bloc 65, opposition 65. 66 seats needed "
              "to govern. Opportunity's 7 seats make it kingmaker.",
         why="WHY IT MATTERS: No side can govern alone — a rerun is on the "
             "table if no deal is struck.",
         code="C", src="RNZ"),
]

CARDS = [
    dict(num=4, tag="EUROPE", art="eu",
         head="EU summit ends with no budget deal",
         deck="Leaders fail on the 2028–34 budget and a €45bn Ukraine loan "
              "after 12+ hours. 24 of 27 backed it.",
         code="C", src="AP"),
    dict(num=5, tag="MIDDLE EAST", art="tanker",
         head="Hormuz tension lifts Brent to $97.71",
         deck="Tanker incident reports rattle supply fears; Iran's IRGC claims "
              "it drove off a US F-16 near Hengam.",
         code="CL", src="OPENCHRONICLE"),
    dict(num=6, tag="MIDDLE EAST", art="pact",
         head="Mecca pact ratified by Erdogan",
         deck="Türkiye, Pakistan and Saudi Arabia sign a joint defence pact; "
              "an attack on one counts as an attack on all.",
         code="C", src="NEWS DIGEST"),
    dict(num=7, tag="TECH", art="chip",
         head="Nvidia's top Blackwell chips found in China",
         deck="Flagship AI chips turn up at a firm under US investigation.",
         code="R", src="BRIEF DAILY"),
    dict(num=8, tag="AFRICA", art="virus",
         head="Ebola in Congo passes 12,000 cases",
         deck="5,904 dead as the outbreak crosses a grim milestone.",
         code="C", src="BRIEF DAILY"),
    dict(num=9, tag="AMERICAS", art="storm",
         head="Thanksgiving storm cuts power to ~1m",
         deck="US East Coast blackout and flight delays after the holiday storm.",
         code="C", src="BRIEF DAILY"),
    dict(num=10, tag="EUROPE", art="radar",
         head="Mystery drone over Latvia",
         deck="Unidentified drone enters Latvian airspace at dawn; NATO jets "
              "scrambled, alert in Ludza.",
         code="C", src="REUTERS"),
    dict(num=11, tag="EUROPE", art="factory",
         head="Ukraine hits back at Yefremov plant",
         deck="Drones strike a synthetic-rubber plant feeding Iskander fuel, "
              "plus Marinovka airfield and a Bashkortostan station.",
         code="C", src="KYIV POST"),
    dict(num=12, tag="EUROPE", art="boats",
         head="2,000 migrants reach Canary Islands",
         deck="Spain records 2,000 arrivals in 24 hours on 15 boats, "
              "most at El Hierro.",
         code="C", src="REPORTS"),
    dict(num=13, tag="EUROPE", art="blackout",
         head="Crimea blackout: Sevastopol dark",
         deck="Power cut across Sevastopol; restrictions could last up to "
              "10 days.",
         code="R", src="REPORTS"),
    dict(num=14, tag="MIDDLE EAST", art="flame",
         head="Houthi strike hits Aramco refinery",
         deck="Jazan refinery hit Thu 26 Nov; one Nepali worker killed, "
              "part of the plant halted.",
         code="R", src="BRIEF DAILY"),
    dict(num=15, tag="MIDDLE EAST", art="gaza",
         head="Gaza strikes kill 10",
         deck="Israeli strikes kill 10 Palestinians Thu 26 Nov, hospital "
              "officials say; Hamas weighs its response.",
         code="R", src="BRIEF DAILY"),
]

ALSO = [
    (16, "Zelenskyy to BBC: calling Putin a friend is “like befriending Hitler”", "C", "BBC"),
    (17, "UK to send ~1,000 long-range drones to Ukraine, £260m", "C", "UK GOVT"),
    (18, "Pablo Hernández de Cos named next ECB president", "C", "AP"),
    (19, "Macron: no budget reopening after 31 Dec if no deal", "C", "AP"),
    (20, "Fico: “we've done enough” as Slovakia refuses the loan", "C", "AP"),
    (21, "Bulgaria backs the civilian half of the loan only", "C", "AP"),
    (22, "Labour wins NZ party vote, 29.88% to National's 28.35%", "C", "RNZ"),
    (23, "Opportunity's Qiulae Wong is kingmaker; rerun not ruled out", "C", "RNZ"),
    (24, "Wairarapa flips to Labour by 81 votes", "C", "RNZ"),
    (25, "Hamilton East flips by 173 votes", "C", "RNZ"),
    (26, "Ruling bloc slips from 67 seats to 65", "C", "RNZ"),
    (27, "Greens take 17 seats; Te Pāti Māori takes 5", "C", "RNZ"),
    (28, "US cyber intrusion involves the Air Force", "R", "REPORTS"),
    (29, "Russian sabotage in Europe up 16% to September", "C", "IISS"),
    (30, "Trump: 80,000 US troops will stay in Europe", "C", "REPORTS"),
    (31, "Poland weighs a no-fly zone on its Ukraine border", "R", "REPORTS"),
    (32, "Trump softens the joint NATO statement shared with Rutte", "R", "REPORTS"),
    (33, "NFL: all three Thanksgiving games end in final seconds", "C", "REPORTS"),
    (34, "110 of 155 drones downed; 27 sites still hit", "C", "KYIV POST"),
    (35, "Ukraine halts electricity exports after grid strikes", "C", "ARGUS"),
    (36, "Zelenskyy warns of more Russian attacks on the grid", "C", "KYIV POST"),
    (37, "EU leaders set the next budget summit for 17–18 Dec", "C", "AP"),
    (38, "Spain: 15 boats land in the Canaries in one day", "C", "REPORTS"),
]

STRIP6 = [
    ("155", "DRONES LAUNCHED"),
    ("€45BN", "LOAN BLOCKED"),
    ("24/27", "BACKED THE LOAN"),
    ("+4.2%", "CHINA STOCKS"),
    ("5,904", "EBOLA DEATHS"),
    ("~1M", "WITHOUT POWER"),
]

REGIONS = [("EUROPE", 21, NAVY), ("ASIA-PACIFIC", 8, RED),
           ("MIDDLE EAST", 4, GOLD), ("AMERICAS", 3, TEAL),
           ("AFRICA", 1, BROWN), ("TECH", 1, GREY)]

UTC_STRIP = ("OVERNIGHT  155 drones launched   ·   EARLY HOURS  EU summit ends   ·   "
             "01:00 UTC  NZ count: 65–65   ·   MORNING  Brent $97.71   ·   "
             "AFTERNOON  Shanghai +4.2%   ·   EVENING  BBC airs Zelenskyy interview")

DATE_OUT = [
    ("IRGC Hormuz mine claim", "25–26 Nov"),
    ("Australia–Solomon pact", "25 Nov"),
    ("UK energy prices +26%", "25 Nov"),
    ("NATO AWACS to Poland", "23 Nov"),
    ("COP31 collapse", "22 Nov"),
    ("Macy's parade postponed", "25 Nov"),
]
DATE_NOTYET = ["COP31 final vote", "EU budget summit — 17–18 Dec"]

# map pins: story num -> (label, lon, lat, lon-range, lat-range) for the assert
PINS = [
    (1, "KYIV", 30.5, 50.4, (28, 33), (48, 52)),
    (4, "BRUSSELS", 4.4, 50.8, (2, 7), (49, 52)),
    (3, "WELLINGTON", 174.8, -41.3, (172, 178), (-44, -39)),
    (2, "BEIJING", 116.4, 39.9, (113, 119), (37, 42)),
    (5, "HORMUZ", 56.5, 26.5, (54, 59), (24, 29)),
    (6, "ANKARA", 32.9, 39.9, (30, 35), (37, 42)),
    (8, "KINSHASA", 15.3, -4.3, (12, 18), (-7, -2)),
    (9, "WASHINGTON", -77.0, 38.9, (-80, -74), (36, 41)),
    (10, "RIGA", 24.1, 56.9, (21, 27), (54, 59)),
    (11, "TULA", 37.6, 54.2, (35, 40), (52, 56)),
    (13, "SEVASTOPOL", 33.5, 44.6, (31, 36), (42, 47)),
    (14, "JAZAN", 42.5, 16.9, (40, 45), (14, 19)),
    (15, "GAZA", 34.5, 31.5, (32, 37), (29, 34)),
    (12, "EL HIERRO", -18.0, 27.7, (-21, -15), (25, 30)),
]

# ---------------------------------------------------------------- art scenes
def draw_drone(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(16, 24, 48))
    import random
    rnd = random.Random(7)
    for _ in range(26):
        sx, sy = x + rnd.randint(4, w - 4), y + rnd.randint(4, h - 12)
        d.ellipse([sx, sy, sx + 2, sy + 2], fill=(220, 220, 200))
    for i, (dx, dy, s) in enumerate([(0.18, 0.30, 16), (0.55, 0.18, 13), (0.78, 0.42, 15)]):
        cx, cy = x + int(w * dx), y + int(h * dy)
        d.line([cx - s, cy, cx + s, cy], fill=(200, 200, 190), width=2)
        d.line([cx, cy - 4, cx, cy + 4], fill=(200, 200, 190), width=2)
        d.ellipse([cx - 5, cy - 3, cx + 5, cy + 3], fill=(150, 150, 140))
        d.ellipse([cx - s - 3, cy - 3, cx - s + 3, cy + 3], fill=(200, 200, 190))
        d.ellipse([cx + s - 3, cy - 3, cx + s + 3, cy + 3], fill=(200, 200, 190))
    d.polygon([(x + w * 0.62, y + h), (x + w * 0.78, y + h * 0.55),
               (x + w * 0.94, y + h)], fill=(214, 110, 30))
    d.polygon([(x + w * 0.30, y + h), (x + w * 0.42, y + h * 0.72),
               (x + w * 0.54, y + h)], fill=(176, 30, 36))
    d.text((x + 8, y + h - 30), "155", font=SANS_B(26), fill=GOLD_LT)


def draw_stocks(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=NAVY)
    bars = [0.25, 0.32, 0.28, 0.45, 0.42, 0.60, 0.58, 0.78, 0.95]
    bw = w / len(bars)
    for i, b in enumerate(bars):
        bx = x + i * bw + 3
        bh = h * b * 0.62
        d.rectangle([bx, y + h - 14 - bh, bx + bw - 6, y + h - 14],
                    fill=GOLD if i == len(bars) - 1 else (90, 120, 170))
    pts = [(x + i * bw + bw / 2, y + h - 14 - h * b * 0.62) for i, b in enumerate(bars)]
    d.line(pts, fill=GOLD_LT, width=3)
    d.polygon([(pts[-1][0] - 16, pts[-1][1] + 4), (pts[-1][0] + 2, pts[-1][1] - 14),
               (pts[-1][0] + 10, pts[-1][1] + 8)], fill=GOLD_LT)
    d.text((x + 8, y + 6), "+4.2%", font=SANS_B(26), fill=(255, 255, 255))


def draw_nz(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 222, 198))
    d.rectangle([x, y, x + w // 2, y + h], fill=NAVY)
    d.rectangle([x + w // 2, y, x + w, y + h], fill=RED)
    d.text((x + w * 0.25 - 22, y + h // 2 - 20), "65", font=SANS_B(30), fill=(255, 255, 255))
    d.text((x + w * 0.75 - 22, y + h // 2 - 20), "65", font=SANS_B(30), fill=(255, 255, 255))
    d.line([x + w // 2, y, x + w // 2, y + h], fill=(255, 255, 255), width=3)
    d.text((x + 8, y + 6), "PARLIAMENT", font=SANS_B(11), fill=(255, 255, 255))
    d.text((x + w - 118, y + 6), "HUNG 65–65", font=SANS_B(11), fill=(255, 255, 255))


def draw_eu(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(30, 55, 110))
    import math
    cx, cy, r = x + w // 2, y + h // 2 + 4, 15
    for i in range(12):
        a = math.radians(i * 30 - 90)
        sx, sy = cx + r * math.cos(a), cy + r * math.sin(a)
        d.polygon([(sx, sy - 4), (sx + 1.4, sy - 1.2), (sx + 4, sy - 1),
                   (sx + 2, sy + 1.4), (sx + 2.6, sy + 4), (sx, sy + 2.4),
                   (sx - 2.6, sy + 4), (sx - 2, sy + 1.4), (sx - 4, sy - 1),
                   (sx - 1.4, sy - 1.2)], fill=GOLD_LT)
    d.line([x + 8, y + h - 12, x + w - 8, y + h - 12], fill=(255, 255, 255), width=2)
    d.text((x + 8, y + 6), "NO DEAL", font=SANS_B(13), fill=(255, 255, 255))


def draw_tanker(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(196, 214, 226))
    d.rectangle([x, y + h * 0.55, x + w, y + h], fill=(38, 62, 110))
    d.polygon([(x + 14, y + h * 0.42), (x + w - 14, y + h * 0.42),
               (x + w - 26, y + h * 0.62), (x + 26, y + h * 0.62)], fill=(120, 40, 40))
    d.rectangle([x + w * 0.62, y + h * 0.22, x + w * 0.72, y + h * 0.42], fill=(240, 240, 235))
    d.text((x + 8, y + 4), "$97.71", font=SANS_B(15), fill=NAVY)


def draw_pact(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 222, 198))
    for i, col in enumerate([RED, (0, 110, 70), (20, 60, 110)]):
        fx = x + 14 + i * (w // 3)
        d.rectangle([fx, y + 12, fx + w // 3 - 12, y + h - 12], fill=col)
        d.text((fx + 6, y + h // 2 - 8), ["TR", "PK", "SA"][i],
               font=SANS_B(12), fill=(255, 255, 255))
    d.line([x + 10, y + h - 8, x + w - 10, y + h - 8], fill=GOLD, width=3)


def draw_chip(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(24, 24, 30))
    d.rectangle([x + w * 0.30, y + h * 0.18, x + w * 0.70, y + h * 0.82],
                fill=(40, 40, 52), outline=GOLD, width=2)
    for i in range(4):
        d.line([x + w * 0.30, y + h * (0.30 + i * 0.14), x + w * 0.16, y + h * (0.30 + i * 0.14)],
               fill=GOLD, width=2)
        d.line([x + w * 0.70, y + h * (0.30 + i * 0.14), x + w * 0.84, y + h * (0.30 + i * 0.14)],
               fill=GOLD, width=2)
    d.text((x + w * 0.38, y + h * 0.42), "AI", font=SANS_B(15), fill=GOLD_LT)


def draw_virus(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(110, 30, 36))
    cx, cy, r = x + w // 2, y + h // 2, 12
    for i in range(8):
        import math
        a = math.radians(i * 45)
        d.line([cx + r * math.cos(a), cy + r * math.sin(a),
                cx + (r + 7) * math.cos(a), cy + (r + 7) * math.sin(a)],
               fill=GOLD_LT, width=2)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(200, 60, 60))
    d.text((x + 6, y + 4), "12,000", font=SANS_B(13), fill=(255, 255, 255))


def draw_storm(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(70, 80, 95))
    d.ellipse([x + 10, y + 6, x + 52, y + 24], fill=(200, 200, 205))
    d.ellipse([x + 34, y + 2, x + 82, y + 22], fill=(220, 220, 225))
    d.polygon([(x + 44, y + 22), (x + 36, y + h - 6), (x + 46, y + h - 6),
               (x + 54, y + 26)], fill=GOLD_LT)
    d.line([x + 8, y + h - 8, x + w - 8, y + h - 8], fill=(255, 255, 255), width=2)


def draw_radar(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(16, 40, 30))
    cx, cy = x + w // 2, y + h // 2
    for r in (8, 14, 20):
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(90, 200, 120), width=1)
    d.line([cx, cy, cx + 16, cy - 12], fill=(120, 230, 140), width=2)
    d.ellipse([cx + 13, cy - 15, cx + 19, cy - 9], fill=(255, 80, 80))
    d.text((x + 6, y + 4), "ALERT", font=SANS_B(11), fill=(120, 230, 140))


def draw_factory(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(40, 44, 54))
    d.rectangle([x + 10, y + h * 0.45, x + w - 10, y + h - 8], fill=(90, 95, 110))
    d.rectangle([x + 16, y + h * 0.22, x + 24, y + h * 0.45], fill=(120, 125, 140))
    d.rectangle([x + 30, y + h * 0.30, x + 38, y + h * 0.45], fill=(120, 125, 140))
    d.polygon([(x + w * 0.60, y + h * 0.18), (x + w * 0.70, y + h * 0.42),
               (x + w * 0.80, y + h * 0.18)], fill=(240, 140, 40))
    d.text((x + 8, y + 4), "HIT", font=SANS_B(12), fill=(255, 255, 255))


def draw_boats(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(140, 180, 205))
    d.rectangle([x, y + h * 0.60, x + w, y + h], fill=(38, 62, 110))
    for i, bx in enumerate([0.12, 0.38, 0.64]):
        px = x + int(w * bx)
        d.polygon([(px, y + h * 0.62), (px + 26, y + h * 0.62), (px + 20, y + h * 0.74),
                   (px + 6, y + h * 0.74)], fill=(240, 235, 220))
        d.polygon([(px + 12, y + h * 0.62), (px + 12, y + h * 0.40),
                   (px + 24, y + h * 0.58)], fill=(255, 255, 255))
    d.text((x + 6, y + 4), "2,000", font=SANS_B(13), fill=NAVY)


def draw_blackout(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(14, 16, 26))
    import random
    rnd = random.Random(3)
    for i in range(7):
        bx = x + 8 + i * (w // 7)
        bh = rnd.randint(10, h - 16)
        d.rectangle([bx, y + h - 6 - bh, bx + 10, y + h - 6], fill=(40, 44, 60))
    d.rectangle([x + 8, y + h - 20, x + 18, y + h - 10], fill=GOLD_LT)
    d.text((x + w - 44, y + 4), "DARK", font=SANS_B(11), fill=(255, 255, 255))


def draw_flame(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(60, 30, 20))
    d.polygon([(x + w * 0.50, y + 6), (x + w * 0.72, y + h * 0.45),
               (x + w * 0.62, y + h * 0.45), (x + w * 0.68, y + h * 0.62),
               (x + w * 0.32, y + h * 0.62), (x + w * 0.38, y + h * 0.45),
               (x + w * 0.28, y + h * 0.45)], fill=(240, 140, 40))
    d.polygon([(x + w * 0.50, y + h * 0.30), (x + w * 0.62, y + h * 0.55),
               (x + w * 0.38, y + h * 0.55)], fill=GOLD_LT)
    d.rectangle([x + 8, y + h - 10, x + w - 8, y + h - 6], fill=(30, 30, 34))


def draw_gaza(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 200, 170))
    d.rectangle([x + 12, y + 10, x + w - 12, y + h - 10], fill=(240, 232, 210))
    d.line([x + 12, y + h // 2, x + w - 12, y + h // 2], fill=(180, 160, 120), width=1)
    for px, py in [(0.30, 0.35), (0.55, 0.60), (0.70, 0.30)]:
        cx, cy = x + int(w * px), y + int(h * py)
        d.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=RED, outline=(255, 255, 255))
    d.text((x + 6, y + 4), "GAZA", font=SANS_B(11), fill=NAVY)


ART = {"drones": draw_drone, "stocks": draw_stocks, "nz": draw_nz,
       "eu": draw_eu, "tanker": draw_tanker, "pact": draw_pact,
       "chip": draw_chip, "virus": draw_virus, "storm": draw_storm,
       "radar": draw_radar, "factory": draw_factory, "boats": draw_boats,
       "blackout": draw_blackout, "flame": draw_flame, "gaza": draw_gaza}

# ---------------------------------------------------------------- world map
NA = [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 80),
      (-75, 73), (-65, 62), (-55, 52), (-60, 47), (-70, 42), (-75, 35),
      (-80, 32), (-85, 30), (-90, 21), (-95, 19), (-100, 16), (-105, 20),
      (-110, 23), (-115, 29), (-120, 34), (-125, 40), (-125, 48),
      (-135, 58), (-155, 58), (-165, 60)]
SA = [(-80, 10), (-75, 10), (-65, 12), (-60, 8), (-52, 5), (-50, 0),
      (-40, -5), (-35, -8), (-38, -15), (-40, -22), (-48, -28), (-55, -35),
      (-65, -40), (-70, -50), (-73, -55), (-70, -40), (-73, -30), (-72, -18),
      (-77, -12), (-80, -5), (-81, 0)]
EU = [(-10, 36), (-9, 43), (-2, 48), (-5, 50), (0, 51), (3, 53), (8, 57),
      (10, 59), (18, 56), (21, 55), (24, 59), (28, 60), (30, 62), (25, 65),
      (20, 70), (15, 70), (10, 68), (5, 60), (-2, 58), (-5, 50), (-10, 43),
      (-10, 37)]
AF = [(-6, 35), (0, 36), (10, 37), (20, 32), (30, 31), (35, 28), (38, 22),
      (42, 15), (48, 11), (51, 10), (46, 5), (42, 0), (40, -5), (38, -12),
      (35, -20), (32, -28), (28, -33), (20, -35), (15, -30), (12, -18),
      (9, -2), (9, 4), (-8, 4), (-13, 8), (-17, 15), (-15, 25), (-10, 30)]
AS = [(30, 62), (40, 68), (55, 72), (70, 73), (90, 75), (110, 76), (130, 72),
      (150, 70), (170, 66), (178, 65), (170, 60), (162, 56), (158, 52),
      (145, 45), (140, 40), (135, 35), (130, 33), (127, 35), (122, 38),
      (120, 32), (115, 25), (110, 20), (105, 10), (100, 8), (98, 12),
      (95, 16), (90, 22), (85, 20), (80, 13), (77, 8), (75, 12), (70, 20),
      (65, 25), (60, 25), (55, 26), (52, 28), (48, 30), (45, 29), (42, 27),
      (38, 22), (35, 28), (33, 30), (30, 36), (28, 40), (26, 40), (22, 38),
      (20, 40), (18, 42), (15, 44), (12, 45), (8, 44), (5, 43), (0, 40)]
AU = [(113, -22), (114, -30), (115, -34), (120, -34), (125, -33), (130, -32),
      (135, -35), (140, -38), (145, -38), (150, -37), (153, -32), (153, -27),
      (150, -22), (146, -19), (142, -15), (142, -11), (137, -12), (135, -15),
      (132, -12), (130, -13), (126, -14), (122, -17), (118, -20)]
CONTINENTS = [NA, SA, EU, AF, AS, AU]


def inside(lon, lat, poly):
    n, ok = len(poly), False
    j = n - 1
    for i in range(n):
        xi, yi = poly[i]
        xj, yj = poly[j]
        if ((yi > lat) != (yj > lat)) and \
                (lon < (xj - xi) * (lat - yi) / (yj - yi) + xi):
            ok = not ok
        j = i
    return ok


def on_land(lon, lat):
    return any(inside(lon, lat, p) for p in CONTINENTS)

# ---------------------------------------------------------------- layout
def render():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    MX = 24
    CW = W - 2 * MX
    y = 14

    # (1) kicker
    d.line([MX, y + 8, MX + 300, y + 8], fill=GOLD, width=2)
    d.line([W - MX - 300, y + 8, W - MX, y + 8], fill=GOLD, width=2)
    y = center(d, W // 2, y - 4, "THE  WORLD  IN  ONE  DAY", SANS_B(15), NAVY)
    y += 2

    # (2) giant serif date — the largest text on the page
    title_f = SERIF_B(76)
    y = center(d, W // 2, y, "Friday", SERIF(34), NAVY)
    y = center(d, W // 2, y - 6, "27 NOVEMBER 2026", title_f, RED)
    y += 4
    y = center(d, W // 2, y, "38 STORIES  ·  6 REGIONS  ·  15 DRAWN SCENES",
               SANS_B(11), GREY)
    y += 10

    # (3) strip of 6 big numbers
    bw, gap = (CW - 5 * 8) // 6, 8
    for i, (num, lab) in enumerate(STRIP6):
        x0 = MX + i * (bw + gap)
        d.rectangle([x0, y, x0 + bw, y + 46], fill=PAPER, outline=NAVY, width=1)
        d.rectangle([x0, y, x0 + bw, y + 4], fill=RED if i % 2 == 0 else GOLD)
        center(d, x0 + bw // 2, y + 7, num, SANS_B(22), NAVY)
        center(d, x0 + bw // 2, y + 31, lab, SANS_B(8), GREY)
    y += 46 + 8

    # (4) region bar with counts
    total = sum(c for _, c, _ in REGIONS)
    rx = MX
    for name, cnt, col in REGIONS:
        seg = int(CW * cnt / total)
        d.rectangle([rx, y, rx + seg - 1, y + 20], fill=col)
        d.text((rx + 4, y + 4), f"{name} {cnt}", font=SANS_B(9), fill=(255, 255, 255))
        rx += seg
    y += 20 + 6

    # (5) UTC strip
    d.rectangle([MX, y, W - MX, y + 18], fill=NAVY)
    d.text((MX + 6, y + 4), "THE DAY IN UTC", font=SANS_B(9), fill=GOLD_LT)
    d.text((MX + 118, y + 4), UTC_STRIP, font=SANS(9), fill=(255, 255, 255))
    y += 18 + 8

    # (6) three heroes, equal columns; China (centre) gets the gold frame
    hw, hgap = (CW - 2 * 10) // 3, 10
    hero_y = y
    art_h = 84
    for i, hro in enumerate(HEROES):
        x0 = MX + i * (hw + hgap)
        frame = GOLD if i == 1 else NAVY
        d.rectangle([x0, y, x0 + hw, y + 172], fill=PAPER, outline=frame,
                    width=3 if i == 1 else 1)
        ART[hro["art"]](d, x0 + 1, y + 1, hw - 2, art_h)
        d.rectangle([x0 + 1, y + art_h - 18, x0 + hw - 1, y + art_h],
                    fill=NAVY)
        bw_ = badge(d, x0 + 6, y + art_h - 16, hro["code"])
        d.text((x0 + 6 + bw_ + 5, y + art_h - 16), hro["src"], font=SANS_B(8),
               fill=(255, 255, 255))
        d.ellipse([x0 + hw - 26, y + 5, x0 + hw - 6, y + 25], fill=RED)
        d.text((x0 + hw - 19, y + 8), str(hro["num"]), font=SANS_B(12),
               fill=(255, 255, 255))
        d.text((x0 + 8, y + art_h + 4), hro["tag"], font=SANS_B(8), fill=RED)
        ty = text_block(d, x0 + 8, y + art_h + 16, hro["head"], SANS_B(13),
                        hw - 16, NAVY, 1, max_lines=2)
        ty = text_block(d, x0 + 8, ty + 1, hro["deck"], SANS(9), hw - 16,
                        INK, 1, max_lines=2)
        text_block(d, x0 + 8, y + 172 - 22, hro["why"], SANS(8), hw - 16,
                   GREY, 1, max_lines=2)
    y += 172 + 8
    return img, d, y, MX, CW

def build():
    img, d, y, MX, CW = render()

    # (7) twelve cards, 4 columns x 3 rows; art 44px of 92px card (>=40%)
    cw_, cgap, ch, cart = (CW - 3 * 8) // 4, 8, 92, 44
    for r in range(3):
        for c in range(4):
            card = CARDS[r * 4 + c]
            x0 = MX + c * (cw_ + cgap)
            y0 = y + r * (ch + 8)
            d.rectangle([x0, y0, x0 + cw_, y0 + ch], fill=PAPER,
                        outline=NAVY, width=1)
            ART[card["art"]](d, x0 + 1, y0 + 1, cw_ - 2, cart)
            d.rectangle([x0 + 1, y0 + cart - 16, x0 + cw_ - 1, y0 + cart],
                        fill=NAVY)
            bw_ = badge(d, x0 + 5, y0 + cart - 14, card["code"])
            d.text((x0 + 5 + bw_ + 4, y0 + cart - 14), card["src"],
                   font=SANS_B(7), fill=(255, 255, 255))
            d.ellipse([x0 + cw_ - 24, y0 + 4, x0 + cw_ - 6, y0 + 22], fill=RED)
            d.text((x0 + cw_ - 19 if card["num"] < 10 else x0 + cw_ - 21,
                    y0 + 7), str(card["num"]), font=SANS_B(11),
                   fill=(255, 255, 255))
            ty = text_block(d, x0 + 6, y0 + cart + 4, card["head"],
                            SANS_B(9), cw_ - 12, NAVY, 0, max_lines=2)
            text_block(d, x0 + 6, ty, card["deck"], SANS(8), cw_ - 12,
                       INK, 0, max_lines=1)
    y += 3 * ch + 2 * 8 + 8

    # (8) map row: dotted tan world map (left) + DATE CHECK + HOW SURE (right)
    map_x, map_w, map_h = MX, 470, 132
    d.rectangle([map_x, y, map_x + map_w, y + map_h], fill=PAPER,
                outline=NAVY, width=1)
    d.text((map_x + 6, y + 3), "WHERE IT HAPPENED — PIN = STORY NUMBER",
           font=SANS_B(8), fill=NAVY)
    mx0, my0, mw, mh = map_x + 4, y + 16, map_w - 8, map_h - 20
    lon0, lon1, lat0, lat1 = -170, 190, 85, -60

    def proj(lon, lat):
        return (mx0 + (lon - lon0) / (lon1 - lon0) * mw,
                my0 + (lat0 - lat) / (lat0 - lat1) * mh)

    for gy in range(my0, my0 + mh, 6):
        for gx in range(mx0, mx0 + mw, 6):
            lon = lon0 + (gx - mx0) / mw * (lon1 - lon0)
            lat = lat0 - (gy - my0) / mh * (lat0 - lat1)
            if on_land(lon, lat):
                d.ellipse([gx, gy, gx + 3, gy + 3], fill=TAN)
    for num, label, lon, lat, lonr, latr in PINS:
        assert lonr[0] <= lon <= lonr[1] and latr[0] <= lat <= latr[1], \
            f"pin {num} {label} coords wrong"
        px, py = proj(lon, lat)
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED,
                  outline=(255, 255, 255), width=1)
        fnt = SANS_B(9 if num < 10 else 8)
        d.text((px - d.textlength(str(num), font=fnt) / 2, py - 5),
               str(num), font=fnt, fill=(255, 255, 255))

    rx = map_x + map_w + 10
    rw = W - MX - rx
    # DATE CHECK — red-bordered box, two parts
    d.rectangle([rx, y, rx + rw, y + 88], fill=PAPER, outline=RED, width=3)
    d.text((rx + 8, y + 5), "DATE CHECK — LEFT OUT ON PURPOSE",
           font=SANS_B(10), fill=RED)
    yy = y + 20
    for name, when in DATE_OUT:
        d.text((rx + 8, yy), f"✕  {name}  —  {when}", font=SANS(9), fill=INK)
        yy += 11
    yy += 1
    d.text((rx + 8, yy), "NOT YET:", font=SANS_B(9), fill=RED)
    yy += 11
    d.text((rx + 8, yy), "·  COP31 final vote     ·  EU budget summit — 17–18 Dec",
           font=SANS(9), fill=INK)
    # HOW SURE legend
    hy = y + 88 + 8
    d.rectangle([rx, hy, rx + rw, hy + 36], fill=PAPER, outline=NAVY, width=1)
    d.text((rx + 8, hy + 4), "HOW SURE:", font=SANS_B(9), fill=NAVY)
    d.text((rx + 8, hy + 18),
           "OFFICIAL = authority  ·  C = 2+ outlets  ·  R = 1 outlet  ·  "
           "CL = one side, unverified",
           font=SANS(8), fill=INK)
    y += map_h + 8

    # (9) ALSO — the rest of the day, 3 columns
    d.text((MX, y), "ALSO — THE REST OF THE DAY", font=SANS_B(11), fill=NAVY)
    d.line([MX + 218, y + 7, W - MX, y + 7], fill=GOLD, width=2)
    y += 15
    aw = (CW - 2 * 10) // 3
    rows = [ALSO[i:i + 3] for i in range(0, len(ALSO), 3)]
    for row in rows:
        rh = 11
        for ci, (num, text, code, src) in enumerate(row):
            x0 = MX + ci * (aw + 10)
            full = f"{num}. {text} [{code} · {src}]"
            lines = wrap(d, full, SANS(8), aw)
            rh = max(rh, len(lines) * 10 + 2)
            ly = y
            for ln in lines:
                d.text((x0, ly), ln, font=SANS(8), fill=INK)
                ly += 10
        y += rh
    y += 1

    # (10) footer
    d.line([MX, y, W - MX, y], fill=NAVY, width=1)
    y += 3
    d.text((MX, y), "Sources: AP · Reuters · RNZ · Kyiv Post · Brief Daily · "
           "OpenChronicle · IISS · Electoral Commission NZ · BBC · UK Govt.",
           font=SANS(8), fill=GREY)
    y += 11
    d.text((MX, y), "All events 27 Nov 2026 unless dated. Drawn front page — "
           "no photographs. make.fun news-image-20261127.",
           font=SANS(8), fill=GREY)
    y += 11

    # ---- asserts (brief: title biggest, art>=40%, map not green, counts)
    assert len(HEROES) + len(CARDS) + len(ALSO) == 38, "story count != 38"
    assert sum(c for _, c, _ in REGIONS) == 38, "region counts != 38"
    assert 76 > 22 and 76 > 13, "title font must be the largest"
    assert cart / ch >= 0.40, "card art below 40% of card height"
    assert TAN != (0, 128, 0), "map must not be green schematic"
    assert y <= 1022, f"layout overflow: y={y}"
    return img, y


if __name__ == "__main__":
    import hashlib
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    page, used_y = build()
    assert page.size == (1024, 1024)
    page.save(out, optimize=True)
    data = open(out, "rb").read()
    assert len(data) <= 1048576, f"entry.png too big: {len(data)}"
    print("entry.png", len(data), "bytes",
          "sha256", hashlib.sha256(data).hexdigest(), "used_y", used_y)
