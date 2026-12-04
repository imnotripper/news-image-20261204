#!/usr/bin/env python3
"""Render the 4 December 2026 front page: THE WORLD, 1024x1024.

Deterministic Pillow broadsheet. Fixed layout, fixed strings, no network,
no timestamps, no randomness -- the same input always yields the same PNG.
Run: python3 render.py  (writes entry.png next to this file)
"""

import hashlib
import os
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
MARGIN = 30
INK = (17, 17, 17)
PAPER = (251, 250, 245)
RED = (163, 22, 33)
GREY = (90, 88, 82)
RULE = (40, 40, 40)

FONT_DIR = "/usr/share/fonts/truetype/noto"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF_B = lambda s: font("NotoSerif-Bold.ttf", s)       # noqa: E731
SERIF_R = lambda s: font("NotoSerif-Regular.ttf", s)    # noqa: E731
SANS_B = lambda s: font("NotoSans-Bold.ttf", s)         # noqa: E731
SANS_R = lambda s: font("NotoSans-Regular.ttf", s)      # noqa: E731


MASTHEAD = "THE WORLD"
DATELINE = "FRIDAY 4 DECEMBER 2026"

LEAD_HEADLINE = "KIM IN BEIJING"
LEAD_STANDFIRST = (
    "Kim Jong Un wraps up his first state visit to China: a red-carpet welcome "
    "in Beijing, talks and tea with Xi Jinping, then a tour of Tianjin before "
    "his armoured train carried him home."
)

QUAKE_KICKER = "EARTHQUAKES"
QUAKE_HEADLINE = "M7.5 OFF ALASKA, M6.8 IN MEXICO"
QUAKE_STANDFIRST = (
    "A magnitude 7.5 quake off Alaska's Aleutian Islands set off a tsunami "
    "warning, later lifted with no destructive waves; a magnitude 6.8 quake "
    "shook southern Mexico, and aftershocks kept rattling Alaska."
)

# 8 regional panels, 4 stories each -- 32 panel stories + 3 lead stories = 35.
PANELS = [
    ("EAST ASIA", [
        "Kim Jong Un ends his first state visit to China after talks, tea "
        "and a banquet with Xi Jinping in Beijing.",
        "South Korea's parliament passes a record defence budget of 72.66 "
        "trillion won, up 7.3% on last year.",
        "DeepSeek sets out a new release policy for its AI models, Reuters "
        "reports from Beijing.",
        "Trump and Xi are set to meet at the G20 in Miami on 14-15 December "
        "as a trade truce nears expiry.",
    ]),
    ("SOUTH ASIA", [
        "India's parliament passes bills paving the way for women's "
        "reservation and new constituency boundaries.",
        "India releases the provisional answer key for the CAT 2026 "
        "entrance exam.",
        "The Asian Development Bank approves a $350m package for education "
        "in Bangladesh.",
        "Nepal unveils Kathmandu Valley Vision 2040, a plan for a cleaner, "
        "safer capital region.",
    ]),
    ("EUROPE", [
        "A Russian strike hits a Kyiv shopping mall, killing four on the "
        "third straight day of attacks on the capital.",
        "Germany summons Russia's ambassador after a drone strike damages "
        "its Kyiv embassy, and pledges more IRIS-T missiles.",
        "Serbia's ruling party will boycott the 27 December presidential "
        "vote, leaving the Student List favourite.",
        "EU states agree a smaller migration pool for 2027: 30,000 "
        "relocations or \u20ac600m.",
    ]),
    ("MIDDLE EAST", [
        "Iran vows to break a US naval blockade on its oil exports as the "
        "Hormuz standoff deepens.",
        "Saudi defences intercept a Houthi cruise missile aimed at Riyadh; "
        "falling debris injures four.",
        "Israel approves a pilot Gaza stabilisation force, with Moroccan "
        "and Ugandan troops expected.",
        "Netanyahu's coalition wobbles as six MPs leave Bennett's party "
        "for talks with Eisenkot.",
    ]),
    ("AFRICA", [
        "A drone strike hits a humanitarian guesthouse in Nyala, Sudan, "
        "housing UN and aid workers.",
        "The UAE quits the Quad group working on Sudan, citing differences "
        "over how to reach peace.",
        "Rebels seize Luvungi in eastern DR Congo and push toward Uvira "
        "as residents flee to Burundi.",
        "The UN appeals for $2.8bn to fight hunger and famine risk across "
        "the Horn of Africa.",
    ]),
    ("AMERICAS", [
        "Venezuela's exiled opposition leader Edmundo Gonz\u00e1lez returns "
        "home after two years in Spain.",
        "Nvidia chief Jensen Huang tells a US Senate panel that computers "
        "with its chips are being smuggled to China.",
        "Democrats' midterm win sets up budget fights and shutdown risks "
        "in Washington, analysts warn.",
        "The Senate Banking panel authorises a subpoena for Commerce "
        "Secretary Lutnick.",
    ]),
    ("SCIENCE & TECHNOLOGY", [
        "Europe's Gaia telescope produces its most detailed map yet of "
        "the Milky Way.",
        "OpenAI, Anthropic, Google, Microsoft, Apple and Cloudflare urge "
        "faster upgrades to post-quantum encryption.",
        "Cloudflare says it will move all its products and systems to "
        "post-quantum cryptography by 2027.",
        "A report links Nvidia chips to Iran via a Chinese satellite firm "
        "that trained an imagery AI on A800 chips.",
    ]),
    ("SPORT & MARKETS", [
        "Newcastle beat Manchester United 2-1 as Harvey Barnes scores "
        "twice; United's relegation fears grow.",
        "Barcelona beat Atl\u00e9tico Madrid 2-1 to stay six points clear "
        "at the top of La Liga.",
        "World champion Gukesh draws game seven of the chess title match "
        "against Sindarov in Geneva.",
        "Oil slides about $2 a barrel as rising stocks and record US "
        "output outweigh Gulf tensions.",
    ]),
]

REGIONS = [
    "East Asia", "South Asia", "Europe", "Middle East", "Africa",
    "North America", "Latin America", "Pacific",
    "Science & Technology", "Sport & Markets",
]


def wrap(draw, text, fnt, max_width):
    """Greedy word wrap. Never truncates: every word lands on some line."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = w if not cur else cur + " " + w
        if draw.textlength(trial, font=fnt) <= max_width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_rule(draw, y, x0=None, x1=None, width=1, color=RULE):
    draw.line([(x0 if x0 is not None else MARGIN, y),
               (x1 if x1 is not None else W - MARGIN, y)],
              fill=color, width=width)


def draw_centred(draw, y, text, fnt, color=INK):
    draw.text((W // 2, y), text, font=fnt, fill=color, anchor="ma")


def draw_panel(draw, x, y, w, h, title, stories):
    draw.rectangle([x, y, x + w, y + h], outline=RULE, width=1)
    draw.text((x + 10, y + 6), title, font=SANS_B(13), fill=RED)
    draw.line([(x + 10, y + 24), (x + w - 10, y + 24)], fill=RED, width=2)
    story_font = SANS_R(11)
    text_w = w - 26
    cy = y + 31
    for story in stories:
        lines = wrap(draw, story, story_font, text_w)
        assert len(lines) <= 2, f"story wraps to {len(lines)} lines: {story!r}"
        draw.text((x + 10, cy), "\u2022", font=SANS_B(11), fill=RED)
        for i, line in enumerate(lines):
            draw.text((x + 22, cy + i * 12), line,
                      font=story_font, fill=INK)
        cy += len(lines) * 12 + 4
    assert cy <= y + h - 4, f"panel {title} overflows by {cy - (y + h - 4)}px"


def render():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)

    # Masthead.
    draw_centred(draw, 14, MASTHEAD, SERIF_B(70))
    draw_rule(draw, 96, width=2)

    # Dateline (first appearance).
    draw_centred(draw, 104, DATELINE, SANS_B(19))
    draw_rule(draw, 130, width=1)

    # Lead headline + standfirst.
    draw_centred(draw, 138, LEAD_HEADLINE, SERIF_B(52))
    lead_lines = wrap(draw, LEAD_STANDFIRST, SERIF_R(17), 880)
    ly = 204
    for line in lead_lines:
        draw_centred(draw, ly, line, SERIF_R(17))
        ly += 21

    # Second lead: quakes.
    draw_centred(draw, 254, QUAKE_KICKER, SANS_B(13), color=RED)
    draw_centred(draw, 272, QUAKE_HEADLINE, SERIF_B(26))
    q_lines = wrap(draw, QUAKE_STANDFIRST, SANS_R(13), 880)
    qy = 302
    for line in q_lines:
        draw_centred(draw, qy, line, SANS_R(13))
        qy += 17

    draw_rule(draw, 342, width=2)
    draw_rule(draw, 346, width=1)

    # Eight regional panels: 2 columns x 4 rows.
    panel_w = (W - 2 * MARGIN - 20) // 2
    panel_h = 145
    px0, py0 = MARGIN, 354
    for i, (title, stories) in enumerate(PANELS):
        col, row = i % 2, i // 2
        x = px0 + col * (panel_w + 20)
        y = py0 + row * (panel_h + 8)
        draw_panel(draw, x, y, panel_w, panel_h, title, stories)

    # Footer: dateline (second appearance) + story/region counts.
    total_stories = 3 + sum(len(s) for _, s in PANELS)
    footer_y = 968
    draw_rule(draw, footer_y, width=2)
    draw_centred(draw, footer_y + 10,
                 f"{total_stories} STORIES FROM {len(REGIONS)} REGIONS",
                 SANS_B(14))
    draw_centred(draw, footer_y + 32,
                 DATELINE + "  \u00b7  THE WORLD",
                 SANS_R(11), color=GREY)

    img.save(OUT, format="PNG")
    return total_stories


def main():
    total = render()
    data = open(OUT, "rb").read()
    assert Image.open(OUT).size == (W, H)
    print(f"wrote {OUT}  {len(data)} bytes  "
          f"sha256={hashlib.sha256(data).hexdigest()}")
    print(f"stories={total} regions={len(REGIONS)} panels={len(PANELS)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
