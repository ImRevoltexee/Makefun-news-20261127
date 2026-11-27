#!/usr/bin/env python3
"""Generate entry.png: a deterministic newspaper-style world-news infographic
for Friday, 27 November 2026 (make.fun news-image-20261127).

All text is drawn with code (Pillow + DejaVu fonts). Running this script
twice produces byte-identical output.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
BG = (247, 243, 234)
INK = (20, 20, 20)
MUTED = (90, 86, 78)
RED = (176, 42, 42)
NAVY = (29, 58, 95)
CARD = (255, 253, 248)
LINE = (200, 192, 175)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_icon(d, kind, x, y, s, color):
    """Simple geometric icons inside an s x s box at (x, y)."""
    cx, cy = x + s // 2, y + s // 2
    if kind == "ballot":  # ballot box with check
        d.rectangle([x + 8, y + 22, x + s - 8, y + s - 8], outline=color, width=4)
        d.line([x + 8, y + 30, x + s - 8, y + 30], fill=color, width=4)
        d.line([cx - 10, cy + 6, cx - 2, cy + 14], fill=color, width=5)
        d.line([cx - 2, cy + 14, cx + 12, cy - 4], fill=color, width=5)
    elif kind == "boat":  # boat on waves
        d.polygon([(x + 10, cy + 4), (x + s - 10, cy + 4), (x + s - 18, cy + 16), (x + 18, cy + 16)], fill=color)
        d.line([cx, y + 10, cx, cy + 4], fill=color, width=4)
        d.polygon([(cx, y + 10), (cx, cy), (cx + 14, cy)], fill=color)
        for i in range(3):
            d.arc([x + 8 + i * 16, cy + 18, x + 24 + i * 16, cy + 28], 0, 180, fill=color, width=3)
    elif kind == "flame":  # gas flame
        d.polygon([(cx, y + 8), (cx + 14, cy + 8), (cx + 8, y + s - 8), (cx - 8, y + s - 8), (cx - 14, cy + 8)], fill=color)
        d.ellipse([cx - 5, cy + 4, cx + 5, y + s - 12], fill=BG)
    elif kind == "chart":  # rising chart
        d.line([x + 10, y + s - 10, x + 10, y + 10], fill=color, width=4)
        d.line([x + 10, y + s - 10, x + s - 8, y + s - 10], fill=color, width=4)
        d.line([x + 14, y + s - 18, cx - 4, cy + 2], fill=color, width=5)
        d.line([cx - 4, cy + 2, x + s - 14, y + 14], fill=color, width=5)
        d.polygon([(x + s - 14, y + 8), (x + s - 20, y + 20), (x + s - 8, y + 20)], fill=color)
    elif kind == "bridge":  # linked vessels / bridge over waves
        for i in range(3):
            bx = x + 8 + i * 18
            d.rectangle([bx, cy - 6, bx + 14, cy + 4], fill=color)
        d.line([x + 8, cy - 10, x + s - 8, cy - 10], fill=color, width=4)
        for i in range(3):
            d.arc([x + 8 + i * 16, cy + 10, x + 24 + i * 16, cy + 20], 0, 180, fill=color, width=3)
    elif kind == "vote":  # ballot paper into slot
        d.rectangle([cx - 12, y + 6, cx + 12, cy + 2], outline=color, width=4)
        d.line([cx - 6, y + 16, cx + 6, y + 16], fill=color, width=3)
        d.rectangle([x + 8, cy + 6, x + s - 8, y + s - 8], outline=color, width=4)
        d.line([cx - 14, cy + 6, cx + 14, cy + 6], fill=color, width=5)


STORIES = [
    ("ballot", NAVY, "NEW ZEALAND · POLITICS",
     "NZ coalition one seat short",
     "Final count Friday: the National-led bloc holds 65 of 130 seats, needing Opportunity Party support."),
    ("boat", (24, 110, 110), "KOREAS · DIPLOMACY",
     "Seoul sends six North Koreans home",
     "Six fishermen were repatriated by sea Friday; a seventh chose to stay in South Korea."),
    ("flame", (190, 110, 20), "AUSTRALIA · ENERGY",
     "Australia reserves gas for home use",
     "Parliament passed it Friday: LNG exporters set aside up to 20% for home use from 2028."),
    ("chart", RED, "JAPAN · ECONOMY",
     "Tokyo inflation hits 16-month high",
     "Core CPI rose 2.9% in November, data showed Friday, pressuring the Bank of Japan."),
    ("bridge", (90, 60, 140), "CHINA / TAIWAN · SECURITY",
     "China tests Taiwan landing tactics",
     "Images show vessels linked into an 800m floating bridge off Fujian; drill ongoing Friday."),
    ("vote", (40, 120, 60), "TAIWAN · ELECTIONS",
     "Taiwan votes Saturday amid warnings",
     "Polls span 22 districts. Officials warn of disinformation; Beijing rejects claims."),
]

ALSO = [
    "US Black Friday: holiday sales seen up 4.2% to over $1 trillion (NRF forecast).",
    "South Korea November exports seen up 96.8% on AI chips (Reuters poll).",
    "Argentina bars its central bank from funding government spending.",
]


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # Masthead
    d.rectangle([0, 0, W, 10], fill=RED)
    f_title = font(SERIF_B, 74)
    title = "THE WORLD TODAY"
    tw = d.textlength(title, font=f_title)
    d.text(((W - tw) / 2, 26), title, font=f_title, fill=INK)
    f_date = font(SANS_B, 30)
    date = "Friday, 27 November 2026"
    dw = d.textlength(date, font=f_date)
    d.text(((W - dw) / 2, 112), date, font=f_date, fill=RED)
    f_sub = font(SANS, 19)
    sub = "The day's world news on one page"
    sw = d.textlength(sub, font=f_sub)
    d.text(((W - sw) / 2, 150), sub, font=f_sub, fill=MUTED)
    d.line([48, 184, W - 48, 184], fill=INK, width=3)
    d.line([48, 190, W - 48, 190], fill=INK, width=1)

    # Story cards: 2 columns x 3 rows
    f_tag = font(SANS_B, 15)
    f_head = font(SERIF_B, 27)
    f_cap = font(SANS, 18)
    margin, gap = 48, 16
    card_w = (W - 2 * margin - gap) // 2
    card_h = 188
    y0 = 206
    for i, (icon, color, tag, head, cap) in enumerate(STORIES):
        col, row = i % 2, i // 2
        x = margin + col * (card_w + gap)
        y = y0 + row * (card_h + gap)
        d.rectangle([x, y, x + card_w, y + card_h], fill=CARD, outline=LINE, width=2)
        d.rectangle([x, y, x + card_w, y + 8], fill=color)
        draw_icon(d, icon, x + 18, y + 24, 64, color)
        tx = x + 98
        tw_max = card_w - 98 - 16
        d.text((tx, y + 24), tag, font=f_tag, fill=color)
        hy = y + 48
        for line in wrap(d, head, f_head, tw_max)[:2]:
            d.text((tx, hy), line, font=f_head, fill=INK)
            hy += 32
        cy = max(hy + 4, y + 110)
        for line in wrap(d, cap, f_cap, tw_max)[:3]:
            d.text((tx, cy), line, font=f_cap, fill=(45, 42, 38))
            cy += 22

    # ALSO TODAY strip
    ay = y0 + 3 * (card_h + gap) + 6
    d.rectangle([margin, ay, W - margin, ay + 118], fill=NAVY)
    f_also_h = font(SANS_B, 20)
    d.text((margin + 18, ay + 12), "ALSO TODAY", font=f_also_h, fill=(255, 255, 255))
    f_also = font(SANS, 18)
    ly = ay + 42
    for item in ALSO:
        d.ellipse([margin + 20, ly + 7, margin + 28, ly + 15], fill=(255, 210, 90))
        d.text((margin + 38, ly), item, font=f_also, fill=(240, 244, 250))
        ly += 24

    # Sources footer
    fy = ay + 132
    d.line([margin, fy, W - margin, fy], fill=LINE, width=2)
    f_src = font(SANS, 15)
    src = ("Sources, 27 Nov 2026: Reuters · WSJ · AP · The Guardian · AJP · Seoul Economic Daily · "
           "Australia Dept. of Industry · Japan Statistics Bureau · ingeniSPACE")
    sy = fy + 10
    for line in wrap(d, src, f_src, W - 2 * margin):
        d.text((margin, sy), line, font=f_src, fill=MUTED)
        sy += 20

    img.save("entry.png", format="PNG", optimize=False, compress_level=9)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
