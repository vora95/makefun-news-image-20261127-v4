#!/usr/bin/env python3
"""render.py — draw the v3 front page (THE DAY IN FULL) to /output/entry.png.

Deterministic: no network, no clock, no unseeded randomness. Two runs
produce identical bytes. Entry is shipped pre-rendered; main.py only copies.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BASE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(BASE, "fonts")
OUT = "/output/entry.png"

PAPER = (248, 244, 233)
INK = (26, 26, 26)
RED = (164, 18, 31)
NAVY = (27, 42, 74)
DARKNAVY = (20, 33, 61)
GRAY = (107, 107, 107)
LIGHT = (233, 228, 214)
OCEAN = (207, 224, 232)
LAND = (232, 221, 192)
RULE = (180, 172, 150)

STATUS = {
    "CONFIRMED": (30, 125, 50),
    "OFFICIAL": (27, 42, 74),
    "REPORTED": (178, 106, 0),
    "CLAIM": (164, 18, 31),
    "FORECAST": (106, 27, 154),
}
REGION_COLORS = {
    "N America": (164, 18, 31),
    "S America": (214, 110, 30),
    "Europe": (43, 87, 160),
    "Africa": (139, 94, 52),
    "Middle East": (120, 20, 20),
    "S Asia": (46, 125, 70),
    "E Asia": (0, 128, 128),
    "Oceania": (106, 76, 160),
    "Global": (110, 110, 110),
}


def font(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), size)


SERIF_B = lambda s: font("LiberationSerif-Bold.ttf", s)
SERIF = lambda s: font("LiberationSerif-Regular.ttf", s)
SERIF_I = lambda s: font("LiberationSerif-Italic.ttf", s)
SANS_B = lambda s: font("LiberationSans-Bold.ttf", s)
SANS = lambda s: font("LiberationSans-Regular.ttf", s)


def text_w(draw, text, f):
    return draw.textlength(text, font=f)


def wrap(draw, text, f, max_w):
    """Greedy word wrap to max width. Returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if text_w(draw, trial, f) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, lines, x, y, f, fill, leading):
    for ln in lines:
        draw.text((x, y), ln, font=f, fill=fill)
        y += leading
    return y


# ---------------------------------------------------------------- stories
# region, field, location, topic, headline, body, status, source, scene, pin
HEROES = [
    dict(n=1, region="Middle East", field="War", loc="KUWAIT", topic="DRONE STRIKE",
         head="Two Italians killed in Iranian drone strike on Kuwait",
         body="Drones hit an air-defence station, killing two Rheinmetall Italia technicians; Iran denies any role.",
         why="First deadly strike on a Gulf ally's soil in this crisis — and the victims are Europeans.",
         status="CONFIRMED", source="Reuters", scene="kuwait", pin=(47.5, 29.3)),
    dict(n=2, region="Middle East", field="War", loc="GAZA", topic="WAR",
         head="Israel kills 10 in Gaza; Hamas weighs its reply",
         body="Strikes kill Hamas official Khaled Abu Nada and his wife in Deir al-Balah, a third straight night.",
         why="Hamas says it may not withstand more strikes — the year-old truce is fraying in public.",
         status="REPORTED", source="Reuters", scene="gaza", pin=(34.5, 31.5)),
    dict(n=3, region="N America", field="Economy", loc="USA", topic="BLACK FRIDAY",
         head="Black Friday opens: $12.9bn day ahead",
         body="Adobe forecasts a record $12.9bn in US online sales; 126m Americans plan to shop today.",
         why="The year's biggest shopping day tests the consumer after a year of tariffs and high prices.",
         status="FORECAST", source="Adobe", scene="blackfriday", pin=(-74.0, 40.7)),
]

MAIN = [
    dict(n=4, region="Middle East", field="Energy", loc="SAUDI ARABIA", topic="JAZAN",
         head="Houthi strike hits Jazan refinery; one killed",
         body="Aramco's Jazan refinery hit; one Nepalese worker dies, some units halt.",
         status="CONFIRMED", source="Reuters", scene="jazan", pin=(42.5, 16.9)),
    dict(n=5, region="E Asia", field="Disaster", loc="THAILAND", topic="BANGKOK",
         head="Blast at Bangkok refinery injures nine",
         body="Fire at Bangchak's Phra Khanong plant; three critical, all units shut.",
         status="REPORTED", source="AP", scene="bangkok", pin=(100.5, 13.75)),
    dict(n=6, region="Europe", field="Disaster", loc="SPAIN", topic="IBIZA",
         head="Tanker capsizes off Ibiza; one dead",
         body="Med Emre, carrying 7,000t of diesel, keels over; one rescued.",
         status="REPORTED", source="Reuters", scene="ibiza", pin=(1.4, 38.98)),
    dict(n=7, region="Africa", field="Disaster", loc="EGYPT", topic="GIZA",
         head="31 dead, 20 hurt in Giza tanker fire",
         body="Tanker overturns and explodes; driver arrested after the blaze.",
         status="OFFICIAL", source="AP", scene="giza", pin=(31.2, 30.0)),
    dict(n=8, region="Oceania", field="Politics", loc="NEW ZEALAND", topic="ELECTION",
         head="NZ final count lands today",
         body="400,000 special votes decide a 67-seat coalition edge.",
         status="OFFICIAL", source="NZ Herald", scene="nz", pin=(174.8, -41.3)),
    dict(n=9, region="Europe", field="Migration", loc="UNITED KINGDOM", topic="MIGRATION",
         head="UK net migration lowest since 1997",
         body="ONS puts net migration at 77,000, down from 204,000.",
         status="OFFICIAL", source="ONS", scene="uk", pin=(-0.1, 51.5)),
    dict(n=10, region="N America", field="Economy", loc="USA", topic="ECONOMY",
         head="Trump calls GDP figures 'fake'",
         body="Q3 growth revised up to 4.3%; Trump demands a probe.",
         status="REPORTED", source="Reuters", scene="trump", pin=(-77.0, 38.9)),
    dict(n=11, region="Europe", field="Courts", loc="FRANCE", topic="COURTS",
         head="Depardieu to stand trial for 2018 rape",
         body="A Paris court orders trial over the Charlotte Arnold case.",
         status="OFFICIAL", source="AFP", scene="court", pin=(2.35, 48.85)),
    dict(n=12, region="E Asia", field="Trade", loc="CHINA", topic="TRADE",
         head="China vows response to new US tariffs",
         body="Beijing reserves the right to act as Washington plans duties.",
         status="REPORTED", source="AFP", scene="ship", pin=(121.5, 31.2)),
    dict(n=13, region="Europe", field="Sport", loc="GENEVA", topic="CHESS",
         head="Gukesh, Sindarov draw again",
         body="Game 3 ends in a 60-move draw; Game 4 is Saturday.",
         status="OFFICIAL", source="Chess.com", scene="chess", pin=(6.1, 46.2)),
]

ALSO = [
    (14, "USA • STORM", "Storm cuts power to 900,000", "WSJ"),
    (15, "PAKISTAN", "Mecca alliance meets in Islamabad", "Reuters"),
    (16, "SERBIA", "Early vote called for 27 December", "AFP"),
    (17, "JAPAN", "Tokyo inflation 2.9% above target", "Reuters"),
    (18, "GERMANY", "DAX rallies 2% as stocks rebound", "Reuters"),
    (19, "USA", "Biggest prisoner swap 'shortly'", "Reuters"),
    (20, "HONG KONG", "Year since fire killed 168", "SCMP"),
    (21, "UKRAINE", "Zelensky queries Trump-Putin ties", "BBC"),
    (22, "FRANCE", "Lille end Bayern's unbeaten run 2-1", "AP"),
    (23, "MUSK", "Every US child to get two SpaceX shares", "Reuters"),
    (24, "SINNER", "Out of Australian Open after surgery", "AP"),
    (25, "N. KOREA", "Halts missile shipments to Russia", "Reuters"),
    (26, "AMAZON", "Workers strike in 20+ countries", "UNI Global"),
    (27, "KARACHI", "Building collapse kills 3, injures 14", "Dawn"),
    (28, "NFL", "Bears stun Lions 39-35 on last TD", "AP"),
    (29, "EU", "Leaders debate €1.6T budget, Ukraine aid", "Reuters"),
    (30, "S. AFRICA", "Court kills Ramaphosa report", "Business Day"),
    (31, "INDIA", "Cabinet clears 11,000-crore scheme", "Mint"),
    (32, "CRICKET", "India A face Sri Lanka A in semi", "TOI"),
    (33, "INDIA", "Tata Trusts challenge return", "Mint"),
    (34, "INDIA", "Top court seeks stronger food labels", "TOI"),
    (35, "S. KOREA", "Exam top scorer probed in AI case", "Korea Herald"),
    (36, "CHINA", "Shuts golf courses in crackdown", "SCMP"),
    (37, "BRASIL", "Brazil stands by Milei snub", "UOL"),
    (38, "USA", "Army declares Iowa blast a success", "AP"),
    (39, "INDIA", "China border 'generally stable'", "Reuters"),
    (40, "NZ", "Half of Black Friday deals no cheaper", "Consumer NZ"),
    (41, "RUGBY", "Barrett to captain All Blacks", "NZ Herald"),
    (42, "JAPAN", "School absences hit record 359,000", "Japan Times"),
    (43, "SPAIN", "Races to stop oil spill off Ibiza", "Reuters"),
    (44, "ECB", "Hernández de Cos to lead ECB", "Reuters"),
]

# Region + field for each ALSO brief (story number -> bucket), so the
# region chips and the fields line cover all 44 stories, not just the 13
# illustrated ones. Counts: regions N America 6, S America 1, Europe 11,
# Africa 2, Middle East 3, S Asia 7, E Asia 8, Oceania 4, Global 2 (= 44).
# Fields: Economy 9, Politics 9, Disaster 7, Sport 6, War 5, Courts 5,
# Energy 1, Migration 1, Trade 1 (= 44).
ALSO_REGION = {
    14: "N America", 15: "S Asia", 16: "Europe", 17: "E Asia", 18: "Europe",
    19: "N America", 20: "E Asia", 21: "Europe", 22: "Europe", 23: "Global",
    24: "Oceania", 25: "E Asia", 26: "Global", 27: "S Asia", 28: "N America",
    29: "Europe", 30: "Africa", 31: "S Asia", 32: "S Asia", 33: "S Asia",
    34: "S Asia", 35: "E Asia", 36: "E Asia", 37: "S America", 38: "N America",
    39: "S Asia", 40: "Oceania", 41: "Oceania", 42: "E Asia", 43: "Europe",
    44: "Europe",
}
ALSO_FIELD = {
    14: "Disaster", 15: "Politics", 16: "Politics", 17: "Economy",
    18: "Economy", 19: "War", 20: "Disaster", 21: "Politics", 22: "Sport",
    23: "Economy", 24: "Sport", 25: "War", 26: "Economy", 27: "Disaster",
    28: "Sport", 29: "Politics", 30: "Courts", 31: "Economy", 32: "Sport",
    33: "Courts", 34: "Courts", 35: "Courts", 36: "Politics", 37: "Politics",
    38: "War", 39: "Politics", 40: "Economy", 41: "Sport", 42: "Politics",
    43: "Disaster", 44: "Economy",
}
REGION_ORDER = ["N America", "S America", "Europe", "Africa", "Middle East",
                "S Asia", "E Asia", "Oceania", "Global"]

NUMBERS = [
    ("2", "Italians killed\nin Kuwait"),
    ("10", "killed\nin Gaza"),
    ("$12.9B", "Black Friday\nonline forecast"),
    ("126M", "Americans\nshopping today"),
    ("900,000", "without power\nin US storm"),
    ("77,000", "UK net migration,\n29-year low"),
    ("400,000", "NZ special\nvotes"),
]

UTC = [
    ("00:05", "Front page goes to press"),
    ("01:00", "NZ final count lands"),
    ("04:10", "Bangkok refinery blast"),
    ("05:00", "Amazon strikes begin"),
    ("06:00", "Black Friday opens, US"),
    ("10:00", "Rising Stars semi, Doha"),
    ("11:00", "US stores open"),
    ("14:00", "Gukesh v Sindarov"),
]

DATE_CHECK = [
    "Macy's 100th parade postponed (announced 25 Nov).",
    "Houthi claim on Ras Tanura refinery (25 Nov) — no damage shown.",
    "COP31 ends with no deal (Sun 22 Nov)  •  Indonesia factory fire, 24 dead (Sun 22 Nov).",
    "26/11 Mumbai tributes (26 Nov)  •  US tariffs on 14 partners proposed (Wed 25 Nov).",
    "HOW WE CHECKED — CONFIRMED = 2+ outlets  •  OFFICIAL = on the record  •  REPORTED = one outlet",
    "CLAIM = one side says  •  FORECAST = scheduled for today.",
    "Every story here happened, or was first reported, on Friday 27 November 2026.",
]


# ---------------------------------------------------------------- scenes
def sky(draw, box, top, bot):
    x0, y0, x1, y1 = box
    for i in range(y1 - y0):
        t = i / max(1, (y1 - y0 - 1))
        r = int(top[0] + (bot[0] - top[0]) * t)
        g = int(top[1] + (bot[1] - top[1]) * t)
        b = int(top[2] + (bot[2] - top[2]) * t)
        draw.line([(x0, y0 + i), (x1, y0 + i)], fill=(r, g, b))


def stars(draw, box, seed=7):
    import random
    rnd = random.Random(seed)
    x0, y0, x1, y1 = [int(v) for v in box]
    for _ in range(26):
        x = rnd.randint(x0 + 2, x1 - 2)
        y = rnd.randint(y0 + 2, y0 + (y1 - y0) // 2)
        r = rnd.choice([1, 1, 2])
        draw.ellipse([x - r, y - r, x + r, y + r], fill=(255, 240, 200))


def buildings(draw, box, n=7, base=None, win=(255, 214, 130), seed=3):
    import random
    rnd = random.Random(seed)
    x0, y0, x1, y1 = [int(v) for v in box]
    base = base or y1
    w = (x1 - x0) / n
    for i in range(n):
        bx0 = x0 + i * w + 2
        bx1 = x0 + (i + 1) * w - 2
        bh = rnd.randint(int((y1 - y0) * 0.35), int((y1 - y0) * 0.85))
        draw.rectangle([bx0, base - bh, bx1, base], fill=(38, 44, 66))
        for wy in range(int(base - bh) + 5, int(base) - 4, 9):
            for wx in range(int(bx0) + 4, int(bx1) - 4, 9):
                if rnd.random() < 0.55:
                    draw.rectangle([wx, wy, wx + 4, wy + 5], fill=win)


def smoke(draw, x, y, s=1.0, col=(120, 120, 120)):
    for dx, dy, r in [(0, 0, 9), (10, -8, 12), (-8, -14, 10), (4, -24, 13), (-4, -32, 9)]:
        draw.ellipse([x + dx * s - r * s, y + dy * s - r * s,
                      x + dx * s + r * s, y + dy * s + r * s], fill=col)


def flame(draw, x, y, s=1.0):
    draw.polygon([(x - 12 * s, y), (x - 4 * s, y - 22 * s), (x + 2 * s, y - 8 * s),
                  (x + 8 * s, y - 26 * s), (x + 14 * s, y), (x, y + 4 * s)],
                 fill=(255, 140, 0))
    draw.polygon([(x - 6 * s, y), (x - 2 * s, y - 12 * s), (x + 3 * s, y - 4 * s),
                  (x + 7 * s, y - 14 * s), (x + 8 * s, y), (x, y + 2 * s)],
                 fill=(255, 210, 60))


def tag(draw, x, y, text, fill=RED):
    f = SANS_B(10)
    tw = draw.textlength(text, font=f)
    draw.rectangle([x, y, x + tw + 10, y + 16], fill=fill)
    draw.text((x + 5, y + 2), text, font=f, fill=(255, 255, 255))


def scene_kuwait(draw, box):
    sky(draw, box, (16, 24, 54), (52, 58, 96))
    stars(draw, box, seed=11)
    x0, y0, x1, y1 = box
    draw.ellipse([x1 - 46, y0 + 10, x1 - 22, y0 + 34], fill=(240, 220, 170))  # moon
    buildings(draw, (x0, y0 + 18, x1, y1 - 8), n=7, seed=5)
    # drone + explosion glow
    dx, dy = x0 + (x1 - x0) * 0.62, y0 + 26
    draw.ellipse([dx - 4, dy - 2, dx + 4, dy + 2], fill=(200, 200, 200))
    draw.line([(dx - 10, dy - 4), (dx + 10, dy - 4)], fill=(200, 200, 200), width=2)
    draw.line([(dx - 10, dy + 4), (dx + 10, dy + 4)], fill=(200, 200, 200), width=2)
    for r, c in [(26, (255, 120, 30)), (18, (255, 170, 60)), (10, (255, 220, 120))]:
        draw.ellipse([x0 + 62 - r, y1 - 30 - r, x0 + 62 + r, y1 - 30 + r], fill=c)
    smoke(draw, x0 + 62, y1 - 52, s=0.8, col=(90, 90, 100))
    tag(draw, x0 + 4, y0 + 4, "2 KILLED")


def scene_gaza(draw, box):
    sky(draw, box, (58, 44, 66), (120, 78, 70))
    x0, y0, x1, y1 = box
    draw.ellipse([x0 + 24, y0 + 12, x0 + 52, y0 + 40], fill=(235, 190, 140))  # low sun
    buildings(draw, (x0, y0 + 26, x1, y1 - 8), n=8, seed=9, win=(255, 180, 120))
    smoke(draw, x0 + (x1 - x0) * 0.7, y1 - 34, s=1.0, col=(80, 70, 70))
    smoke(draw, x0 + (x1 - x0) * 0.35, y1 - 28, s=0.7, col=(95, 85, 85))
    tag(draw, x0 + 4, y0 + 4, "10 KILLED")


def scene_blackfriday(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(146, 20, 32))
    # awning stripes
    for i in range(9):
        c = (255, 255, 255) if i % 2 == 0 else (200, 30, 40)
        draw.polygon([(x0 + i * (x1 - x0) // 9, y0 + 26),
                      (x0 + (i + 1) * (x1 - x0) // 9, y0 + 26),
                      (x0 + (i + 1) * (x1 - x0) // 9 - 6, y0 + 44),
                      (x0 + i * (x1 - x0) // 9 + 6, y0 + 44)], fill=c)
    draw.rectangle([x0, y0 + 44, x1, y0 + 48], fill=(60, 10, 14))
    # shop windows with goods
    for i, wx in enumerate([x0 + 14, x0 + (x1 - x0) // 2 - 30, x1 - 78]):
        draw.rectangle([wx, y0 + 56, wx + 62, y1 - 14], fill=(255, 244, 210))
        draw.rectangle([wx + 8, y0 + 64, wx + 54, y0 + 74], fill=(30, 90, 140))
        draw.rectangle([wx + 8, y0 + 80, wx + 30, y0 + 92], fill=(220, 120, 30))
        draw.rectangle([wx + 34, y0 + 80, wx + 54, y0 + 92], fill=(40, 140, 70))
    # SALE sign
    f = SANS_B(20)
    draw.rectangle([x0 + (x1 - x0) // 2 - 52, y0 + 2, x0 + (x1 - x0) // 2 + 52, y0 + 24], fill=(255, 210, 40))
    draw.text((x0 + (x1 - x0) // 2 - 44, y0 + 3), "SALE -50%", font=f, fill=(120, 10, 20))
    # crowd dots
    import random
    rnd = random.Random(4)
    for _ in range(14):
        cx = rnd.randint(int(x0) + 6, int(x1) - 6)
        cy = y1 - rnd.randint(4, 10)
        draw.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=(30, 30, 40))


def scene_jazan(draw, box):
    sky(draw, box, (24, 28, 52), (70, 60, 80))
    x0, y0, x1, y1 = box
    # refinery towers
    for tx in [x0 + 30, x0 + 62, x0 + 100]:
        draw.rectangle([tx, y0 + 26, tx + 16, y1 - 6], fill=(70, 74, 84))
        draw.rectangle([tx + 4, y0 + 14, tx + 12, y0 + 26], fill=(90, 94, 104))
    draw.rectangle([x0 + 130, y0 + 44, x1 - 16, y1 - 6], fill=(56, 60, 70))
    for wx in range(x0 + 136, x1 - 22, 12):
        draw.rectangle([wx, y0 + 52, wx + 6, y0 + 60], fill=(255, 200, 100))
    flame(draw, x0 + 150, y0 + 44, s=1.1)
    smoke(draw, x0 + 150, y0 + 20, s=0.9, col=(85, 85, 95))
    tag(draw, x0 + 4, y0 + 4, "BRENT $96")


def scene_bangkok(draw, box):
    sky(draw, box, (40, 48, 70), (110, 90, 80))
    x0, y0, x1, y1 = box
    # storage tanks
    for tx in [x0 + 12, x0 + 66, x0 + 120]:
        draw.ellipse([tx, y0 + 30, tx + 46, y0 + 44], fill=(150, 150, 150))
        draw.rectangle([tx, y0 + 37, tx + 46, y1 - 8], fill=(170, 170, 165))
        draw.rectangle([tx, y0 + 37, tx + 46, y0 + 42], fill=(120, 120, 115))
    flame(draw, x0 + 90, y0 + 34, s=1.0)
    smoke(draw, x0 + 90, y0 + 12, s=0.8, col=(70, 70, 78))
    tag(draw, x0 + 4, y0 + 4, "9 HURT")


def scene_ibiza(draw, box):
    x0, y0, x1, y1 = box
    sky(draw, box, (70, 110, 150), (150, 190, 215))
    draw.rectangle([x0, y0 + (y1 - y0) * 0.55, x1, y1], fill=(40, 90, 130))
    for i in range(5):
        wy = y0 + (y1 - y0) * 0.55 + 8 + i * 7
        draw.arc([x0 + 6 + i * 12, wy, x0 + 34 + i * 12, wy + 10], 0, 180, fill=(200, 225, 240), width=2)
    # capsized hull tilted
    draw.polygon([(x0 + 40, y0 + 34), (x0 + 130, y0 + 18), (x0 + 138, y0 + 34),
                  (x0 + 46, y0 + 46)], fill=(140, 30, 30))
    draw.rectangle([x0 + 52, y0 + 30, x0 + 120, y0 + 36], fill=(90, 20, 20))
    smoke(draw, x0 + 128, y0 + 16, s=0.6, col=(100, 100, 105))
    tag(draw, x0 + 4, y0 + 4, "7,000T")


def scene_giza(draw, box):
    sky(draw, box, (30, 30, 44), (90, 70, 70))
    x0, y0, x1, y1 = box
    buildings(draw, (x0, y0 + 20, x1, y1 - 8), n=6, seed=13, win=(255, 190, 130))
    flame(draw, x0 + (x1 - x0) * 0.55, y1 - 22, s=1.3)
    smoke(draw, x0 + (x1 - x0) * 0.55, y1 - 48, s=1.0, col=(70, 65, 65))
    tag(draw, x0 + 4, y0 + 4, "31 DEAD")


def scene_nz(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(238, 232, 214))
    draw.rectangle([x0 + 18, y0 + 12, x1 - 18, y0 + 26], fill=(27, 42, 74))
    draw.text((x0 + 24, y0 + 14), "VOTE", font=SANS_B(11), fill=(255, 255, 255))
    # ballot box + check
    draw.rectangle([x0 + 30, y0 + 30, x0 + 78, y1 - 8], fill=(200, 200, 195))
    draw.rectangle([x0 + 24, y0 + 26, x0 + 84, y0 + 32], fill=(160, 160, 155))
    draw.line([(x0 + 92, y0 + 30), (x0 + 104, y0 + 44), (x0 + 128, y0 + 12)],
              fill=(30, 125, 50), width=4)
    draw.text((x0 + 96, y1 - 22), "67 / 131", font=SANS_B(13), fill=(164, 18, 31))


def scene_uk(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(238, 232, 214))
    pts = [(x0 + 10, y1 - 12), (x0 + 50, y1 - 30), (x0 + 90, y1 - 22),
           (x0 + 130, y1 - 40), (x1 - 12, y1 - 52)]
    draw.line(pts, fill=(164, 18, 31), width=3)
    for px, py in pts:
        draw.ellipse([px - 3, py - 3, px + 3, py + 3], fill=(164, 18, 31))
    draw.text((x0 + 8, y0 + 4), "3.4% → 4.3%", font=SANS_B(10), fill=(90, 90, 90))


def scene_trump(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(27, 42, 74))
    # bars rising
    for i, h in enumerate([14, 20, 16, 26, 34]):
        bx = x0 + 12 + i * 26
        draw.rectangle([bx, y1 - 10 - h, bx + 18, y1 - 10], fill=(255, 210, 60) if i == 4 else (120, 150, 200))
    draw.text((x0 + 10, y0 + 4), "Q3 GDP", font=SANS_B(11), fill=(255, 255, 255))
    draw.text((x1 - 52, y0 + 4), "4.3%", font=SANS_B(13), fill=(255, 210, 60))


def scene_court(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(238, 232, 214))
    # courthouse columns
    draw.rectangle([x0 + 8, y0 + 8, x1 - 8, y0 + 14], fill=(120, 100, 70))
    for cx in [x0 + 16, x0 + 52, x0 + 88, x0 + 124]:
        draw.rectangle([cx, y0 + 14, cx + 10, y1 - 12], fill=(150, 130, 95))
    draw.rectangle([x0 + 8, y1 - 12, x1 - 8, y1 - 8], fill=(120, 100, 70))
    # scales
    mx = x0 + (x1 - x0) // 2
    draw.line([(mx, y0 + 18), (mx, y0 + 34)], fill=(60, 60, 60), width=2)
    draw.line([(mx - 22, y0 + 22), (mx + 22, y0 + 22)], fill=(60, 60, 60), width=2)
    draw.polygon([(mx - 30, y0 + 34), (mx - 14, y0 + 34), (mx - 22, y0 + 24)], fill=(180, 150, 60))
    draw.polygon([(mx + 14, y0 + 34), (mx + 30, y0 + 34), (mx + 22, y0 + 24)], fill=(180, 150, 60))


def scene_ship(draw, box):
    x0, y0, x1, y1 = box
    sky(draw, box, (120, 160, 190), (200, 220, 230))
    draw.rectangle([x0, y0 + (y1 - y0) * 0.6, x1, y1], fill=(50, 100, 140))
    # containers
    for i, c in enumerate([(200, 60, 50), (40, 120, 180), (220, 160, 40), (60, 160, 80)]):
        cx = x0 + 14 + i * 34
        draw.rectangle([cx, y0 + 22, cx + 30, y0 + 40], fill=c)
    draw.polygon([(x0 + 8, y0 + 40), (x1 - 8, y0 + 40), (x1 - 20, y1 - 8),
                  (x0 + 20, y1 - 8)], fill=(30, 40, 60))
    draw.text((x0 + 8, y0 + 4), "$95+", font=SANS_B(11), fill=(255, 255, 255))


def scene_chess(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(238, 232, 214))
    s = (y1 - y0 - 8) // 4
    ox, oy = x0 + 8, y0 + 4
    for r in range(4):
        for c in range(4):
            col = (60, 50, 40) if (r + c) % 2 == 0 else (245, 240, 225)
            draw.rectangle([ox + c * s, oy + r * s, ox + (c + 1) * s, oy + (r + 1) * s], fill=col)
    # pieces
    draw.ellipse([ox + s + 3, oy + 3, ox + 2 * s - 3, oy + s - 3], fill=(20, 20, 20))
    draw.ellipse([ox + 2 * s + 3, oy + s + 3, ox + 3 * s - 3, oy + 2 * s - 3], fill=(240, 240, 240))
    draw.ellipse([ox + 3, oy + 2 * s + 3, ox + s - 3, oy + 3 * s - 3], fill=(240, 240, 240))
    draw.text((ox + 3 * s + 2, oy + 3 * s - 14), "1½–1½", font=SANS_B(11), fill=(164, 18, 31))


SCENES = {
    "kuwait": scene_kuwait, "gaza": scene_gaza, "blackfriday": scene_blackfriday,
    "jazan": scene_jazan, "bangkok": scene_bangkok, "ibiza": scene_ibiza,
    "giza": scene_giza, "nz": scene_nz, "uk": scene_uk, "trump": scene_trump,
    "court": scene_court, "ship": scene_ship, "chess": scene_chess,
}


# ---------------------------------------------------------------- map
CONTINENTS = [
    [(3, 7), (10, 4), (20, 3), (28, 6), (30, 12), (26, 16), (24, 22), (18, 26), (12, 24), (8, 18), (4, 12)],
    [(30, 2), (36, 2), (37, 6), (31, 6)],
    [(24, 30), (30, 28), (34, 32), (33, 40), (29, 48), (25, 44), (23, 36)],
    [(44, 26), (52, 24), (58, 27), (60, 34), (56, 44), (50, 48), (46, 40), (43, 32)],
    [(42, 10), (48, 7), (54, 8), (56, 12), (52, 16), (46, 16), (43, 13)],
    [(56, 6), (70, 4), (84, 5), (92, 9), (90, 16), (84, 20), (78, 26), (70, 24), (64, 20), (58, 16), (56, 10)],
    [(74, 30), (78, 32), (76, 36)],
    [(78, 36), (86, 34), (90, 38), (88, 44), (80, 44), (77, 40)],
]


def lonlat_to_xy(lon, lat, box):
    x0, y0, x1, y1 = box
    x = x0 + (lon + 180) / 360 * (x1 - x0)
    y = y0 + (90 - lat) / 180 * (y1 - y0)
    return x, y


def draw_map(draw, box, pins):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=OCEAN)
    for poly in CONTINENTS:
        pts = [(x0 + px / 100 * (x1 - x0), y0 + py / 50 * (y1 - y0)) for px, py in poly]
        draw.polygon(pts, fill=LAND, outline=(190, 175, 140))
    f = SANS_B(8)
    for n, (lon, lat) in pins:
        px, py = lonlat_to_xy(lon, lat, box)
        draw.ellipse([px - 7, py - 7, px + 7, py + 7], fill=RED, outline=(255, 255, 255), width=1)
        tw = draw.textlength(str(n), font=f)
        draw.text((px - tw / 2, py - 5), str(n), font=f, fill=(255, 255, 255))


# ---------------------------------------------------------------- page
def status_chip(draw, x, y, status):
    f = SANS_B(8)
    tw = draw.textlength(status, font=f)
    col = STATUS[status]
    draw.rectangle([x, y, x + tw + 8, y + 12], fill=col)
    draw.text((x + 4, y + 2), status, font=f, fill=(255, 255, 255))
    return tw + 8


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([8, 8, W - 8, H - 8], outline=INK, width=2)

    all_stories = HEROES + MAIN
    regions = {}
    fields = {}
    sources = set()
    for s in all_stories:
        regions[s["region"]] = regions.get(s["region"], 0) + 1
        fields[s["field"]] = fields.get(s["field"], 0) + 1
        sources.add(s["source"])
    for n, loc, head, src in ALSO:
        regions[ALSO_REGION[n]] = regions.get(ALSO_REGION[n], 0) + 1
        fields[ALSO_FIELD[n]] = fields.get(ALSO_FIELD[n], 0) + 1
        sources.add(src)
    n_stories = len(all_stories) + len(ALSO)
    n_regions = len(regions)
    n_sources = len(sources)
    n_fields = len(fields)

    x0, x1 = 16, W - 16
    y = 12

    # masthead band
    d.rectangle([x0, y, x1, y + 26], fill=RED)
    d.text((x0 + 8, y + 5), "THE WORLD IN ONE DAY", font=SANS_B(15), fill=(255, 255, 255))
    right = "%d STORIES  •  %d REGIONS  •  %d SOURCES  •  %d FIELDS" % (
        n_stories, n_regions, n_sources, n_fields)
    d.text((x1 - 8 - text_w(d, right, SANS_B(11)), y + 7), right, font=SANS_B(11), fill=(255, 255, 255))
    y += 30

    # headline
    hl = "Friday 27 November 2026"
    f_hl = SERIF_B(58)
    d.text(((W - text_w(d, hl, f_hl)) / 2, y), hl, font=f_hl, fill=INK)
    y += 60

    # standfirst
    sf = "Two Italians killed in Kuwait, ten dead in Gaza, Black Friday opens — and a storm darkens Thanksgiving."
    f_sf = SERIF_I(15)
    d.text(((W - text_w(d, sf, f_sf)) / 2, y), sf, font=f_sf, fill=RED)
    y += 22

    # region chips (computed over all 44 stories, fixed display order)
    cx = x0
    for reg in REGION_ORDER:
        cnt = regions[reg]
        label = "%s %d" % (reg, cnt)
        f = SANS_B(10)
        tw = text_w(d, label, f)
        d.rectangle([cx, y, cx + tw + 12, y + 18], fill=REGION_COLORS[reg])
        d.text((cx + 6, y + 3), label, font=f, fill=(255, 255, 255))
        cx += tw + 12 + 4
    y += 22

    # fields line
    field_parts = sorted(fields.items(), key=lambda kv: -kv[1])
    fl = "%d FIELDS — " % n_fields + "  •  ".join("%s %d" % (k, v) for k, v in field_parts)
    d.text((x0, y), fl, font=SANS(9), fill=GRAY)
    y += 13

    # numbers strip
    d.line([(x0, y), (x1, y)], fill=RULE, width=1)
    col_w = (x1 - x0) / len(NUMBERS)
    for i, (num, lab) in enumerate(NUMBERS):
        cxc = x0 + i * col_w + col_w / 2
        f_num = SERIF_B(26)
        d.text((cxc - text_w(d, num, f_num) / 2, y + 4), num, font=f_num, fill=RED)
        lines = lab.split("\n")
        ly = y + 30
        for ln in lines:
            f_lab = SANS_B(8)
            d.text((cxc - text_w(d, ln, f_lab) / 2, ly), ln, font=f_lab, fill=INK)
            ly += 9
        if i:
            d.line([(x0 + i * col_w, y + 4), (x0 + i * col_w, y + 48)], fill=RULE, width=1)
    y += 52
    d.line([(x0, y), (x1, y)], fill=RULE, width=1)
    y += 4

    # UTC timeline
    d.text((x0, y), "THE DAY IN UTC", font=SANS_B(10), fill=NAVY)
    ty = y + 16
    d.line([(x0 + 120, ty), (x1, ty)], fill=NAVY, width=2)
    for i, (t, ev) in enumerate(UTC):
        tx = x0 + 120 + i * ((x1 - x0 - 120) / (len(UTC) - 1))
        d.ellipse([tx - 4, ty - 4, tx + 4, ty + 4], fill=RED)
        f_t = SANS_B(9)
        lx = max(x0 + 130, min(tx, x1 - 18))
        d.text((lx - text_w(d, t, f_t) / 2, ty - 14), t, font=f_t, fill=RED)
        f_e = SANS(8)
        ev_lines = wrap(d, ev, f_e, 104)
        ey = ty + 8
        for ln in ev_lines[:1]:
            ex = max(x0 + 68, min(tx - 52, x1 - 106))
            d.text((ex, ey), ln, font=f_e, fill=INK)
            ey += 9
    y += 38

    # hero row
    hero_y = y
    hero_h = 214
    hero_w = int((x1 - x0 - 16) / 3)
    for i, s in enumerate(HEROES):
        hx = x0 + i * (hero_w + 8)
        # scene
        SCENES[s["scene"]](d, (hx, hero_y, hx + hero_w, hero_y + 96))
        yy = hero_y + 100
        d.text((hx, yy), "%d  •  %s  •  %s" % (s["n"], s["loc"], s["topic"]),
               font=SANS_B(10), fill=RED)
        yy += 14
        f_hh = SERIF_B(18)
        for ln in wrap(d, s["head"], f_hh, hero_w)[:2]:
            d.text((hx, yy), ln, font=f_hh, fill=INK)
            yy += 20
        f_b = SANS(10)
        for ln in wrap(d, s["body"], f_b, hero_w)[:2]:
            d.text((hx, yy), ln, font=f_b, fill=INK)
            yy += 12
        f_w = SERIF_I(10)
        for ln in wrap(d, "WHY IT MATTERS  " + s["why"], f_w, hero_w)[:2]:
            d.text((hx, yy), ln, font=f_w, fill=RED)
            yy += 11
        cw = status_chip(d, hx, yy + 1, s["status"])
        d.text((hx + cw + 6, yy + 2), s["source"], font=SANS(9), fill=GRAY)
    y = hero_y + hero_h
    d.line([(x0, y), (x1, y)], fill=RULE, width=1)
    y += 4

    # main grid 2 rows x 5
    grid_y = y
    card_w = int((x1 - x0 - 32) / 5)
    card_h = 132
    for r in range(2):
        for c in range(5):
            s = MAIN[r * 5 + c]
            gx = x0 + c * (card_w + 8)
            gy = grid_y + r * (card_h + 6)
            SCENES[s["scene"]](d, (gx, gy, gx + card_w, gy + 56))
            yy = gy + 60
            d.text((gx, yy), "%d  •  %s  •  %s" % (s["n"], s["loc"], s["topic"]),
                   font=SANS_B(9), fill=RED)
            d.text((gx + card_w - text_w(d, s["source"], SANS(8)), yy), s["source"],
                   font=SANS(8), fill=GRAY)
            yy += 12
            f_gh = SERIF_B(12)
            for ln in wrap(d, s["head"], f_gh, card_w)[:2]:
                d.text((gx, yy), ln, font=f_gh, fill=INK)
                yy += 14
            f_gb = SANS(9)
            for ln in wrap(d, s["body"], f_gb, card_w)[:2]:
                d.text((gx, yy), ln, font=f_gb, fill=INK)
                yy += 11
            status_chip(d, gx, yy + 1, s["status"])
    y = grid_y + 2 * card_h + 6
    d.line([(x0, y), (x1, y)], fill=RULE, width=1)
    y += 4

    # also-on
    d.text((x0, y), "ALSO ON FRIDAY 27 NOVEMBER — %d MORE STORIES" % len(ALSO),
           font=SANS_B(11), fill=INK)
    y += 13
    also_y = y
    col_w = (x1 - x0 - 16) / 3
    per_col = 11
    for ci in range(3):
        col_items = ALSO[ci * per_col:(ci + 1) * per_col]
        cxx = x0 + ci * (col_w + 8)
        yy = also_y
        for n, loc, head, src in col_items:
            line = "%d  %s — %s — %s" % (n, loc, head, src)
            d.text((cxx, yy), line, font=SANS(9), fill=INK)
            yy += 10
    y = also_y + per_col * 10 + 2
    d.line([(x0, y), (x1, y)], fill=RULE, width=1)
    y += 4

    # bottom: map + date check
    bot_y = y
    bot_h = 112
    map_w = 500
    d.text((x0, bot_y), "WHERE IT HAPPENED", font=SANS_B(11), fill=INK)
    d.text((x0 + 150, bot_y), "Pins match story numbers.", font=SANS(9), fill=GRAY)
    draw_map(d, (x0, bot_y + 16, x0 + map_w, bot_y + bot_h - 2),
             [(s["n"], s["pin"]) for s in all_stories])
    dx0 = x0 + map_w + 10
    d.rectangle([dx0, bot_y, x1, bot_y + bot_h - 2], outline=RED, width=2)
    d.text((dx0 + 8, bot_y + 4), "DATE CHECK — WHAT WE LEFT OUT",
           font=SANS_B(11), fill=RED)
    yy = bot_y + 20
    for ln in DATE_CHECK:
        for wln in wrap(d, ln, SANS(9), x1 - dx0 - 16):
            d.text((dx0 + 8, yy), wln, font=SANS(9), fill=INK)
            yy += 11
    y = bot_y + bot_h
    d.line([(x0, y), (x1, y)], fill=RULE, width=1)

    # footer
    d.text((x0, y + 4),
           "Sources: Reuters, AP, AFP, BBC, ONS, NZ Herald, Adobe, WSJ, UNI Global, Dawn, Business Day, Mint, TOI, SCMP, Consumer NZ, Japan Times, Chess.com, UOL, Korea Herald.",
           font=SANS(8), fill=GRAY)
    d.text((x0, y + 4 + 9),
           "Tags: CONFIRMED = 2+ outlets  •  OFFICIAL = on the record  •  REPORTED = one outlet  •  CLAIM = one side says  •  FORECAST = scheduled for today.   Pictures and map: original, drawn in code. — Drawn 27 Nov 2026.",
           font=SANS(8), fill=GRAY)
    print("final y:", y + 22)
    return img


def main():
    img = build()
    os.makedirs("/output", exist_ok=True)
    img.save(OUT, format="PNG")
    print("wrote", OUT, img.size)


if __name__ == "__main__":
    main()
