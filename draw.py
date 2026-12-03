#!/usr/bin/env python3
"""Draw 'The World in One Day' - Thursday 3 December 2026.

A 1024x1024 newspaper broadsheet built with Pillow. All 40 stories come
from research.md (verified 3 December 2026, Asia/Taipei). Nothing is
invented. The 12 large features use generated illustrations pasted from
illust/; no scene is drawn with code primitives.

Layout, top to bottom:
  masthead -> stats strip -> 12 illustrated features (4 x 3)
  -> story-locator map + HOW SURE column -> UTC timeline
  -> DAY IN NUMBERS strip -> DATE CHECK box + 'Also on Thursday' index.
"""

import hashlib
import os

from PIL import Image, ImageDraw, ImageFont

BASE = os.path.dirname(os.path.abspath(__file__))
TARGET = os.path.join(BASE, "entry.png")
ILLUST_DIR = os.path.join(BASE, "illust")

PAGE_W, PAGE_H = 1024, 1024
PAPER = (248, 244, 233)
INK = (26, 26, 26)
MUTED = (110, 105, 92)
RULE = (60, 58, 50)
CRIMSON = (164, 30, 34)
NAVY = (31, 78, 121)
LEAF = (30, 107, 52)
OCHRE = (154, 106, 0)
SLATE = (90, 90, 90)
LAND = (214, 210, 192)
COAST = (120, 116, 98)
SEA = (232, 230, 216)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def load_font(path, size):
    return ImageFont.truetype(path, size)


def greedy_wrap(canvas, text, face, limit):
    """Split text into lines no wider than limit pixels."""
    out, current = [], ""
    for word in text.split():
        trial = word if not current else current + " " + word
        if canvas.textlength(trial, font=face) <= limit:
            current = trial
        else:
            if current:
                out.append(current)
            current = word
    if current:
        out.append(current)
    return out


def block(canvas, text, face, x, y, limit, most, fill, step):
    """Draw wrapped text, at most `most` lines. Returns the y below it."""
    lines = greedy_wrap(canvas, text, face, limit)[:most]
    for i, line in enumerate(lines):
        canvas.text((x, y + i * step), line, font=face, fill=fill)
    return y + len(lines) * step


def chip_fill(tag):
    return {
        "OFFICIAL": LEAF,
        "REPORT": NAVY,
        "CLAIM": OCHRE,
        "CLOSE": SLATE,
    }.get(tag, NAVY)


def paste_illustration(page, filename, x, y, w, h):
    """Centre-crop a generated illustration into the (x, y, w, h) box."""
    path = os.path.join(ILLUST_DIR, filename)
    art = Image.open(path).convert("RGB")
    want = w / h
    got = art.width / art.height
    if got > want:
        # too wide: trim the sides
        new_w = int(art.height * want)
        left = (art.width - new_w) // 2
        art = art.crop((left, 0, left + new_w, art.height))
    else:
        # too tall: trim top and bottom
        new_h = int(art.width / want)
        top = (art.height - new_h) // 2
        art = art.crop((0, top, art.width, top + new_h))
    art = art.resize((w, h), Image.LANCZOS)
    page.paste(art, (x, y))


# ------------------------------------------------------------------ data
# (story no., headline, dateline, tag, summary, why-it-matters, illust file)
LEADS = [
    (9, "Russian strikes kill 25 in Kyiv", "UKRAINE", "REPORT",
     "Attacks across Ukraine kill 25 and damage the German embassy and "
     "the National Opera.",
     "Kyiv's deadliest day in weeks — and a NATO ally's embassy hit.",
     "media-generation-lead01-kyiv-strikes-0-085cea35-3578-444a-8b67-6fd4d4b52fb9.webp"),
    (18, "Houthi missile debris wounds 4 in Riyadh", "SAUDI ARABIA",
     "OFFICIAL",
     "Debris from an intercepted Houthi missile falls on an Olaya office "
     "tower, injuring four.",
     "War reached downtown Riyadh, capital of the top oil exporter.",
     "media-generation-lead02-riyadh-missile-0-70a7dc1d-c997-4514-9b3d-1f269309726a.webp"),
    (30, "Xi and Kim agree to deepen ties", "BEIJING", "OFFICIAL",
     "Xi and Kim agree closer cooperation on Kim's first state visit to "
     "Beijing in 15 years.",
     "Beijing and Pyongyang are closing ranks as tensions run high.",
     "media-generation-lead03-xi-kim-beijing-0-4659e84b-da9b-46bb-9017-3fc24a27a9fd.webp"),
    (1, "Senate passes Epstein files bill", "WASHINGTON", "OFFICIAL",
     "The Senate unanimously passes the Epstein Files Transparency Act II, "
     "sending it to Trump.",
     "Trump must now decide on a bill his own party passed unanimously.",
     "media-generation-lead04-senate-epstein-0-d4401a78-7de1-43a0-a1ee-03e411c9bb17.webp"),
    (26, "India votes to expand parliament", "NEW DELHI", "OFFICIAL",
     "The Lok Sabha votes 363 in favour: 850 seats, up from 790, and a "
     "33% women's quota.",
     "The world's largest democracy is redrawing itself — more seats, "
     "more women.",
     "media-generation-lead05-india-parliament-0-9629e618-ec90-47e5-be94-0611b3f0ac3f.webp"),
    (14, "German president's historic UK visit", "WINDSOR", "OFFICIAL",
     "King Charles welcomes President Steinmeier at Windsor — first "
     "German state visit in 27 years.",
     "The first German state visit in a generation seals the post-Brexit "
     "reset.",
     "media-generation-lead06-german-state-visit-0-d1bcd047-87e2-4026-a651-b9ce636e2993.webp"),
    (10, "Rubio warns Ukraine war could spread", "BRUSSELS", "OFFICIAL",
     "Rubio warns at NATO the Ukraine war could spread, with \"almost "
     "unimaginable\" dangers.",
     "America's top diplomat says the war may not stay in Ukraine.",
     "media-generation-lead07-rubio-nato-0-69bf9680-a73b-4d6e-995c-97ca4a4e2031.webp"),
    (34, "Chud Thai wins UNESCO heritage status", "THAILAND", "OFFICIAL",
     "UNESCO lists Chud Thai, the Thai national costume, as Intangible "
     "Cultural Heritage.",
     "Thai dress is now world heritage — a proud cultural win.",
     "media-generation-lead08-chud-thai-0-50b5080d-c7bf-4762-95df-da23349ac58d.webp"),
    (11, "November first month past 2°C warming", "GLOBAL", "OFFICIAL",
     "November 2026 averaged 2.05°C above pre-industrial levels, per "
     "Copernicus — a first.",
     "The planet blew past the Paris 2°C ceiling for a whole month.",
     "media-generation-lead09-climate-2c-0-7ce394a4-d31d-49da-aa00-3bc155e719ff.webp"),
    (38, "Marsh ton powers Australia past England", "CANBERRA", "OFFICIAL",
     "Australia beat England by 33 runs as Marsh scored 105, his second "
     "straight ton.",
     "Back-to-back hundreds ended England's tour on a high for the hosts.",
     "media-generation-lead10-marsh-century-0-2681765e-02ae-49c5-a3f4-2fed12b94194.webp"),
    (20, "Lebanon, Israel hold first direct talks", "BEIRUT", "REPORT",
     "Lebanon and Israel hold their first direct talks in decades, a "
     "landmark in an old standoff.",
     "Two countries still formally at war sat down together for the "
     "first time in decades.",
     "media-generation-lead11-lebanon-israel-talks-0-6690559b-ad99-40d1-80ae-c89ca023b482.webp"),
    (2, "Supreme Court split on gun bans", "WASHINGTON", "REPORT",
     "The Supreme Court hears arguments on state assault-weapons bans and "
     "appears divided.",
     "The ruling will decide whether assault-weapons bans survive "
     "nationwide.",
     "media-generation-lead12-supreme-court-guns-0-c3651433-5a47-45bb-a1f1-2c739c874be3.webp"),
]

# The other 28 stories, as they appear in the "Also on Thursday" index.
REST = [
    (3, "Ford recalls 704,000 SUVs over CO leak"),
    (4, "US defines ultraprocessed food for schools"),
    (5, "Chile frees French athletes, fines $50,000"),
    (6, "Haiti opens new public hospital despite gangs"),
    (7, "Paraguay ex-first lady charged in bank case"),
    (8, "Mexico MPs camp inside electoral authority"),
    (12, "Germany plans €6.7bn space defence"),
    (13, "Slovakia evacuates 500 Roma after fire"),
    (15, "UK to scrap jury trials for some crimes"),
    (16, "UK arrests two over suspected Iran help"),
    (17, "UK's first robotic mastectomy hailed"),
    (19, "Saudi seeks UN terrorist tag for Houthis"),
    (21, "Eisenkot's path to ousting Netanyahu narrows"),
    (22, "Senegal asks TikTok to remove boat videos"),
    (23, "African leaders gather in Ghana"),
    (24, "Gambia's Barrow vows term limits"),
    (25, "UAE quits Sudan peace group"),
    (27, "India to build new nuclear submarines"),
    (28, "ISRO launches NVS-03 navigation satellite"),
    (29, "Sri Lanka Navy arrests 17 Indian fishermen"),
    (31, "Japan services growth slows to six-month low"),
    (32, "Pentagon: China tested a space weapon"),
    (33, "Nio loss narrows as revenue jumps 56%"),
    (35, "Malaysia arrests 22 in military drug bust"),
    (36, "Thailand targets 160 toxic-waste factories"),
    (37, "Cambodia opens Techo Peace Museum"),
    (39, "ASX rises 1% as Northern Star jumps"),
    (40, "Gold Fields revises $26bn Northern Star bid"),
]

# (hours after 00:00 UTC, short label, story no.)
DAYLINE = [
    (0.58, "00:35 Japan PMI", 31),
    (1.57, "01:34 Riyadh blast", 18),
    (2.05, "02:03 Rubio warns", 10),
    (2.60, "02:36 2°C record", 11),
    (3.33, "03:20 Lanka arrests", 29),
    (5.68, "05:41 Kyiv toll 25", 9),
    (9.00, "Morning Windsor visit", 14),
]

NUMBERS = [
    ("25", "killed in Kyiv"),
    ("704,000", "Ford recall"),
    ("850", "seats in India"),
    ("2.05°C", "November warming"),
    ("€6.7bn", "German space defence"),
    ("105", "Marsh runs"),
]

LEFT_OUT = [
    ("MH370 search “resumes Dec 30”", "announced 3 Dec 2025, not 2026"),
    ("Buffett & Michael Caine die", "died 1 Dec 2026, not 3 Dec"),
]

# ---------------------------------------------------------------- sections
def paint_masthead(canvas):
    canvas.line([(20, 6), (PAGE_W - 20, 6)], fill=RULE, width=2)
    canvas.text((PAGE_W // 2, 12), "THE WORLD IN ONE DAY",
                font=load_font(SERIF_B, 46), fill=INK, anchor="ma")
    canvas.text((20, 66), "THURSDAY, 3 DECEMBER 2026",
                font=load_font(SANS_B, 13), fill=CRIMSON)
    canvas.text((PAGE_W - 20, 66),
                "FIRST EDITION  ·  ALL STORIES DATED 3 DECEMBER 2026",
                font=load_font(SANS_B, 13), fill=INK, anchor="ra")
    canvas.line([(20, 86), (PAGE_W - 20, 86)], fill=RULE, width=2)


def paint_stats(canvas):
    y = 92
    canvas.text((20, y), "40 STORIES", font=load_font(SANS_B, 13), fill=INK)
    canvas.text((150, y), "10 REGIONS", font=load_font(SANS_B, 13), fill=INK)
    canvas.text((280, y), "12 ILLUSTRATED FEATURES",
                font=load_font(SANS_B, 13), fill=INK)
    canvas.text((PAGE_W - 20, y), "VERIFIED 3 DEC 2026",
                font=load_font(SANS_B, 13), fill=CRIMSON, anchor="ra")
    canvas.line([(20, 112), (PAGE_W - 20, 112)], fill=RULE, width=1)


def paint_feature(canvas, page, item, x, y, cw, ch):
    num, head, place, tag, summ, why, art_file = item
    ill_h = 62
    paste_illustration(page, art_file, x, y, cw, ill_h)
    canvas.rectangle([x, y, x + cw, y + ill_h], outline=INK, width=1)
    canvas.ellipse([x + 4, y + 4, x + 26, y + 26], fill=CRIMSON,
                   outline=PAPER)
    canvas.text((x + 15, y + 7), str(num), font=load_font(SANS_B, 12),
                fill=(255, 255, 255), anchor="ma")
    # tag chip + dateline
    ty = y + ill_h + 4
    canvas.rectangle([x, ty, x + 76, ty + 14], fill=chip_fill(tag))
    canvas.text((x + 38, ty + 1), tag, font=load_font(SANS_B, 9),
                fill=(255, 255, 255), anchor="ma")
    canvas.text((x + 82, ty + 1), place, font=load_font(SANS_B, 10),
                fill=MUTED)
    # headline, summary, why-it-matters
    hy = ty + 18
    end = block(canvas, head, load_font(SERIF_B, 13), x, hy, cw, 2, INK, 15)
    sy = hy + 32
    block(canvas, summ, load_font(SANS, 10), x, sy, cw, 2, INK, 12)
    wy = sy + 26
    canvas.text((x, wy), "WHY IT MATTERS", font=load_font(SANS_B, 8),
                fill=CRIMSON)
    block(canvas, why, load_font(SANS, 9), x, wy + 11, cw, 2, (70, 66, 58),
          11)
    canvas.line([(x, y + ch - 2), (x + cw, y + ch - 2)],
                fill=(200, 194, 178), width=1)


def paint_map(canvas, x, y, w, h):
    canvas.text((x, y), "WHERE THE NEWS IS  —  STORY LOCATOR",
                font=load_font(SANS_B, 12), fill=INK)
    top = y + 20
    mh = h - 24
    canvas.rectangle([x, top, x + w, top + mh], fill=SEA, outline=RULE)
    ox, oy = x, top
    # schematic continents, panel-relative
    lands = [
        [(58, 18), (148, 6), (200, 12), (190, 36), (152, 46),
         (118, 42), (78, 50), (54, 36)],                    # N America
        [(164, 52), (192, 52), (206, 76), (188, 92),
         (168, 82), (158, 66)],                             # S America
        [(292, 6), (330, 2), (344, 18), (322, 30),
         (298, 24)],                                        # Europe
        [(292, 36), (340, 32), (354, 56), (332, 84),
         (308, 76), (292, 56)],                             # Africa
        [(350, 4), (484, 2), (542, 14), (578, 34), (542, 56),
         (466, 60), (418, 52), (390, 30), (356, 20)],       # Asia
        [(522, 72), (558, 68), (568, 84), (532, 88)],       # Australia
    ]
    for poly in lands:
        pts = [(ox + px, oy + py) for px, py in poly]
        canvas.polygon(pts, fill=LAND, outline=COAST)
    # numbered pins: (story no., px, py) — panel-relative
    pins = [(1, 100, 40), (2, 132, 20), (9, 318, 22), (18, 408, 54),
            (30, 528, 36), (26, 470, 48), (14, 300, 14), (10, 316, 34),
            (34, 512, 58), (11, 352, 10), (38, 548, 80), (20, 384, 40)]
    for num, px, py in pins:
        cx, cy = ox + px, oy + py
        canvas.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=CRIMSON,
                       outline=PAPER)
        canvas.text((cx, cy - 6), str(num), font=load_font(SANS_B, 8),
                    fill=(255, 255, 255), anchor="ma")


def paint_how_sure(canvas, x, y, w, h):
    canvas.text((x, y), "HOW SURE ARE WE?", font=load_font(SANS_B, 12),
                fill=INK)
    rows = [
        ("OFFICIAL", LEAF, "Stated by an authority, on the record."),
        ("REPORT", NAVY, "Press report, named outlet, dated 3 Dec."),
        ("CLAIM", OCHRE, "Attributed claim, not independently verified."),
        ("CLOSE", SLATE, "From confidential papers, not yet announced."),
    ]
    yy = y + 24
    for tag, col, desc in rows:
        canvas.rectangle([x, yy, x + 76, yy + 15], fill=col)
        canvas.text((x + 38, yy + 2), tag, font=load_font(SANS_B, 9),
                    fill=(255, 255, 255), anchor="ma")
        canvas.text((x + 84, yy + 2), desc, font=load_font(SANS, 9),
                    fill=INK)
        yy += 24
    canvas.text((x, yy + 2),
                "Every story is dated 3 December 2026 on its source.",
                font=load_font(SANS, 9), fill=MUTED)
    canvas.line([(x, y + h - 2), (x + w, y + h - 2)], fill=RULE, width=1)


def paint_dayline(canvas, x, y, w):
    canvas.text((x, y), "THE DAY IN UTC  —  3 DECEMBER 2026",
                font=load_font(SANS_B, 12), fill=INK)
    span = 12.0  # 00:00 -> 12:00 UTC
    strip = y + 32
    for hr in range(0, 13, 3):
        px = x + (hr / span) * w
        canvas.line([(px, strip - 4), (px, strip + 4)], fill=RULE, width=1)
        canvas.text((px, strip - 15), "%02d:00" % hr,
                    font=load_font(SANS, 8), fill=MUTED, anchor="ma")
    canvas.line([(x, strip), (x + w, strip)], fill=RULE, width=2)
    for i, (off, label, num) in enumerate(DAYLINE):
        px = x + (off / span) * w
        cx = min(max(px, x + 62), x + w - 62)
        canvas.ellipse([px - 4, strip - 4, px + 4, strip + 4],
                       fill=CRIMSON)
        row = i % 3
        ly = strip + 10 + row * 11
        canvas.text((cx, ly), label, font=load_font(SANS_B, 8), fill=INK,
                    anchor="ma")


def paint_numbers(canvas, x, y, w):
    canvas.text((x, y), "DAY IN NUMBERS",
                font=load_font(SANS_B, 11), fill=CRIMSON)
    parts = []
    for value, what in NUMBERS:
        parts.append("%s %s" % (value, what))
    line = "  ·  ".join(parts)
    canvas.text((x + 128, y), line, font=load_font(SANS_B, 10), fill=INK)


def paint_bottom(canvas, y):
    # DATE CHECK (left)
    x = 20
    canvas.text((x, y), "DATE CHECK — ALL 40 STORIES DATED 3 DEC 2026",
                font=load_font(SANS_B, 11), fill=CRIMSON)
    yy = y + 20
    yy = block(canvas, "All 40 stories are dated 3 December 2026 on their "
               "sources. Several describe 2 Dec events — the Senate vote, "
               "the Ford recall, the Xi–Kim meeting — published as Dec 3 "
               "news.",
               load_font(SANS, 9), x, yy, 320, 4, INK, 11) + 4
    canvas.text((x, yy), "LEFT OUT ON PURPOSE:", font=load_font(SANS_B, 9),
                fill=INK)
    yy += 13
    for head, when in LEFT_OUT:
        canvas.text((x, yy), "✕", font=load_font(SANS_B, 10), fill=CRIMSON)
        yy = block(canvas, "%s — %s." % (head, when), load_font(SANS, 9),
                   x + 14, yy, 306, 2, INK, 11) + 2

    # ALSO ON THURSDAY (right, 3 columns)
    x = 360
    canvas.text((x, y), "ALSO ON THURSDAY — THE OTHER 28 STORIES",
                font=load_font(SANS_B, 11), fill=INK)
    col_w = 210
    per_col = 10
    for i, (num, head) in enumerate(REST):
        col, row = i // per_col, i % per_col
        ix = x + col * (col_w + 6)
        iy = y + 20 + row * 10
        canvas.text((ix, iy), "%d." % num, font=load_font(SANS_B, 8),
                    fill=CRIMSON)
        canvas.text((ix + 20, iy), head, font=load_font(SANS, 8), fill=INK)


def build():
    page = Image.new("RGB", (PAGE_W, PAGE_H), PAPER)
    canvas = ImageDraw.Draw(page)

    paint_masthead(canvas)
    paint_stats(canvas)

    cw, ch = 238, 176
    for i, item in enumerate(LEADS):
        col, row = i % 4, i // 4
        fx = 20 + col * (cw + 10)
        fy = 118 + row * (ch + 6)
        paint_feature(canvas, page, item, fx, fy, cw, ch)

    paint_map(canvas, 20, 666, 640, 112)
    paint_how_sure(canvas, 672, 666, 332, 112)

    paint_dayline(canvas, 20, 786, 984)
    paint_numbers(canvas, 20, 866, 984)

    paint_bottom(canvas, 890)

    canvas.line([(20, 1014), (PAGE_W - 20, 1014)], fill=RULE, width=1)

    page.save(TARGET, "PNG", optimize=True)
    size = os.path.getsize(TARGET)
    digest = hashlib.sha256(open(TARGET, "rb").read()).hexdigest()
    print("wrote %s: %d bytes, sha256 %s" % (TARGET, size, digest))
    return size, digest


if __name__ == "__main__":
    build()
