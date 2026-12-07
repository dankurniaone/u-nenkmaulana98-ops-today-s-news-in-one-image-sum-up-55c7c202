#!/usr/bin/env python3
"""THE WORLD IN ONE DAY - Monday 7 December 2026.
One newspaper front page: 48 dated stories, 10 regions, status tag on
every story, big-number strip, region strip, UTC timeline, 3 real photos
(Wikimedia Commons, CC BY-SA, honestly captioned as file photos),
DATE CHECK box and a clearly labelled WEEKEND background strip.
Stdlib + PIL only. No network. Deterministic.
"""
import hashlib
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from PIL import Image, ImageDraw, ImageFont

BASE = os.path.dirname(os.path.abspath(__file__))
OUTDIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (26, 26, 26)
GREY = (110, 108, 100)
RED = (163, 18, 18)
NAVY = (31, 58, 95)
RULE = (26, 26, 26)
LIGHT = (232, 228, 216)

TAG_COLORS = {
    "CONFIRMED": ((46, 125, 50), (255, 255, 255)),
    "OFFICIAL": ((21, 101, 192), (255, 255, 255)),
    "REPORTED": ((242, 183, 5), (26, 26, 26)),
    "CLAIM": ((198, 40, 40), (255, 255, 255)),
}

# (number, headline, region, tag, source)
STORIES = [
    (1, "UN rights council meets on Rohingya", "W EUROPE", "OFFICIAL", "TBS News / UN"),
    (2, "Bitcoin holds $46,384 into weekly close", "MARKETS", "CONFIRMED", "Finnhub / Deribit"),
    (3, "Barrow leads early Gambia count, 38.1%", "AFRICA", "CONFIRMED", "Gambia Journal"),
    (4, "Berlin hosts talks on private capital", "W EUROPE", "OFFICIAL", "Reuters"),
    (5, "COP30 talks open in Bel\u00e9m", "LATIN AMERICA", "REPORTED", "BBC"),
    (6, "Fed week: 93 of 93 see a rise on Wednesday", "N AMERICA", "CONFIRMED", "Reuters"),
    (7, "Gold steadies after $3,783 Friday close", "MARKETS", "CONFIRMED", "TradingView"),
    (8, "Search for MH370 resumes", "SE ASIA", "REPORTED", "sumi.news"),
    (9, "Car bomb hits Pakistan gold mine", "S ASIA", "REPORTED", "sumi.news"),
    (10, "Nepal returns flood victims after DNA tests", "S ASIA", "REPORTED", "sumi.news"),
    (11, "Three teachers charged over SPM leak", "SE ASIA", "REPORTED", "sumi.news"),
    (12, "Anwar warns over exam leak", "SE ASIA", "REPORTED", "sumi.news"),
    (13, "China: water cannon fired at PH vessel", "SE ASIA", "REPORTED", "sumi.news"),
    (14, "Market collapse kills 2 in East Java", "SE ASIA", "REPORTED", "sumi.news"),
    (15, "Jokowi denies wiretap role", "SE ASIA", "REPORTED", "sumi.news"),
    (16, "Sri Lanka arrests 120 in scam raids", "S ASIA", "REPORTED", "sumi.news"),
    (17, "Hasina stand-off drags on", "S ASIA", "REPORTED", "sumi.news"),
    (18, "Heavy rain soaks western Japan", "E ASIA", "REPORTED", "sumi.news"),
    (19, "Bear attacks injure 2 near Tokyo", "E ASIA", "REPORTED", "sumi.news"),
    (20, "Minister's wife in car crash", "E ASIA", "REPORTED", "sumi.news"),
    (21, "BOJ rate rise on the table", "E ASIA", "REPORTED", "Jagran Josh"),
    (22, "Japan turns to AI for Olympic medals", "E ASIA", "REPORTED", "sumi.news"),
    (23, "Mayor's leave exposes system flaw", "E ASIA", "REPORTED", "sumi.news"),
    (24, "Seoul nominee says sorry", "E ASIA", "REPORTED", "sumi.news"),
    (25, "N Korea hails China summit year", "E ASIA", "REPORTED", "sumi.news"),
    (26, "US admiral warns on China test", "E ASIA", "CLAIM", "sumi.news"),
    (27, "Labour wins NZ recount", "OCEANIA", "REPORTED", "Jagran Josh"),
    (28, "Luxon to take finance role", "OCEANIA", "REPORTED", "Jagran Josh"),
    (29, "Teen ban hit 1.5m accounts, Meta says", "OCEANIA", "REPORTED", "sumi.news"),
    (30, "Surfer killed in shark attack", "OCEANIA", "REPORTED", "sumi.news"),
    (31, "Victoria reviews $29bn rail plan", "OCEANIA", "REPORTED", "sumi.news"),
    (32, "Ukraine talks: date hunt goes on", "E EUROPE", "REPORTED", "Jagran Josh"),
    (33, "Ukraine hails 'Operation Whale'", "E EUROPE", "CLAIM", "sumi.news"),
    (34, "Spain coalition talks grind on", "W EUROPE", "REPORTED", "Asia Today"),
    (35, "Trump presses Fed for cuts", "N AMERICA", "REPORTED", "Reuters"),
    (36, "Trump readies new tariff round", "N AMERICA", "REPORTED", "Reuters"),
    (37, "India markets reopen for Monday", "MARKETS", "REPORTED", "Jagran Josh"),
    (38, "Depression brews in Bay of Bengal", "S ASIA", "OFFICIAL", "IMD / Jagran Josh"),
    (39, "Tiger on the loose in India", "S ASIA", "REPORTED", "sumi.news"),
    (40, "Chamomile first for Chhattisgarh", "S ASIA", "REPORTED", "Jagran Josh"),
    (41, "Police chiefs meet in Tirupati", "S ASIA", "OFFICIAL", "Jagran Josh"),
    (42, "Thailand pushes Myanmar river talks", "SE ASIA", "REPORTED", "sumi.news"),
    (43, "Thailand touts biofuel trade-ins", "SE ASIA", "REPORTED", "sumi.news"),
    (44, "Record barb released in Tonle Sap", "SE ASIA", "REPORTED", "sumi.news"),
    (45, "Hunt for JB car-fire suspects", "SE ASIA", "REPORTED", "sumi.news"),
    (46, "XAT 2027 sign-up ends today", "S ASIA", "OFFICIAL", "Jagran Josh"),
    (47, "BITS pay packages climb", "S ASIA", "REPORTED", "Jagran Josh"),
    (48, "Pakistan mills eye tariff gap", "S ASIA", "REPORTED", "sumi.news"),
]

NUMBERS = [
    ("$46,384", "Bitcoin holds into the weekly close"),
    ("6,733", "BTC of Deribit options expire at 08:00"),
    ("1.5M", "teen accounts hit by Australia's ban"),
    ("38.1%", "Barrow leads the early Gambia count"),
    ("120", "held in Sri Lanka scam raids"),
    ("102kg", "record giant barb released"),
]

REGIONS = [
    ("W EUROPE", 3), ("E EUROPE", 2), ("AFRICA", 1), ("S ASIA", 11),
    ("SE ASIA", 10), ("E ASIA", 9), ("OCEANIA", 5), ("N AMERICA", 3),
    ("LATIN AMERICA", 1), ("MARKETS", 3),
]

TIMELINE = [
    ("00:00", "Bitcoin weekly close"),
    ("03:45", "India markets reopen"),
    ("08:00", "Deribit expiry, 6,733 BTC"),
    ("13:00", "UN rights council, Geneva"),
    ("13:30", "Berlin finance ministers"),
]

PHOTOS = [
    ("geneva.jpg",
     "The Palais des Nations, Geneva. The UN rights council meets on the Rohingya at 14:00 CET. File photo: Wikimedia Commons (CC BY-SA)."),
    ("bitcoin.jpg",
     "A physical bitcoin. BTC holds $46,384 into Monday's weekly close after a $40,833-$47,314 weekend. File photo: Wikimedia Commons (CC BY-SA)."),
    ("bondi.jpg",
     "Bondi Beach, Sydney. 15,000 gathered on Sunday for the 'We Are One' memorial. File photo: Wikimedia Commons (CC BY-SA)."),
]

WEEKEND = [
    ("Sat 5 Dec", "Nidal Hasan executed by firing squad at Fort Hood; first US military execution since 1961."),
    ("Sun 6 Dec", "15,000 gather at Bondi Beach for the 'We Are One' memorial, a week before the attack's first anniversary."),
    ("Sun 6 Dec", "Le Pen meets Meloni in Rome, their first face-to-face meeting in about a decade."),
    ("Sat 5 Dec", "Man Utd 3-1 Coventry; Pochettino's first win after a fan protest delayed kick-off by an hour."),
    ("Sun 6 Dec", "India U19 women complete a 5-0 T20 sweep of England in Surat."),
    ("Fri 4 Dec", "RBI lifts the repo rate 50bp to 6.00%, a sharper rise than markets expected."),
]

DATE_CHECK_LEFT = (
    "Every story above is dated 7 December 2026, by first report in any time zone. "
    "LEFT OUT \u2014 wrong day: Bondi memorial, Spurs 1-0 Arsenal, Man Utd 3-1 Coventry, "
    "Hasan executed, India U19 sweep, Le Pen meets Meloni (Sun 6 / Sat 5); RBI repo 6.00% (Fri 4); "
    "Yemen Council session (Wed 2)."
)
DATE_CHECK_RIGHT = (
    "NOT YET PROVEN: the Gambia final result; whether the Spurs-Arsenal score held; "
    "the hour of the NSW shark attack. The six weekend items below are background only, "
    "dated as they happened, not as Monday news."
)


def font(name, size):
    return ImageFont.truetype(os.path.join(BASE, "assets", name), size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def wrap_first(draw, text, fnt, max_w):
    """Split text into (first line fitting max_w, remainder)."""
    words = text.split()
    cur = ""
    for i, word in enumerate(words):
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            return cur, " ".join(words[i:])
    return cur, ""


def story_lines(draw, head, fnt, num_w, tag_w, col_w):
    """Headline split over at most 2 lines; line 1 leaves room for the tag."""
    first, rest = wrap_first(draw, head, fnt, col_w - num_w - tag_w - 6)
    if not rest:
        return [first]
    second, _ = wrap_first(draw, rest, fnt, col_w - num_w)
    return [first, second] if second else [first]


def story_height(draw, head, fnt, num_w, tag_w, col_w):
    return 14 * len(story_lines(draw, head, fnt, num_w, tag_w, col_w)) + 10 + 9


def draw_tag(draw, x, y, tag):
    fnt = font("DejaVuSans-Bold.ttf", 8)
    bg, fg = TAG_COLORS[tag]
    tw = draw.textlength(tag, font=fnt)
    w, h = int(tw) + 8, 11
    draw.rounded_rectangle([x, y, x + w, y + h], radius=2, fill=bg)
    draw.text((x + 4, y + 1), tag, font=fnt, fill=fg)
    return w


def photo_cover(path, tw, th):
    im = Image.open(path).convert("RGB")
    sw, sh = im.size
    scale = max(tw / sw, th / sh)
    nw, nh = int(sw * scale + 0.5), int(sh * scale + 0.5)
    im = im.resize((nw, nh), Image.LANCZOS)
    left = (nw - tw) // 2
    top = (nh - th) // 2
    return im.crop((left, top, left + tw, top + th))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    f_serif = font("DejaVuSerif-Bold.ttf", 42)
    f_serif_sm = font("DejaVuSerif-Bold.ttf", 26)
    f_bold = font("DejaVuSans-Bold.ttf", 13)
    f_head = font("DejaVuSans-Bold.ttf", 12)
    f_body = font("DejaVuSans.ttf", 10)
    f_small = font("DejaVuSans.ttf", 9)
    f_tiny = font("DejaVuSans.ttf", 8)
    f_num = font("DejaVuSans-Bold.ttf", 20)
    f_num_sm = font("DejaVuSans-Bold.ttf", 11)

    mx = 24
    cw = W - 2 * mx  # 976

    # ---- masthead ----
    y = 14
    d.text((mx, y), "THE WORLD IN ONE DAY", font=f_serif, fill=INK)
    day = "MONDAY"
    dw = d.textlength(day, font=f_serif_sm)
    d.text((W - mx - dw, y + 10), day, font=f_serif_sm, fill=RED)
    y += 56
    d.line([(mx, y), (W - mx, y)], fill=RULE, width=2)
    y += 6
    d.text((mx, y), "7 DECEMBER 2026  \u00b7  48 STORIES  \u00b7  10 REGIONS",
           font=f_bold, fill=INK)
    note = "International Civil Aviation Day"
    nw = d.textlength(note, font=f_small)
    d.text((W - mx - nw, y + 1), note, font=f_small, fill=GREY)
    y += 22
    d.line([(mx, y), (W - mx, y)], fill=RULE, width=1)

    # ---- big-number strip ----
    y += 8
    box_w = (cw - 5 * 8) // 6
    box_h = 46
    for i, (num, label) in enumerate(NUMBERS):
        x0 = mx + i * (box_w + 8)
        d.rectangle([x0, y, x0 + box_w, y + box_h], outline=GREY, width=1)
        d.text((x0 + 6, y + 3), num, font=f_num, fill=RED)
        for j, ln in enumerate(wrap(d, label, f_tiny, box_w - 12)):
            d.text((x0 + 6, y + 26 + j * 10), ln, font=f_tiny, fill=INK)
    y += box_h + 8

    # ---- region strip ----
    parts = "  \u00b7  ".join("%s %d" % (name, n) for name, n in REGIONS)
    region_line = parts + "  =  48 STORIES"
    fs = 11
    while d.textlength(region_line, font=font("DejaVuSans-Bold.ttf", fs)) > cw and fs > 8:
        fs -= 1
    d.text((mx, y), region_line, font=font("DejaVuSans-Bold.ttf", fs), fill=NAVY)
    y += 18

    # ---- UTC timeline ----
    tl = "UTC TIMELINE    " + "   \u00b7   ".join("%s  %s" % (t, s) for t, s in TIMELINE)
    fs = 10
    while d.textlength(tl, font=font("DejaVuSans-Bold.ttf", fs)) > cw and fs > 8:
        fs -= 1
    d.rectangle([mx, y, W - mx, y + 16], fill=LIGHT)
    d.text((mx + 6, y + 3), tl, font=font("DejaVuSans-Bold.ttf", fs), fill=INK)
    y += 24

    # ---- photos ----
    ph_w = (cw - 2 * 12) // 3
    ph_h = 88
    cap_y = y + ph_h + 4
    for i, (fname, caption) in enumerate(PHOTOS):
        x0 = mx + i * (ph_w + 12)
        im = photo_cover(os.path.join(BASE, "assets", fname), ph_w, ph_h)
        img.paste(im, (x0, y))
        d.rectangle([x0, y, x0 + ph_w - 1, y + ph_h - 1], outline=GREY, width=1)
        lines = wrap(d, caption, f_tiny, ph_w)[:2]
        for j, ln in enumerate(lines):
            d.text((x0, cap_y + j * 10), ln, font=f_tiny, fill=GREY)
    y = cap_y + 22

    # ---- story grid, 3 columns x 16 ----
    col_w = (cw - 2 * 20) // 3
    col_x = [mx, mx + col_w + 20, mx + 2 * (col_w + 20)]
    grid_top = y
    grid_bottom = grid_top
    for ci in range(3):
        cy = grid_top
        for n, head, region, tag, src in STORIES[ci * 16:(ci + 1) * 16]:
            x0 = col_x[ci]
            num_txt = "%d. " % n
            nw_ = d.textlength(num_txt, font=f_head)
            tag_w = d.textlength(tag, font=font("DejaVuSans-Bold.ttf", 8)) + 8
            lines = story_lines(d, head, f_head, nw_, tag_w, col_w)
            d.text((x0, cy), num_txt, font=f_head, fill=RED)
            d.text((x0 + nw_, cy), lines[0], font=f_head, fill=INK)
            draw_tag(d, x0 + col_w - tag_w, cy + 1, tag)
            ly = cy + 14
            if len(lines) > 1:
                d.text((x0 + nw_, ly), lines[1], font=f_head, fill=INK)
                ly += 14
            d.text((x0 + nw_, ly), region, font=f_small, fill=GREY)
            cy = ly + 8
        grid_bottom = max(grid_bottom, cy)
    y = grid_bottom + 2

    # ---- DATE CHECK box ----
    d.rectangle([mx, y, W - mx, y + 64], outline=RED, width=2)
    d.text((mx + 8, y + 4), "DATE CHECK", font=f_bold, fill=RED)
    half = (cw - 32) // 2
    left_lines = wrap(d, DATE_CHECK_LEFT, f_small, half)
    right_lines = wrap(d, DATE_CHECK_RIGHT, f_small, half)
    for j, ln in enumerate(left_lines[:4]):
        d.text((mx + 8, y + 20 + j * 10), ln, font=f_small, fill=INK)
    for j, ln in enumerate(right_lines[:4]):
        d.text((mx + 16 + half, y + 20 + j * 10), ln, font=f_small, fill=INK)
    y += 70

    # ---- WEEKEND strip ----
    d.text((mx, y), "WEEKEND \u2014 background, not Monday", font=f_bold, fill=RED)
    y += 16
    wy = y
    for i, (when, text) in enumerate(WEEKEND):
        col = i % 2
        row = i // 2
        x0 = mx + col * (half + 16)
        yy = wy + row * 20
        d.text((x0, yy), when, font=font("DejaVuSans-Bold.ttf", 9), fill=RED)
        tw = d.textlength(when, font=font("DejaVuSans-Bold.ttf", 9))
        lines = wrap(d, text, f_small, half - tw - 8)
        d.text((x0 + tw + 6, yy), lines[0], font=f_small, fill=INK)
        if len(lines) > 1:
            d.text((x0 + tw + 6, yy + 10), lines[1], font=f_small, fill=INK)
    y = wy + 3 * 20 + 6

    # ---- footer: legend + sources ----
    d.line([(mx, y), (W - mx, y)], fill=RULE, width=1)
    y += 5
    legend = ("STATUS:  CONFIRMED two or more primary reports   \u00b7   OFFICIAL government or agency "
              "statement   \u00b7   REPORTED single-source news report   \u00b7   CLAIM one side's claim, unverified")
    for j, ln in enumerate(wrap(d, legend, f_tiny, cw)):
        d.text((mx, y + j * 10), ln, font=f_tiny, fill=INK)
    y += 10 * len(wrap(d, legend, f_tiny, cw)) + 2
    srcs = ("Sources: Reuters, BBC, TBS News, UN News, Jagran Josh, Asia Today, Finnhub, Deribit, "
            "Polymarket, TradingView, sumi.news. Photos: Wikimedia Commons (CC BY-SA). "
            "Photos are file photos, not from 7 Dec; see captions.")
    for j, ln in enumerate(wrap(d, srcs, f_tiny, cw)):
        d.text((mx, y + j * 10), ln, font=f_tiny, fill=GREY)
    y += 10 * len(wrap(d, srcs, f_tiny, cw)) + 4
    d.text((mx, y), "THE WORLD IN ONE DAY  \u00b7  MONDAY 7 DECEMBER 2026",
           font=f_bold, fill=INK)
    print("final y:", y, "canvas:", H)

    os.makedirs(OUTDIR, exist_ok=True)
    out = os.path.join(OUTDIR, "entry.png")
    img.save(out, optimize=True)
    data = open(out, "rb").read()
    print("wrote", out, len(data), "bytes, sha256",
          hashlib.sha256(data).hexdigest())


if __name__ == "__main__":
    main()
