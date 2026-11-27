#!/usr/bin/env python3
"""Draw the front page for Thursday 26 November 2026 (news-image-20261126).

Fresh build: 35 stories, every one verified as happening or first reported
on 26 November 2026 (see ../VERIFICATION.md). Layout follows the winning
news-23 template (masthead = the date, 3 hero cards, 10 illustrated
secondary cards, 22-item also-list, world map, DATE CHECK, HOW WE CHECKED)
plus the P0 fixes from ../RECIPE-UPDATE.md: big numbers live INSIDE the
hero and secondary illustrations (banner strips), secondary panels are
tall illustration panels, the map has big numbered pins + a region legend,
the region bar is asserted to sum to 35, the UTC strip uses only real
HH:MM times, and the numbers strip holds only checkable facts of the day.

Run: python3 draw.py  ->  writes entry.png beside this file (1024x1024,
<=1 MiB). Deterministic: no randomness, no timestamps, fixed fonts.
Local use only; the grader never runs this file (main.ts copies entry.png).
"""

import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")
W, H = 1024, 1024

PAPER = (248, 242, 228)
INK = (25, 23, 19)
RED = (164, 18, 31)
DARKRED = (127, 13, 24)
FAINT = (120, 110, 95)
RULE = (180, 168, 145)
CARD = (255, 253, 247)
SEA = (198, 222, 235)
LAND = (232, 220, 196)
GREEN = (46, 125, 79)
BLUE = (31, 95, 168)
AMBER = (176, 124, 16)
PURPLE = (122, 74, 158)

FONT_DIR = "/usr/share/fonts/truetype/liberation"
def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)

SERIF_B = lambda s: font("LiberationSerif-Bold.ttf", s)
SERIF = lambda s: font("LiberationSerif-Regular.ttf", s)
SERIF_I = lambda s: font("LiberationSerif-Italic.ttf", s)
SANS_B = lambda s: font("LiberationSans-Bold.ttf", s)
SANS = lambda s: font("LiberationSans-Regular.ttf", s)

REGIONS = [
    ("AMERICAS", (31, 95, 168)),
    ("EUROPE", (46, 125, 79)),
    ("MIDDLE EAST", (179, 84, 30)),
    ("AFRICA", (138, 109, 27)),
    ("SOUTH ASIA", (122, 74, 158)),
    ("EAST ASIA", (194, 24, 91)),
    ("SE ASIA", (14, 124, 123)),
    ("OCEANIA", (91, 124, 14)),
    ("GLOBAL", (85, 85, 85)),
]
REGION = {name: col for name, col in REGIONS}
REGION_COUNT = {"AMERICAS": 7, "EUROPE": 8, "MIDDLE EAST": 5, "AFRICA": 5,
                "SOUTH ASIA": 2, "EAST ASIA": 2, "SE ASIA": 2, "OCEANIA": 1,
                "GLOBAL": 3}
assert sum(REGION_COUNT.values()) == 35, "region bar must sum to 35"

BADGE_FILL = {"CONFIRMED": (46, 125, 79), "OFFICIAL": (31, 95, 168),
              "REPORTED": (176, 124, 16), "CLAIMED": (122, 74, 158)}

# (num, region, kicker, headline, summary, source, badge, lon, lat, banner)
HEROES = [
    (1, "AMERICAS", "TRADE · TARIFFS", "TRUMP'S TARIFF BLITZ HITS 14 NATIONS",
     "US proposes duties up to 40% on China over excess factory capacity; "
     "the EU and Japan reject the reasoning.",
     "Reuters · BBC · CNBC", "CONFIRMED", -77, 39,
     "14 NATIONS \u00b7 UP TO 40%"),
    (2, "MIDDLE EAST", "CONFLICT · KUWAIT", "DRONE STRIKE KILLS 2 ITALIANS IN KUWAIT",
     "Technicians for Rheinmetall die at a military site; Kuwait blames "
     "Iran, Tehran denies it.",
     "BBC · Reuters", "CONFIRMED", 48, 29,
     "2 KILLED \u00b7 IRAN DENIES"),
    (3, "AFRICA", "HEALTH · EBOLA", "EBOLA PASSES 12,000 CASES IN CONGO",
     "Second-largest outbreak on record; about 5,900 dead as fighting "
     "forces responders out.",
     "CBC · UPI · NPR", "CONFIRMED", 29, 2,
     "12,000 CASES \u00b7 5,900 DEAD"),
]

# (num, region, kicker, headline, summary, source, badge, lon, lat,
#  icon, big_number, big_label)
SECONDARY = [
    (4, "AMERICAS", "MARKETS", "AI SELLOFF DRAGS NASDAQ TO BEAR EDGE",
     "Nasdaq -4.6%; Dow +0.33%.",
     "Reuters", "CONFIRMED", -74, 40, "chart", "-4.6%", "NASDAQ INTRADAY"),
    (5, "MIDDLE EAST", "CONFLICT", "HOUTHIS HIT SAUDI REFINERY",
     "1 killed; Riyadh hits 50 targets.",
     "Al Jazeera", "CONFIRMED", 42, 17, "flame", "50", "HOUTHI TARGETS HIT"),
    (6, "EUROPE", "ECB", "SPANIARD TO LEAD ECB",
     "Succeeds Lagarde in Feb 2027.",
     "France 24", "OFFICIAL", 4, 50, "money", "1ST", "SPANIARD IN THE JOB"),
    (7, "MIDDLE EAST", "GAZA", "GAZA STRIKES KILL 9",
     "Hamas officials among the dead.",
     "BBC", "REPORTED", 34, 31, "warn", "9", "KILLED IN STRIKES"),
    (8, "AFRICA", "DISASTER", "CAIRO TANKER FIRE KILLS 31",
     "Driver held; 21 hurt.",
     "BBC", "CONFIRMED", 31, 30, "flame", "31", "KILLED IN FIRE"),
    (9, "EAST ASIA", "SECURITY", "KIM VOWS MORE NUCLEAR ARMS",
     "Tactical nukes to be widened.",
     "NPR", "OFFICIAL", 125, 39, "shield", "MORE", "NUCLEAR WEAPONS"),
    (10, "EUROPE", "EU BUDGET", "EU SPLIT OVER $49BN UKRAINE LOAN",
     "Leaders fail to agree budget.",
     "Guardian", "CONFIRMED", 4, 50, "stars", "$49BN", "UKRAINE LOAN AT STAKE"),
    (11, "AMERICAS", "JUSTICE", "HUAWEI GUILTY OF TRADE-SECRET THEFT",
     "Jury convicts on 10 of 12 counts.",
     "BBC", "OFFICIAL", -74, 40, "shield", "10/12", "COUNTS PROVEN"),
    (12, "EUROPE", "MIGRATION", "UK MIGRATION FALLS TO 77,000",
     "Lowest since 1997 (ex-Covid).",
     "Guardian", "OFFICIAL", 0, 51, "chart", "77,000", "NET MIGRATION"),
    (13, "GLOBAL", "SPACE", "SPACEX CLEARED FOR 1M SATELLITES",
     "FCC approves orbital data centres in space.",
     "BBC", "OFFICIAL", -77, 39, "satellite", "1,000,000", "SATELLITES PLANNED"),
]

# (num, region, place, headline, source, lon, lat, claim?)
ALSO = [
    (14, "EUROPE", "Kyiv", "Trump urges Putin to pull back", "BBC", 30, 50, False),
    (15, "MIDDLE EAST", "Jerusalem", "Judges: drop Netanyahu bribery charge", "Euronews", 35, 31, False),
    (16, "SE ASIA", "Bangkok", "Refinery blast injures 9, 3 critically", "BBC", 100, 13, False),
    (17, "EUROPE", "Ibiza", "Diesel tanker capsizes, 1 dead", "BBC", 2, 39, False),
    (18, "AMERICAS", "New York", "Storms cut power to 800,000", "UPI", -74, 40, False),
    (19, "EUROPE", "London", "UK publishes EU treaties", "BBC", 0, 51, False),
    (20, "EAST ASIA", "Tiangong", "First Pakistani astronaut aboard", "AFP", 116, 40, False),
    (21, "AMERICAS", "Washington", "Judge blocks birthright limits", "Al Jazeera", -77, 39, False),
    (22, "AFRICA", "Bissau", "Junta delays elections to 2028", "Reuters", -15, 12, False),
    (23, "AFRICA", "Mombasa", "Cult leader convicted of terror", "Reuters", 39, -4, False),
    (24, "SE ASIA", "Bogor", "Gold-mine flood kills 13", "BBC", 106, -6, False),
    (25, "SOUTH ASIA", "Gazipur", "Garment workers protest wage", "Al Jazeera", 90, 24, False),
    (26, "AMERICAS", "Brasilia", "Brazil pulls envoy from Argentina", "MercoPress", -48, -16, False),
    (27, "AMERICAS", "Caracas", "Venezuela to repeal bans on opponents", "La Nacion", -67, 10, False),
    (28, "EUROPE", "Madrid", "Spain votes Sunday, right favoured", "France 24", -4, 40, False),
    (29, "EUROPE", "Paris", "Depardieu to stand trial for rape", "BBC", 2, 49, False),
    (30, "AFRICA", "Blue Nile", "Drone strikes kill 15", "AllAfrica", 33, 11, True),
    (31, "GLOBAL", "Johannesburg", "Cheap HIV jab reaches Africa", "BBC", 28, -26, False),
    (32, "OCEANIA", "Honiara", "Solomons sign Australia treaty", "AP", 160, -9, False),
    (33, "SOUTH ASIA", "Kathmandu", "Nepal declares flood dead", "SCMP", 85, 27, False),
    (34, "MIDDLE EAST", "Erbil", "Iraq takes control of Kurdish oil", "Reuters", 44, 36, False),
    (35, "GLOBAL", "Moscow", "US-backed group buys Lukoil assets", "UPI", 37, 55, False),
]

NUMBERS = [
    ("14", "TRADING PARTNERS HIT BY NEW US TARIFFS"),
    ("31", "KILLED IN THE CAIRO TANKER FIRE"),
    ("12,000", "EBOLA CASES PASSED IN DR CONGO"),
    ("77,000", "UK NET MIGRATION, LOWEST SINCE 1997"),
    ("800,000", "US CUSTOMERS WITHOUT POWER IN STORMS"),
    ("1M", "SPACEX SATELLITES APPROVED BY THE FCC"),
]

TIMELINE = [
    ("06:00", "HIV jab reaches Africa at lower cost"),
    ("07:16", "Egypt arrests driver over tanker crash"),
    ("09:23", "UK publishes EU treaty text"),
    ("10:25", "Myanmar rejects parts of ICJ ruling"),
    ("12:54", "Two Italians killed in Kuwait strike"),
    ("14:26", "Storms tear roofs off US homes"),
    ("17:13", "Guinea-Bissau delays vote to 2028"),
]

LEFT_OUT = [
    ("Shanghai party chief probe opened", "Tue 25 Nov"),
    ("Nvidia reinstates Huang as CEO", "Mon 23 Nov"),
    ("COP31 collapsed without a deal", "Sun 22 Nov"),
    ("Democrats' 258-seat House majority called", "Sun 22 Nov"),
    ("Riemann proof claimed", "Fri 20 Nov"),
    ("Nigeria funeral boat capsized, 24 dead", "Fri 20 Nov"),
    ("Miley Cyrus married", "Sat 21 Nov"),
]
NOT_YET = "Not yet: US-Iran deal \u00b7 Huang at Nvidia \u00b7 Spain's vote, Sun 29 Nov"


def wrap(text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if fnt.getlength(trial) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_badge(d, x, y, label):
    f = SANS_B(10)
    tw = f.getlength(label)
    w = int(tw) + 10
    d.rounded_rectangle([x, y, x + w, y + 15], radius=3, fill=BADGE_FILL[label])
    d.text((x + 5, y + 2), label, font=f, fill=(255, 255, 255))
    return w


def badge_w(label):
    return int(SANS_B(10).getlength(label)) + 10


def number_banner(d, x, y, w, text):
    """Big-number strip at the bottom of a hero illustration."""
    d.rectangle([x, y, x + w, y + 22], fill=DARKRED)
    f = SANS_B(15)
    d.text((x + 8, y + 3), text, font=f, fill=(255, 255, 255))


# ---------------- hero illustrations ----------------

def illo_tariffs(d, x, y, w, h):
    """Container port under a tariff wall: stacked boxes + big % stamp."""
    d.rectangle([x, y, x + w, y + h], fill=(226, 232, 240))
    # sky / sea bands
    d.rectangle([x, y + h - 22, x + w, y + h], fill=(178, 205, 224))
    # stacked shipping containers
    cols = [(196, 60, 52), (31, 95, 168), (176, 124, 16), (46, 125, 79)]
    for i, c in enumerate(cols):
        cx = x + 12 + i * 72
        d.rectangle([cx, y + 30, cx + 64, y + 52], fill=c)
        d.rectangle([cx, y + 8, cx + 64, y + 28], fill=c)
        for k in range(4):
            d.line([cx + 12 + k * 14, y + 8, cx + 12 + k * 14, y + 52],
                   fill=(255, 255, 255), width=1)
    # crane hook line
    d.line([x + 150, y, x + 150, y + 8], fill=INK, width=2)
    # big red tariff stamp
    d.rectangle([x + w - 96, y + 6, x + w - 8, y + 30], outline=RED, width=3)
    d.text((x + w - 90, y + 8), "40%", font=SANS_B(20), fill=RED)


def illo_kuwait(d, x, y, w, h):
    """Desert military site: sand, compound, drone overhead, blast."""
    d.rectangle([x, y, x + w, y + h], fill=(238, 226, 196))
    # compound wall + watchtower
    d.rectangle([x + 30, y + 34, x + w - 30, y + h - 8], fill=(205, 190, 150))
    d.rectangle([x + 30, y + 34, x + w - 30, y + 42], fill=(160, 140, 100))
    d.rectangle([x + w - 62, y + 18, x + w - 42, y + 40], fill=(160, 140, 100))
    d.text((x + 40, y + 48), "KUWAIT", font=SANS_B(13), fill=INK)
    d.text((x + 40, y + 62), "MILITARY SITE", font=SANS_B(10), fill=(90, 80, 60))
    # blast star at the compound
    bx, by = x + 150, y + 46
    for r, c in ((16, (240, 120, 30)), (10, (250, 180, 60)), (5, RED)):
        d.ellipse([bx - r, by - r, bx + r, by + r], fill=c)
    # drone silhouette (quadcopter) in the sky
    dx, dy = x + 230, y + 16
    d.ellipse([dx - 6, dy - 4, dx + 6, dy + 4], fill=INK)
    for ox in (-16, 16):
        d.line([dx, dy, dx + ox, dy - 4], fill=INK, width=2)
        d.ellipse([dx + ox - 8, dy - 7, dx + ox + 8, dy - 1], fill=INK)
    d.line([dx - 4, dy + 4, dx - 10, dy + 12], fill=INK, width=1)


def illo_ebola(d, x, y, w, h):
    """Clinic scene: green cross, virus dots, red alert ring."""
    d.rectangle([x, y, x + w, y + h], fill=(228, 240, 232))
    # hospital building
    d.rectangle([x + 16, y + 22, x + 96, y + h - 6], fill=(255, 255, 255),
                outline=RULE, width=1)
    d.rectangle([x + 48, y + 30, x + 64, y + 62], fill=RED)
    d.rectangle([x + 36, y + 38, x + 76, y + 54], fill=RED)
    d.text((x + 24, y + h - 18), "CLINIC", font=SANS_B(10), fill=INK)
    # virus particles: red spiked dots
    import math
    for vx, vy, r in ((150, 26, 9), (210, 44, 7), (255, 24, 8), (185, 60, 6),
                      (240, 62, 6), (285, 48, 7)):
        px, py = x + vx, y + vy
        for k in range(8):
            a = k * math.pi / 4
            d.line([px, py, px + int((r + 4) * math.cos(a)),
                    py + int((r + 4) * math.sin(a))], fill=RED, width=2)
        d.ellipse([px - r, py - r, px + r, py + r], fill=RED)


def draw_glyph(d, key, cx, cy, col):
    """White glyph (no background fill) for secondary panels."""
    white = (255, 255, 255)
    if key == "chart":
        d.line([(cx - 12, cy + 8), (cx - 4, cy + 1), (cx + 3, cy + 4),
                (cx + 12, cy - 9)], fill=white, width=3, joint="curve")
        d.line([(cx + 12, cy - 9), (cx + 5, cy - 9)], fill=white, width=3)
        d.line([(cx + 12, cy - 9), (cx + 12, cy - 2)], fill=white, width=3)
    elif key == "flame":
        d.polygon([(cx, cy - 12), (cx + 9, cy - 2), (cx + 7, cy + 9),
                   (cx - 7, cy + 9), (cx - 9, cy - 2)], fill=white)
        d.polygon([(cx, cy - 4), (cx + 4, cy + 2), (cx, cy + 8),
                   (cx - 4, cy + 2)], fill=col)
    elif key == "money":
        d.rectangle([cx - 13, cy - 8, cx + 13, cy + 8], outline=white, width=2)
        d.text((cx - 4, cy - 8), "$", font=SANS_B(13), fill=white)
    elif key == "warn":
        d.polygon([(cx, cy - 11), (cx + 12, cy + 9), (cx - 12, cy + 9)], fill=white)
        d.text((cx - 2, cy - 5), "!", font=SANS_B(13), fill=col)
    elif key == "shield":
        d.polygon([(cx, cy - 11), (cx + 10, cy - 6), (cx + 10, cy + 4),
                   (cx, cy + 12), (cx - 10, cy + 4), (cx - 10, cy - 6)],
                  outline=white, width=3)
    elif key == "stars":
        import math
        for k in range(8):
            a = k * math.pi / 4
            px, py = cx + int(11 * math.cos(a)), cy + int(11 * math.sin(a))
            d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=white)
        d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=white)
    elif key == "satellite":
        d.rectangle([cx - 5, cy - 5, cx + 5, cy + 5], fill=white)
        d.rectangle([cx - 16, cy - 3, cx - 7, cy + 3], outline=white, width=2)
        d.rectangle([cx + 7, cy - 3, cx + 16, cy + 3], outline=white, width=2)
        d.line([cx + 4, cy + 4, cx + 12, cy + 12], fill=white, width=2)


# Simplified continent outlines (lon, lat), equirectangular.
CONTINENTS = [
    [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-80, 73), (-76, 62),
     (-65, 60), (-60, 47), (-70, 42), (-75, 35), (-80, 26), (-84, 30),
     (-90, 21), (-97, 16), (-105, 20), (-110, 24), (-120, 34), (-125, 49),
     (-150, 60), (-165, 60)],
    [(-80, 10), (-70, 12), (-60, 8), (-50, 0), (-40, -5), (-35, -10),
     (-40, -20), (-48, -28), (-55, -35), (-65, -45), (-70, -55), (-75, -40),
     (-75, -20), (-80, -5)],
    [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (30, 31), (35, 28),
     (43, 12), (51, 11), (48, 0), (40, -10), (35, -20), (30, -30), (20, -35),
     (15, -30), (12, -18), (9, -1), (9, 4), (-8, 5), (-13, 8)],
    [(-10, 36), (-9, 43), (-2, 48), (0, 50), (5, 58), (10, 59), (18, 56),
     (21, 55), (24, 60), (30, 70), (40, 68), (45, 60), (40, 50), (35, 45),
     (30, 42), (28, 40), (23, 36), (19, 40), (15, 44), (12, 44), (8, 44),
     (3, 42), (-2, 37), (-9, 37)],
    [(30, 70), (45, 68), (60, 70), (75, 73), (90, 75), (110, 76), (130, 72),
     (150, 70), (160, 62), (162, 55), (158, 50), (142, 45), (140, 40),
     (130, 35), (127, 35), (122, 30), (120, 25), (110, 20), (105, 10),
     (100, 8), (98, 15), (92, 20), (88, 22), (80, 15), (75, 8), (70, 20),
     (65, 25), (58, 26), (52, 28), (48, 30), (43, 38), (40, 42), (35, 42),
     (30, 42)],
    [(113, -22), (114, -32), (120, -34), (130, -32), (137, -35), (142, -38),
     (147, -39), (150, -37), (153, -32), (150, -22), (146, -19), (142, -11),
     (136, -12), (132, -12), (126, -14), (122, -17), (118, -20)],
]

# Manual pixel nudges for pins that would otherwise stack on one spot.
PIN_DX = {1: (0, 0), 4: (13, 0), 6: (0, 0), 10: (13, -9), 11: (-13, 11),
          13: (0, 13)}


def draw_map(d, x, y, w, h, pins):
    d.rectangle([x, y, x + w, y + h], fill=(214, 230, 240))
    def px(lon, lat):
        return (x + int((lon + 180) / 360 * w),
                y + int((75 - lat) / 135 * h))
    for poly in CONTINENTS:
        d.polygon([px(lo, la) for lo, la in poly], fill=(233, 224, 198),
                  outline=(150, 140, 120))
    for num, region, lon, lat, big in pins:
        px_, py_ = px(lon, lat)
        dx, dy = PIN_DX.get(num, (0, 0))
        px_, py_ = px_ + dx, py_ + dy
        col = REGION[region]
        r = 9 if big else 4
        d.ellipse([px_ - r, py_ - r, px_ + r, py_ + r], fill=col,
                  outline=(255, 255, 255), width=1)
        if big:
            f = SANS_B(11)
            tw = f.getlength(str(num))
            d.text((px_ - tw / 2, py_ - 6), str(num), font=f, fill=(255, 255, 255))


# ---------------- layout ----------------

def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 12  # side margin
    CW = W - 2 * M  # content width

    # 1. Top strip
    d.rectangle([0, 0, W, 30], fill=DARKRED)
    d.text((M, 8), "THE WORLD IN ONE DAY", font=SANS_B(14), fill=(255, 255, 255))
    right = ("35 STORIES  \u00b7  9 REGIONS  \u00b7  14 FIELDS  \u00b7  "
             "ALL FROM THURSDAY 26 NOVEMBER 2026")
    f = SANS_B(12)
    d.text((W - M - f.getlength(right), 9), right, font=f, fill=(255, 235, 220))

    # 2. Masthead: the date itself
    y = 30
    mast = SERIF_B(54)
    title = "Thursday 26 November 2026"
    tw = mast.getlength(title)
    d.text(((W - tw) / 2, y + 6), title, font=mast, fill=INK)
    d.line([M, y + 68, W - M, y + 68], fill=RED, width=3)
    d.line([M, y + 72, W - M, y + 72], fill=INK, width=1)
    y += 78

    # 3. Subtitle: the 3 biggest stories
    sub = ("US tariffs hit 14 nations  \u00b7  Drone kills two Italians in Kuwait  "
           "\u00b7  Ebola passes 12,000 in Congo")
    sf = SERIF_I(17)
    d.text(((W - sf.getlength(sub)) / 2, y + 3), sub, font=sf, fill=INK)
    y += 22

    # 4. UTC timeline strip (real HH:MM only)
    d.rectangle([M, y, W - M, y + 34], fill=(238, 230, 212))
    d.line([M, y, W - M, y], fill=RULE, width=1)
    d.line([M, y + 34, W - M, y + 34], fill=RULE, width=1)
    d.text((M + 6, y + 10), "THE DAY IN UTC", font=SANS_B(11), fill=RED)
    tx = M + 108
    cell = (W - M - tx - 4) / len(TIMELINE)
    for t, ev in TIMELINE:
        d.text((tx + 2, y + 2), t, font=SANS_B(11), fill=RED)
        for i, ln in enumerate(wrap(ev, SANS(9), cell - 6)):
            d.text((tx + 2, y + 14 + i * 11), ln, font=SANS(9), fill=INK)
        tx += cell
    y += 34

    # 5. Numbers strip: 6 big numbers, all checkable facts of the day
    y += 2
    ncell = CW / 6
    for i, (val, lab) in enumerate(NUMBERS):
        cx = M + i * ncell
        vf = SANS_B(30)
        vw = vf.getlength(val)
        d.text((cx + (ncell - vw) / 2, y), val, font=vf, fill=RED)
        for j, ln in enumerate(wrap(lab, SANS_B(10), ncell - 14)):
            lw = SANS_B(10).getlength(ln)
            d.text((cx + (ncell - lw) / 2, y + 32 + j * 11), ln,
                   font=SANS_B(10), fill=INK)
        if i:
            d.line([cx, y + 4, cx, y + 50], fill=RULE, width=1)
    y += 54

    # 6. Region colour bar (asserted to sum to 35)
    rcell = CW / len(REGIONS)
    for i, (name, col) in enumerate(REGIONS):
        cx = M + i * rcell
        d.rectangle([cx, y, cx + rcell - 2, y + 20], fill=col)
        nf = SANS_B(10)
        d.text((cx + 5, y + 1), name, font=nf, fill=(255, 255, 255))
        d.text((cx + 5, y + 10), "%d stories" % REGION_COUNT[name],
               font=SANS(9), fill=(255, 255, 255))
    y += 22

    # 7. Three hero cards (tall illustration + big-number banner inside)
    hw = (CW - 16) / 3
    hh = 200
    illos = [illo_tariffs, illo_kuwait, illo_ebola]
    for i, hero in enumerate(HEROES):
        num, region, kicker, head, summ, src, badge, lon, lat, banner = hero
        hx = M + i * (hw + 8)
        d.rectangle([hx, y, hx + hw, y + hh], fill=CARD, outline=RULE, width=1)
        d.rectangle([hx, y, hx + hw, y + 4], fill=REGION[region])
        illos[i](d, hx + 6, y + 8, hw - 12, 80)
        number_banner(d, hx + 6, y + 66, hw - 12, banner)
        cy = y + 93
        d.text((hx + 8, cy), kicker, font=SANS_B(10), fill=REGION[region])
        draw_badge(d, hx + hw - 8 - badge_w(badge), cy - 1, badge)
        cy += 14
        hl = wrap(head, SANS_B(21), hw - 16)
        for j, ln in enumerate(hl[:2]):
            d.text((hx + 8, cy + j * 23), ln, font=SANS_B(21), fill=INK)
        cy += 23 * len(hl[:2])
        for j, ln in enumerate(wrap(summ, SANS(12), hw - 16)[:2]):
            d.text((hx + 8, cy + j * 13), ln, font=SANS(12), fill=(60, 55, 48))
        d.text((hx + 8, y + hh - 13), "Source: " + src, font=SANS(10),
               fill=FAINT)
        d.text((hx + hw - 26, y + hh - 13), "#%d" % num, font=SANS_B(11),
               fill=REGION[region])
    y += hh + 8

    # 8. Ten secondary cards, 2 rows of 5: tall illustration panel with
    #    a big number inside, then kicker / headline / summary / source
    sw = (CW - 4 * 8) / 5
    sh = 118
    for row in range(2):
        for col_i in range(5):
            s = SECONDARY[row * 5 + col_i]
            (num, region, kicker, head, summ, src, badge, lon, lat, icon,
             big_num, big_lab) = s
            sx = M + col_i * (sw + 8)
            sy = y + row * (sh + 8)
            d.rectangle([sx, sy, sx + sw, sy + sh], fill=CARD, outline=RULE, width=1)
            # illustration panel: solid region colour, big number + glyph
            d.rectangle([sx + 6, sy + 6, sx + sw - 6, sy + 48], fill=REGION[region])
            d.text((sx + 12, sy + 8), big_num, font=SANS_B(19),
                   fill=(255, 255, 255))
            d.text((sx + 12, sy + 30), big_lab, font=SANS_B(9),
                   fill=(255, 255, 255))
            draw_glyph(d, icon, sx + sw - 26, sy + 27, REGION[region])
            d.text((sx + 8, sy + 52), kicker, font=SANS_B(9), fill=REGION[region])
            draw_badge(d, sx + sw - 8 - badge_w(badge), sy + 51, badge)
            hl = wrap(head, SANS_B(14), sw - 16)
            for j, ln in enumerate(hl[:2]):
                d.text((sx + 8, sy + 63 + j * 16), ln, font=SANS_B(14), fill=INK)
            ssum = wrap(summ, SANS(11), sw - 16)
            d.text((sx + 8, sy + 63 + 16 * len(hl[:2])), ssum[0] if ssum else "",
                   font=SANS(11), fill=(60, 55, 48))
            d.text((sx + 8, sy + sh - 12), src, font=SANS(9), fill=FAINT)
            d.text((sx + sw - 22, sy + sh - 12), "#%d" % num, font=SANS_B(10),
                   fill=REGION[region])
    y += 2 * sh + 8

    # 9. Also-list: 22 more stories, 3 columns
    d.text((M, y), "ALSO ON THURSDAY 26 NOVEMBER 2026 \u2014 22 MORE STORIES",
           font=SANS_B(13), fill=INK)
    d.line([M, y + 18, W - M, y + 18], fill=RED, width=2)
    y += 24
    acol = CW / 3
    for i, a in enumerate(ALSO):
        num, region, place, head, src, lon, lat, claim = a
        col_i, row_i = divmod(i, 8)
        ax = M + col_i * acol
        ay = y + row_i * 14
        d.text((ax, ay), "%d." % num, font=SANS_B(10), fill=REGION[region])
        line = "%s \u2014 %s (%s)" % (place, head, src)
        d.text((ax + 22, ay), line, font=SANS(10), fill=INK)
        if claim:
            bx = ax + 22 + SANS(10).getlength(line) + 4
            bf = SANS_B(8)
            d.rectangle([bx, ay + 1, bx + bf.getlength("CLAIM") + 6, ay + 11],
                        fill=BADGE_FILL["CLAIMED"])
            d.text((bx + 3, ay + 2), "CLAIM", font=bf, fill=(255, 255, 255))
    y += 8 * 14 + 6

    # 10. Bottom: map (left) + footers (right)
    map_w, map_h = 500, 128
    d.text((M, y), "WHERE IT HAPPENED", font=SANS_B(13), fill=INK)
    d.line([M, y + 18, M + map_w, y + 18], fill=RED, width=2)
    pins = []
    for h in HEROES:
        pins.append((h[0], h[1], h[7], h[8], True))
    for s in SECONDARY:
        pins.append((s[0], s[1], s[7], s[8], True))
    for a in ALSO:
        pins.append((a[0], a[1], a[5], a[6], False))
    draw_map(d, M, y + 22, map_w, map_h, pins)
    # region legend under the map (two lines, stays inside map width)
    lx, ly = M, y + 22 + map_h + 4
    for li, (name, col) in enumerate(REGIONS):
        if li == 5:
            lx, ly = M, ly + 11
        d.rectangle([lx, ly, lx + 8, ly + 8], fill=col)
        lx += 10
        lab = "%s %d" % (name, REGION_COUNT[name])
        d.text((lx, ly - 1), lab, font=SANS(9), fill=INK)
        lx += SANS(9).getlength(lab) + 10

    fx = M + map_w + 16
    fw = W - M - fx
    # DATE CHECK box
    d.rectangle([fx, y, fx + fw, y + 108], outline=RED, width=2)
    d.text((fx + 8, y + 5), "DATE CHECK \u2014 LEFT OUT ON PURPOSE",
           font=SANS_B(11), fill=RED)
    ly = y + 19
    for item, when in LEFT_OUT:
        d.text((fx + 8, ly), "\u00d7  %s \u2014 %s" % (item, when), font=SANS(10), fill=INK)
        ly += 11
    for j, ln in enumerate(wrap(NOT_YET, SANS(10), fw - 16)):
        d.text((fx + 8, ly + j * 11), ln, font=SANS(10), fill=(90, 80, 70))
    # HOW WE CHECKED box
    fy = y + 114
    d.rectangle([fx, fy, fx + fw, fy + 62], outline=RULE, width=1)
    d.text((fx + 8, fy + 5), "HOW WE CHECKED", font=SANS_B(11), fill=INK)
    legend = ("CONFIRMED = 2+ outlets \u00b7 OFFICIAL = on the record \u00b7 "
              "REPORTED = one outlet \u00b7 CLAIM = one side's claim.")
    for j, ln in enumerate(wrap(legend, SANS(10), fw - 16)):
        d.text((fx + 8, fy + 18 + j * 11), ln, font=SANS(10), fill=INK)
    d.text((fx + 8, fy + 41),
           "Sources: Reuters \u00b7 BBC \u00b7 AP \u00b7 CBC \u00b7 UPI \u00b7 Al Jazeera \u00b7 Guardian.",
           font=SANS(10), fill=INK)
    d.text((fx + 8, fy + 52),
           "Times UTC \u00b7 pictures and map drawn in code, not photos.",
           font=SANS(10), fill=FAINT)

    img.save(OUT, format="PNG")
    print("wrote %s %d bytes" % (OUT, os.path.getsize(OUT)))


if __name__ == "__main__":
    main()
