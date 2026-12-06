#!/usr/bin/env python3
"""Render /output-style entry.png: editorial one-image summary of world news, 6 December 2026."""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
BG = (15, 18, 24)
PANEL = (24, 29, 37)
EDGE = (44, 52, 64)
CREAM = (242, 239, 230)
GRAY = (156, 163, 175)
RED = (214, 69, 61)

F = "/usr/share/fonts/truetype/dejavu/"
serif_b = lambda s: ImageFont.truetype(F + "DejaVuSerif-Bold.ttf", s)
sans_b = lambda s: ImageFont.truetype(F + "DejaVuSans-Bold.ttf", s)
sans = lambda s: ImageFont.truetype(F + "DejaVuSans.ttf", s)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

# masthead
d.rectangle([0, 0, W, 6], fill=RED)
d.text((W // 2, 52), "THE WORLD IN SIX STORIES", font=serif_b(46), fill=CREAM, anchor="mm")
d.text((W // 2, 102), "S U N D A Y   ·   6   D E C E M B E R   2 0 2 6", font=sans_b(21), fill=(210, 213, 220), anchor="mm")
d.text((W // 2, 132), "the day's world news, as first reported", font=sans(17), fill=GRAY, anchor="mm")
d.line([40, 158, W - 40, 158], fill=EDGE, width=2)

stories = [
    ("SUMMIT", (235, 187, 78),
     "Putin proposes\\nTrump-Xi summit",
     "Putin proposes a summit next month with\\nTrump and Xi to discuss a Ukraine deal,\\nafter Trump met Xi in Shenzhen and\\ntouted a US-brokered peace role.",),
    ("UKRAINE", (214, 69, 61),
     "Zelensky rages at\\n'tree attack' on baby",
     "Zelensky slams Putin for a 'vile' strike\\non a Christmas tree event that injured a\\nbaby and a child; his MI6 counterpart\\nsays 600,000 Russian troops are dead.",),
    ("RUSSIA-WEST", (230, 126, 60),
     "Moscow summons UK,\\nFrance envoys",
     "Moscow summons the British and French\\nambassadors over a fake text of Macron\\nand Burnham 'seizing Russian territory'\\nthat spread on social and state media.",),
    ("PAKISTAN", (155, 125, 220),
     "Eight killed in attack\\non Barrick gold mine",
     "Gunmen attack Barrick's Reko Diq gold\\nmine in Pakistan: three foreign workers\\n- among them Australian and South\\nAfrican nationals - and five locals die.",),
    ("US-COURTS", (86, 156, 214),
     "Fort Hood shooter's\\nexecution cleared",
     "The US Supreme Court clears the way for\\nthe execution of Nidal Hasan, the Fort\\nHood shooter, as the Army prepares to\\ncarry out the first such sentence in years.",),
    ("INTELLIGENCE", (72, 201, 176),
     "Spy chief warns of\\nAI 'catastrophic risk'",
     "Britain's spy chief warns of 'potentially\\ncatastrophic risks' from artificial\\nintelligence and cyber disruption, urging\\nglobal guardrails in a rare speech.",),
]

x0, y0, cw, ch, gx, gy = 30, 178, 474, 256, 16, 14


def wrap(draw, text, font, maxw):
    lines = []
    cur = ""
    for w_ in text.replace("\\n", " ").split(" "):
        t = (cur + " " + w_).strip()
        if draw.textlength(t, font=font) <= maxw:
            cur = t
        else:
            lines.append(cur)
            cur = w_
    lines.append(cur)
    return lines


for i, (tag, col, head, body) in enumerate(stories):
    r, c_ = divmod(i, 2)
    x = x0 + c_ * (cw + gx)
    y = y0 + r * (ch + gy)
    d.rectangle([x, y, x + cw, y + ch], fill=PANEL, outline=EDGE, width=1)
    d.rectangle([x, y, x + 4, y + ch], fill=col)
    tw = d.textlength(tag, font=sans_b(15))
    pw = int(tw) + 24
    d.rounded_rectangle([x + 16, y + 14, x + 16 + pw, y + 40], 6, fill=col)
    d.text((x + 16 + pw // 2, y + 27), tag, font=sans_b(15), fill=(15, 18, 24), anchor="mm")
    hy = y + 58
    for line in head.split("\\n"):
        d.text((x + 18, hy), line, font=sans_b(27), fill=CREAM, anchor="la")
        hy += 36
    by = hy + 10
    for line in wrap(d, body, sans(16), cw - 40):
        d.text((x + 18, by), line, font=sans(16), fill=GRAY, anchor="la")
        by += 22

d.line([40, H - 44, W - 40, H - 44], fill=EDGE, width=2)
d.text((W // 2, H - 24), "Sources: WSJ · CNN · Reuters · FT · The Independent · AP — reports of 5-6 December 2026", font=sans(15), fill=GRAY, anchor="mm")

img.save("/root/work/ni20261206/entry.png", optimize=True)
import os
print("bytes:", os.path.getsize("/root/work/ni20261206/entry.png"))
