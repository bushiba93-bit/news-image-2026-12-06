#!/usr/bin/env python3
"""Draw a 1024x1024 infographic summarising world news for 6 December 2026.

Deterministic: fixed fonts, fixed layout, no randomness, no network,
no current time. Running this script twice produces byte-identical PNGs.
"""
import textwrap

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
SANS = FONT_DIR + "DejaVuSans.ttf"
SANS_BOLD = FONT_DIR + "DejaVuSans-Bold.ttf"

# Palette: dark navy page, amber accent, white headlines, pale body text.
BG = (13, 27, 46)
CARD = (24, 42, 66)
CARD_EDGE = (52, 84, 120)
ACCENT = (245, 176, 65)
HEADLINE = (255, 255, 255)
BODY = (205, 218, 232)
MUTED = (148, 168, 190)
RULE = (245, 176, 65)

NEWS = [
    ("01", "FORT HOOD EXECUTION",
     "Former US Army Maj. Nidal Hasan, who killed 13 in the 2009 Fort "
     "Hood shooting, was executed by firing squad at Fort Hood, Texas."),
    ("02", "CHINA TUNNEL FIRE KILLS 26",
     "A truck caught fire inside the Jikeng tunnel on the "
     "Shenyang-Haikou expressway in Fujian province; 26 people died."),
    ("03", "PAKISTAN MINE ATTACK",
     "Militants stormed the Reko Diq copper-gold mine in Balochistan; "
     "eight killed, including Australian and South African nationals; "
     "hostages taken; rescue under way."),
    ("04", "US F-16 DOWN NEAR HORMUZ",
     "A US Air Force F-16 went down near the Strait of Hormuz; the "
     "pilot was rescued. Tensions with Iran remain high."),
    ("05", "WALTZ TO BE PRESS SECRETARY",
     "President Trump picked UN Ambassador Mike Waltz as White House "
     "press secretary, starting 1 January 2027."),
    ("06", "600,000 RUSSIAN TROOPS KILLED",
     "Britain's spy chief said more than 600,000 Russian troops have "
     "been killed in the war in Ukraine."),
]

FOOTER = ("UN chief says the Strait of Hormuz could reopen if the US "
          "respects Iran's nuclear rights.  |  Reuters reported China "
          "tested satellite-based missile interception.")


def wrap(draw, text, font, max_width):
    """Greedy word wrap using the font's real metrics."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=font) <= max_width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    f_title = ImageFont.truetype(SANS_BOLD, 78)
    f_date = ImageFont.truetype(SANS_BOLD, 30)
    f_num = ImageFont.truetype(SANS_BOLD, 26)
    f_head = ImageFont.truetype(SANS_BOLD, 27)
    f_body = ImageFont.truetype(SANS, 19)
    f_foot = ImageFont.truetype(SANS, 19)

    # ---- header ----
    d.text((48, 34), "WORLD NEWS", font=f_title, fill=HEADLINE)
    d.text((50, 118), "Sunday 6 December 2026", font=f_date, fill=ACCENT)
    d.line([(48, 168), (976, 168)], fill=RULE, width=4)

    # ---- news grid: 2 columns x 3 rows ----
    margin, gap_x, gap_y = 48, 24, 20
    card_w = (W - 2 * margin - gap_x) // 2
    card_h = 228
    top = 192
    for i, (num, head, body) in enumerate(NEWS):
        col, row = i % 2, i // 2
        x = margin + col * (card_w + gap_x)
        y = top + row * (card_h + gap_y)

        d.rounded_rectangle([x, y, x + card_w, y + card_h], radius=14,
                            fill=CARD, outline=CARD_EDGE, width=2)
        # accent bar on the left edge
        d.rounded_rectangle([x, y, x + 10, y + card_h], radius=5, fill=ACCENT)

        # number badge
        cx, cy = x + 44, y + 40
        d.ellipse([cx - 22, cy - 22, cx + 22, cy + 22], fill=ACCENT)
        tw = d.textlength(num, font=f_num)
        d.text((cx - tw / 2, cy - 15), num, font=f_num, fill=BG)

        # headline (up to 2 lines)
        hx = x + 82
        hlines = wrap(d, head, f_head, card_w - 82 - 20)
        hy = y + 18
        for line in hlines[:2]:
            d.text((hx, hy), line, font=f_head, fill=HEADLINE)
            hy += 34

        # body text
        blines = wrap(d, body, f_body, card_w - 40)
        by = y + 92
        for line in blines[:4]:
            d.text((x + 22, by), line, font=f_body, fill=BODY)
            by += 28

    # ---- footer strip ----
    fy = 936
    d.line([(48, fy), (976, fy)], fill=CARD_EDGE, width=2)
    flines = wrap(d, FOOTER, f_foot, W - 2 * margin)
    fyy = fy + 16
    for line in flines[:2]:
        d.text((48, fyy), line, font=f_foot, fill=MUTED)
        fyy += 26

    img.save(OUT, format="PNG", optimize=True)


if __name__ == "__main__":
    main()
