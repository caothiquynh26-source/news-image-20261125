#!/usr/bin/env python3
"""Draw the 25 November 2026 world-news front page (1024x1024 PNG).

Headlines verified 26 Nov 2026 against Just Security Early Edition,
AP, Reuters, Horizon and France 24. Deterministic: fixed layout, fixed
fonts, no randomness, no network.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 242, 231)
INK = (26, 26, 26)
RED = (158, 28, 28)
NAVY = (24, 32, 56)
GREY = (96, 90, 80)
CARD = (255, 253, 247)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap using the font's own measurements."""
    words, lines, cur = text.split(), [], ""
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


def para(draw, x, y, text, fnt, max_w, leading, color):
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def card(draw, x, y, w, h, label, headline, body):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=8,
                           outline=(60, 55, 45), width=2, fill=CARD)
    draw.rectangle([x + 2, y + 8, x + 8, y + h - 8], fill=RED)
    lx = x + 20
    draw.text((lx, y + 14), label, font=font(SANS_B, 19), fill=RED)
    hy = para(draw, lx, y + 42, headline, font(SERIF_B, 28),
              w - 40, 35, INK)
    para(draw, lx, hy + 6, body, font(SANS, 20), w - 40, 26, (64, 60, 52))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    m = 48  # margin

    # Masthead
    d.rectangle([m, 26, W - m, 30], fill=RED)
    d.text((m, 42), "T H E   W O R L D   I N   O N E   P A G E",
           font=font(SANS_B, 27), fill=RED)
    d.text((m, 76), "25 November 2026", font=font(SERIF_B, 82), fill=INK)
    d.text((m, 172), "WEDNESDAY  •  WORLD NEWS SUMMARY",
           font=font(SANS_B, 24), fill=GREY)
    d.rectangle([m, 206, W - m, 210], fill=INK)

    # Lead story
    ly, lh = 226, 178
    d.rounded_rectangle([m, ly, W - m, ly + lh], radius=8,
                        outline=(60, 55, 45), width=2, fill=CARD)
    d.rectangle([m + 2, ly + 8, m + 8, ly + lh - 8], fill=RED)
    lx = m + 20
    d.text((lx, ly + 14), "LEAD  •  MARKETS", font=font(SANS_B, 19), fill=RED)
    d.text((lx, ly + 44), "AI Rout Deepens on Wall Street",
           font=font(SERIF_B, 44), fill=INK)
    para(d, lx, ly + 104,
         "S&P 500 slides 2.2% and Nasdaq dives as AI stocks tumble "
         "and Washington unveils new tariffs on 14 trading partners.",
         font(SANS, 24), W - 2 * m - 40, 31, (64, 60, 52))

    # Six stories, 3 x 2 grid
    gw = (W - 2 * m - 2 * 16) // 3
    gh = 206
    gy = [420, 642]
    stories = [
        ("HORMUZ", "Tankers Hit in Hormuz",
         "Two tankers hit mines and catch fire."),
        ("SAUDI ARABIA", "Houthis Hit Top Refinery",
         "Houthis claim a strike on Ras Tanura."),
        ("GAZA", "Hamas Security Chief Killed",
         "Israeli strike kills a top Hamas official."),
        ("UKRAINE", "Odesa Strike Kills Two",
         "Russian strike kills two, wounds three."),
        ("SPACE", "Pakistan's First Astronaut",
         "Shenzhou-24 carries Zeeshan Ali to Tiangong."),
        ("ELSEWHERE", "Cartagena Siege Ends",
         "All hostages freed; one captor killed."),
    ]
    for i, (label, head, body) in enumerate(stories):
        x = m + (i % 3) * (gw + 16)
        y = gy[i // 3]
        card(d, x, y, gw, gh, label, head, body)

    # Markets strip: label + five items laid out by measured width
    my = 866
    d.rounded_rectangle([m, my, W - m, my + 62], radius=8, fill=NAVY)
    mfnt = font(SANS_B, 19)
    x = m + 20
    d.text((x, my + 19), "MARKETS", font=mfnt, fill=(255, 255, 255))
    x += d.textlength("MARKETS", font=mfnt) + 34
    items = ["S&P -2.2%", "Nasdaq -3.2%", "Nikkei -2.8%",
             "Gold -3.2%", "Brent $89.73"]
    gap = (W - m - 20 - x - sum(d.textlength(t, font=mfnt) for t in items)) / (len(items) - 1)
    for t in items:
        d.text((x, my + 18), t, font=mfnt, fill=(255, 255, 255))
        x += d.textlength(t, font=mfnt) + gap

    # Sources line
    d.text((m, 946), "Sources: Just Security Early Edition  •  AP  •  Reuters  •  Horizon  •  France 24",
           font=font(SANS, 19), fill=GREY)

    img.save("entry.png", format="PNG")
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
