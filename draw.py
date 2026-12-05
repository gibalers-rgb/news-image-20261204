#!/usr/bin/env python3
"""Draw the news-image-20261204 front page (1024x1024 PNG) with PIL.

My own drawing code (revised from a Gemini layout draft): warm newsprint,
serif masthead, one lead story + four panels + a dark briefs ticker.
Deterministic: same input always produces the same PNG bytes.
Run:  python3 draw.py  ->  writes entry.png next to this file.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
M = 24  # outer margin
PAPER = (246, 241, 231)
INK = (20, 20, 20)
INK2 = (58, 58, 58)
RED = (158, 27, 27)
PANEL = (239, 233, 220)
DARK = (20, 20, 20)
CREAM = (246, 241, 231)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
    lines = []
    for para in text.split("\n"):
        words, cur = para.split(), ""
        for w in words:
            trial = (cur + " " + w).strip()
            if draw.textlength(trial, font=fnt) <= max_w:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
    return lines


def text_block(draw, x, y, lines, fnt, fill, leading):
    for i, line in enumerate(lines):
        draw.text((x, y + i * leading), line, font=fnt, fill=fill)
    return y + len(lines) * leading


def centered(draw, cx, y, text, fnt, fill):
    w = draw.textlength(text, font=fnt)
    draw.text((cx - w / 2, y), text, font=fnt, fill=fill)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---------- Masthead ----------
d.line([(M, M), (1000, M)], fill=INK, width=3)
d.line([(M, M + 5), (1000, M + 5)], fill=INK, width=1)
centered(d, 512, 38, "THE WORLD TODAY", font(SERIF_B, 52), INK)
d.line([(M, 104), (1000, 104)], fill=INK, width=2)
d.text((32, 114), "VOL. I \u00b7 NO. 338", font=font(SANS_B, 14), fill=INK2)
centered(d, 512, 112, "FRIDAY 4 DECEMBER 2026", font(SERIF_B, 18), INK)
d.text((1000 - d.textlength("GLOBAL EDITION", font=font(SANS_B, 14)), 114),
       "GLOBAL EDITION", font=font(SANS_B, 14), fill=INK2)
d.line([(M, 142), (1000, 142)], fill=INK, width=2)

# ---------- Lead story ----------
d.rectangle([M, 160, M + 340, 184], fill=RED)
d.text((M + 10, 166), "LEAD \u00b7 WASHINGTON \u00b7 TECH & SECURITY",
       font=font(SANS_B, 13), fill=CREAM)
lead_head = ["DOJ SUBPOENAS NVIDIA OVER",
             "ALLEGED CHINA CHIP SMUGGLING"]
text_block(d, M, 192, lead_head, font(SERIF_B, 40), INK, 48)

# Lead deck (left column)
deck = ("Senate grills CEO Jensen Huang; senators say he endangered "
        "US national security.")
text_block(d, M, 304, wrap(d, deck, font(SERIF, 21), 620),
           font(SERIF, 21), INK, 28)
points = ["\u2022 US Justice Department issues subpoena in alleged AI chip smuggling probe",
          "\u2022 Senate Banking panel confronts Huang over national security risks"]
text_block(d, M, 380, points, font(SANS, 16), INK2, 24)

# Lead graphic (right column): chip + subpoena document emblem
gx, gy, gw, gh = 664, 302, 336, 166
d.rectangle([gx, gy, gx + gw, gy + gh], outline=INK, width=1, fill=PANEL)
# silicon die
cx0, cy0 = gx + 30, gy + 18
d.rectangle([cx0, cy0, cx0 + 96, cy0 + 96], outline=INK, width=3, fill=(255, 255, 255))
d.rectangle([cx0 + 28, cy0 + 28, cx0 + 68, cy0 + 68], outline=RED, width=3)
for i in range(4):
    x = cx0 + 14 + i * 24
    d.line([(x, cy0 - 10), (x, cy0)], fill=INK, width=3)
    d.line([(x, cy0 + 96), (x, cy0 + 106)], fill=INK, width=3)
    y = cy0 + 14 + i * 24
    d.line([(cx0 - 10, y), (cx0, y)], fill=INK, width=3)
    d.line([(cx0 + 96, y), (cx0 + 106, y)], fill=INK, width=3)
# subpoena document
dx0, dy0 = gx + 168, gy + 22
d.rectangle([dx0, dy0, dx0 + 130, dy0 + 92], outline=INK, width=2, fill=(255, 255, 255))
for i, lw in enumerate((96, 96, 70)):
    d.line([(dx0 + 14, dy0 + 18 + i * 16), (dx0 + 14 + lw, dy0 + 18 + i * 16)],
           fill=INK2, width=3)
d.ellipse([dx0 + 92, dy0 + 66, dx0 + 120, dy0 + 94], outline=RED, width=3)
d.text((dx0 + 14, dy0 + 66), "SUBPOENA", font=font(SANS_B, 11), fill=RED)
# dashed export arrow under the chip
for i in range(6):
    x = gx + 30 + i * 22
    d.line([(x, gy + 138), (x + 12, gy + 138)], fill=RED, width=3)
d.polygon([(gx + 168, gy + 132), (gx + 168, gy + 144), (gx + 182, gy + 138)],
          fill=RED)
centered(d, gx + gw / 2, gy + 146, "DOJ subpoena & Senate hearing \u00b7 4 Dec",
         font(SANS, 12), INK2)

d.line([(M, 480), (1000, 480)], fill=INK, width=2)

# ---------- Four secondary panels (2x2) ----------
panels = [
    # (x, y, kicker, headline, deck, tag)
    (M, 492, "DIPLOMACY \u00b7 SUDAN",
     ["UAE QUITS SUDAN PEACE \u2018QUAD\u2019", "WITH IMMEDIATE EFFECT"],
     "UAE says its immediate unconditional ceasefire vision lacked "
     "consensus; Sudan\u2019s government welcomes the exit.",
     "IMMEDIATE EXIT \u00b7 CEASEFIRE TALKS STALL"),
    (524, 492, "HUMANITARIAN \u00b7 CLIMATE",
     ["UN SEEKS $2.8BN AS FAMINE", "THREATENS HORN OF AFRICA"],
     "UN appeals for $2.8bn and warns the strongest El Ni\u00f1o on "
     "record is set to peak in December\u2013January.",
     "$2.8B APPEAL \u00b7 RECORD EL NI\u00d1O PEAK DEC\u2013JAN"),
    (M, 718, "NEW DELHI \u00b7 PARLIAMENT",
     ["INDIA PASSES 3 BILLS ON", "WOMEN\u2019S QUOTA, DELIMITATION"],
     "Parliament passes three bills linked to women\u2019s reservation "
     "and delimitation; Rajya Sabha adjourns sine die.",
     "THREE BILLS PASSED \u00b7 RAJYA SABHA ADJOURNS SINE DIE"),
    (524, 718, "MIDDLE EAST \u00b7 WEATHER",
     ["GAZA WINTER STORM KILLS", "CHILD, HITS 5,000 SHELTERS"],
     "Winter storm kills a five-year-old child and damages shelters "
     "of about 5,000 displaced families.",
     "1 CHILD KILLED \u00b7 ~5,000 DISPLACED FAMILY SHELTERS HIT"),
]
for (px, py, kicker, head, deck, tag) in panels:
    d.text((px + 12, py + 12), kicker, font=font(SANS_B, 13), fill=RED)
    text_block(d, px + 12, py + 34, head, font(SERIF_B, 24), INK, 30)
    text_block(d, px + 12, py + 106, wrap(d, deck, font(SERIF, 16), 452),
               font(SERIF, 16), INK, 24)
    d.text((px + 12, py + 182), tag, font=font(SANS_B, 12), fill=INK2)
d.line([(512, 492), (512, 928)], fill=INK, width=1)
d.line([(M, 710), (1000, 710)], fill=INK, width=1)

# ---------- Footer ticker ----------
d.rectangle([M, 940, 1000, 1000], fill=DARK)
d.rectangle([M, 940, M + 124, 1000], fill=RED)
centered(d, M + 62, 962, "WORLD", font(SANS_B, 14), CREAM)
centered(d, M + 62, 980, "BRIEFS", font(SANS_B, 14), CREAM)
ticker = ["\u2022 TURKEY: M5.5 quake hits \u00c7orum province   "
          "\u2022 CHESS: D Gukesh draws Game 7 in Geneva",
          "\u2022 US: Fort Hood shooter execution set for 5 December"]
text_block(d, 160, 948, ticker, font(SANS, 15), CREAM, 21)

img.save("entry.png", format="PNG", optimize=True)
print("saved entry.png", img.size)
