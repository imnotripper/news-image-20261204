#!/usr/bin/env python3
"""Render the news-image-20261204 front page (local build tool, Pillow).

Reads the 46 dated 4-December stories from STORIES.md (verbatim facts,
shortened only to fit the column width), draws a 1024x1024 front page —
masthead THE WORLD, lead KIM IN BEIJING, eight regional panels — and
writes entry.png next to this file.
Deterministic: fixed layout, fixed strings, no network, no timestamps,
no randomness; two runs write byte-identical files.

The submitted program is main.py, which copies entry.png to /output;
this renderer is kept in the repo so the image's provenance is visible.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (17, 17, 17)
RED = (163, 18, 18)
GREY = (90, 86, 78)

SERIF_B = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf"
SANS = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def fit(draw, text, fnt, max_w):
    """Truncate text with an ellipsis until it fits max_w pixels."""
    if draw.textlength(text, font=fnt) <= max_w:
        return text
    ell = "..."
    while text and draw.textlength(text + ell, font=fnt) > max_w:
        text = text[:-1]
    return text + ell


# Panels: 44 stories + 2 leads = 46 dated 4-December stories, 10 regions.
# Story wording follows STORIES.md (same facts, shortened to fit).
PANELS = [
    ("ASIA-PACIFIC", [
        "New Asia Forum opens in Bali; $30B investment target",
        "Japan-Philippines-Australia deepen defence ties; China objects",
        "Japan FM to meet Pacific Islands Forum ministers in Suva",
        "WCPFC reviews tighter controls on drifting fish devices",
        "Toa Samoa leapfrog England in rugby league rankings",
        "Bus crash in Myanmar kills at least 24",
        "Indonesia: psychologists say bullying is systemic",
        "Indonesia KPK marks World Anti-Corruption Day in five provinces",
    ]),
    ("SOUTH ASIA", [
        "India Parliament passes women's reservation + delimitation bills",
        "ADB approves $350M education package for Bangladesh",
        "Nepal launches Kathmandu Valley Vision 2040",
        "Nepal flood death toll jumps to 5,366",
        "Gukesh draws game 7, World Chess Championship, Geneva",
    ]),
    ("EUROPE", [
        "German EV market booms; pure EVs overtake hybrids",
        "UK: new asylum rules could cost taxpayers ~\u00a31bn over 10 years",
        "Norway ruling party moves to axe Nobel Peace Prize chief",
        "EU27 agree to tighten visa policy towards Russia",
        "Russia summons French, British ambassadors over fake transcript",
        "M5.5 earthquake strikes \u00c7orum province, Turkey",
        "Torino FC celebrates 120 years with Italy-South America video",
    ]),
    ("MIDDLE EAST", [
        "UAE withdraws from Quad on Sudan over peace differences",
        "Israeli MPs enter talks with Eisenkot after Bennett veto attempt",
        "Israeli settlers set fire to churches in occupied West Bank",
        "Israel approves limited stabilisation force deployment to Gaza",
        "UN: Israel likely committed crimes against humanity in Lebanon",
        "Renewed war in Yemen triggers record hunger, displacement",
    ]),
    ("NORTH AMERICA", [
        "US deploys 600 soldiers to Latin America in anti-cartel campaign",
        "US boat strikes: 249 killed since Sep 2025; families sue",
        "Hegseth announces US-Venezuela military partnership from Caracas",
        "US House passes bill to compel release of more Epstein records",
        "M6.8 earthquake rattles southern Mexico, felt in capital",
        "El Ni\u00f1o-fuelled storm floods streets in northern Mexico and California",
        "Qu\u00e9bec solidaire: eviction bill, moratorium extension planned",
    ]),
    ("AFRICA", [
        "UN seeks $2.8B to address hunger in Horn of Africa",
        "Migrant boat capsizes off Mauritania coast",
        "Kenyan High Court approves case against IEBC chairperson",
        "Africa-Turkey summit in Tripoli faces uncertainty",
    ]),
    ("SOUTH AMERICA", [
        "Brazil GDP shrinks for first time in five years",
        "Ecuador electoral board reviews 397 ballots in Guayaquil race",
        "Journalist Tom\u00e1s Beltr\u00e1n murdered in Ecuador; IACHR condemns",
        "El Salvador puts 500+ suspected Barrio 18 members on trial",
    ]),
    ("EAST ASIA \u00b7 SCIENCE \u00b7 CLIMATE", [
        "AI-assisted proof of Riemann Hypothesis; Clay weighs $1M prize",
        "South Korea launches EV plan: 2M units by 2030",
        "Strongest El Ni\u00f1o ever recorded set to peak Dec-Jan: UN",
    ]),
]

LEAD_STANDFIRST = (
    "Kim Jong Un to make a state visit to China \u2014 his first, "
    "arriving in Beijing by armoured train."
)
SECOND_LEAD = (
    "M7.5 QUAKE OFF ALASKA \u2014 TSUNAMI WARNING ISSUED  \u00b7  "
    "M6.8 QUAKE SHAKES SOUTHERN MEXICO"
)


def draw_panel(draw, x, y, w, title, stories):
    f_head = font(SANS_B, 15)
    f_body = font(SANS, 14)
    draw.text((x, y), title, font=f_head, fill=RED)
    draw.line([(x, y + 22), (x + w, y + 22)], fill=INK, width=1)
    yy = y + 28
    for s in stories:
        line = fit(draw, "\u2022  " + s, f_body, w - 4)
        draw.text((x, yy), line, font=f_body, fill=INK)
        yy += 18
    return yy


def main():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)

    # Masthead
    f_mast = font(SERIF_B, 74)
    mast = "THE WORLD"
    mw = draw.textlength(mast, font=f_mast)
    draw.text(((W - mw) / 2, 14), mast, font=f_mast, fill=INK)
    f_date = font(SANS_B, 19)
    date = "FRIDAY 4 DECEMBER 2026"
    dw = draw.textlength(date, font=f_date)
    draw.text(((W - dw) / 2, 100), date, font=f_date, fill=RED)
    draw.line([(28, 128), (W - 28, 128)], fill=INK, width=3)
    draw.line([(28, 133), (W - 28, 133)], fill=INK, width=1)

    # Lead block
    f_kick = font(SANS_B, 17)
    draw.text((28, 146), "STATE VISIT", font=f_kick, fill=RED)
    f_head = font(SERIF_B, 58)
    draw.text((28, 168), "KIM IN BEIJING", font=f_head, fill=INK)
    f_stand = font(SERIF, 19)
    # Word-wrap the standfirst over two lines instead of truncating it.
    words = LEAD_STANDFIRST.split(" ")
    lines, cur = [], ""
    for wd in words:
        trial = (cur + " " + wd).strip()
        if draw.textlength(trial, font=f_stand) <= W - 56:
            cur = trial
        else:
            lines.append(cur)
            cur = wd
    lines.append(cur)
    yy = 238
    for ln in lines[:2]:
        draw.text((28, yy), ln, font=f_stand, fill=INK)
        yy += 24
    f_second = font(SANS_B, 16)
    draw.text((28, 290), fit(draw, SECOND_LEAD, f_second, W - 56),
              font=f_second, fill=INK)
    draw.line([(28, 314), (W - 28, 314)], fill=INK, width=2)

    # Regional grid: 2 columns x 4 rows, row height = tallest panel
    col_w = 476
    xs = [28, 28 + col_w + 16]
    rows = [(0, 1), (2, 3), (4, 5), (6, 7)]
    y = 326
    for left_i, right_i in rows:
        row_h = 0
        for i in (left_i, right_i):
            _, stories = PANELS[i]
            row_h = max(row_h, 28 + len(stories) * 18 + 6)
        for col, i in enumerate((left_i, right_i)):
            title, stories = PANELS[i]
            draw_panel(draw, xs[col], y, col_w, title, stories)
        y += row_h + 12

    # Footer
    draw.line([(28, y + 2), (W - 28, y + 2)], fill=INK, width=2)
    f_foot = font(SANS_B, 15)
    foot = "THE WORLD  \u00b7  FRIDAY 4 DECEMBER 2026  \u00b7  46 STORIES FROM 10 REGIONS"
    fw = draw.textlength(foot, font=f_foot)
    draw.text(((W - fw) / 2, y + 12), foot, font=f_foot, fill=GREY)

    img.save("entry.png", format="PNG")
    print(f"wrote entry.png ({img.size[0]}x{img.size[1]})")


if __name__ == "__main__":
    main()
