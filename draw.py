"""Draw the front page of THE WORLD TODAY for Thursday 3 December 2026.

One deterministic Pillow program: it renders a 1024x1024 newspaper front
page summing up the day's world news -- 48 stories across 10 regions --
with five small flat-vector scenes drawn entirely in code (no photos,
no downloaded assets). Run as a module: draw_front_page(path).
"""

import os

from PIL import Image, ImageDraw, ImageFont

W = 1024
H = 1024
MARGIN = 30

PAPER = (246, 241, 229)
INK = (20, 20, 20)
RED = (178, 35, 27)
BLUE = (29, 78, 137)
TEAL = (15, 107, 92)
GOLD = (200, 144, 26)
SKY = (186, 214, 235)
NIGHT = (18, 32, 64)
GREY = (90, 90, 86)
LIGHT_LINE = (120, 112, 96)

FONT_DIRS = [
    "/usr/share/fonts/truetype/dejavu",
    "/usr/share/fonts/truetype/liberation",
    "/usr/share/fonts/truetype/noto",
]


def _find_font(names):
    for d in FONT_DIRS:
        for name in names:
            p = os.path.join(d, name)
            if os.path.exists(p):
                return p
    return None


_SERIF = _find_font(["DejaVuSerif-Bold.ttf", "LiberationSerif-Bold.ttf"])
_SERIF_REG = _find_font(["DejaVuSerif.ttf", "LiberationSerif-Regular.ttf"])
_SANS = _find_font(["DejaVuSans.ttf", "LiberationSans-Regular.ttf"])
_SANS_B = _find_font(["DejaVuSans-Bold.ttf", "LiberationSans-Bold.ttf"])

_FONT_CACHE = {}


def font(path, size):
    key = (path, size)
    if key not in _FONT_CACHE:
        if path is None:
            _FONT_CACHE[key] = ImageFont.load_default(size=size)
        else:
            _FONT_CACHE[key] = ImageFont.truetype(path, size)
    return _FONT_CACHE[key]


def serif_b(size):
    return font(_SERIF, size)


def serif(size):
    return font(_SERIF_REG, size)


def sans(size):
    return font(_SANS, size)


def sans_b(size):
    return font(_SANS_B, size)


def text_w(draw, text, fnt):
    return draw.textlength(text, font=fnt)


def wrap(draw, text, fnt, width):
    """Greedy word wrap, returns list of lines."""
    words = text.split()
    lines = []
    cur = ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if text_w(draw, trial, fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit_one_line(draw, tag, headline, tag_fnt, head_fnt, width):
    """Truncate headline so 'TAG  headline' fits on one line."""
    tag_w = text_w(draw, tag + "  ", tag_fnt)
    while headline and tag_w + text_w(draw, headline, head_fnt) > width:
        headline = headline[:-1].rstrip(" .,;:-")
    if tag_w + text_w(draw, headline, head_fnt) > width:
        headline = headline[: max(0, len(headline) - 4)].rstrip() + "..."
    return headline


# ---------------------------------------------------------------- stories
# (region, headline). Five featured stories carry a drawn scene; the rest
# run in the two-column "day in brief" index. All 48 were reported on
# 3 December 2026 (or late 2 December, first reported that day).

FEATURED = [
    {
        "region": "EAST ASIA",
        "headline": "Kim ends Beijing visit, heads home by train",
        "deck": "First state visit by a North Korean leader to China in 44 "
        "years ends in Tianjin; Kim and Xi vow closer ties.",
        "scene": "train",
    },
    {
        "region": "UKRAINE",
        "headline": "Russian drones hit Kyiv; 17 dead, German embassy damaged",
        "scene": "kyiv",
    },
    {
        "region": "MIDDLE EAST",
        "headline": "UN: Israel may have committed war crimes in Lebanon",
        "scene": "scales",
    },
    {
        "region": "SPACE",
        "headline": "Europa Clipper swings by Earth tonight on way to Jupiter",
        "scene": "clipper",
    },
    {
        "region": "SPACE",
        "headline": "Pentagon: China tested a space weapon in orbit",
        "scene": "satellite",
    },
]

STORIES = [
    ("UKRAINE", "Kharkiv bus station strike kills six"),
    ("UKRAINE", "Kyiv seeks 60 Patriot interceptors as defences run low"),
    ("UKRAINE", "Russia summons envoys over ship attacks off Libya"),
    ("UKRAINE", "British envoy residence damaged a day earlier"),
    ("UKRAINE", "Kyiv faces $1.9bn budget shortfall"),
    ("EUROPE", "Estonia shuts all road crossings with Russia"),
    ("EUROPE", "UK to sanction Russia's answer to Starlink"),
    ("EUROPE", "Rubio warns Ukraine war risks spreading"),
    ("EUROPE", "France and Netherlands agree nuclear pact"),
    ("EUROPE", "EVs pass petrol cars in EU for first time"),
    ("EUROPE", "Swiss ministers meet on OSCE talks in Lugano"),
    ("EUROPE", "German fuel cap will only delay price rises"),
    ("EUROPE", "NATO allies near \u20ac70bn goal for Ukraine aid"),
    ("MIDDLE EAST", "Two MSF staff killed in Gaza clinic strike"),
    ("MIDDLE EAST", "Settlers set fire to West Bank churches"),
    ("MIDDLE EAST", "Pope condemns West Bank church attacks"),
    ("MIDDLE EAST", "US strikes Iranian drone boat in Hormuz"),
    ("MIDDLE EAST", "Saudi coalition says it downed Houthi missile"),
    ("MIDDLE EAST", "Houthi missile kills 60 Yemeni soldiers"),
    ("MIDDLE EAST", "Lebanon refers Hezbollah case to special court"),
    ("MIDDLE EAST", "Lebanon arrests ex-official in Austin Tice case"),
    ("MIDDLE EAST", "Guterres: US strike on Iran a \u2018clear error\u2019"),
    ("MIDDLE EAST", "Israel dismantles six outposts after attacks"),
    ("UNITED STATES", "Senate sends Epstein Files Act II to Trump"),
    ("UNITED STATES", "Court clears way for Hasan firing-squad execution"),
    ("UNITED STATES", "Nvidia chief Huang faces Senate over China chips"),
    ("UNITED STATES", "Justice Dept subpoenas Nvidia in chip inquiry"),
    ("UNITED STATES", "Supreme Court hears AR-15 ban case"),
    ("UNITED STATES", "Berkshire announces Warren Buffett has died"),
    ("UNITED STATES", "Senate Democrats keep Schumer as leader, 38\u201312"),
    ("UNITED STATES", "Wells Fargo online banking hit by hours of trouble"),
    ("UNITED STATES", "NSA, CISA: AI found flaws in some encryption"),
    ("UNITED STATES", "Trump condemns airport name change"),
    ("UNITED STATES", "Court approves $35m Epstein estate payout"),
    ("UNITED STATES", "Huang denies giving secrets to alleged spy"),
    ("EAST ASIA", "China and North Korea pledge closer ties"),
    ("EAST ASIA", "Man charged after pushing woman onto Tokyo tracks"),
    ("ASIA-PACIFIC", "Unrest in Papua leaves 17 dead"),
    ("ASIA-PACIFIC", "South Korea urges envoys to back firms abroad"),
    ("AUSTRALIA", "Extreme heatwave grips eastern Australia"),
    ("AMERICAS", "Mexico sues Musk and xAI over Grok images"),
    ("AFRICA", "Hundreds feared dead as boat capsizes off Mauritania"),
    ("SPACE", "Asteroid 2026 WK1 passes 5.3 lunar distances away"),
]

TOTAL_STORIES = len(FEATURED) + len(STORIES)
REGIONS = sorted({s["region"] for s in FEATURED} | {r for r, _ in STORIES})


# ---------------------------------------------------------------- scenes
def scene_train(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.ellipse([x + 8, y + 8, x + 34, y + 30], fill=(255, 255, 255))
    d.ellipse([x + 26, y + 2, x + 48, y + 20], fill=(255, 255, 255))
    d.ellipse([x + 44, y + 10, x + 66, y + 28], fill=(255, 255, 255))
    d.rectangle([x, y + h - 26, x + w, y + h], fill=(110, 140, 90))
    # engine + carriages
    d.rectangle([x + 14, y + h - 78, x + 118, y + h - 26], fill=RED)
    d.rectangle([x + 122, y + h - 72, x + 208, y + h - 26], fill=(30, 60, 110))
    d.rectangle([x + 212, y + h - 72, x + w - 14, y + h - 26], fill=(30, 60, 110))
    for cx in (x + 26, x + 52, x + 78, x + 100):
        d.rectangle([cx, y + h - 66, cx + 18, y + h - 46], fill=(255, 244, 200))
    for cx in (x + 132, x + 164, x + 196, x + 228, x + 258):
        if cx + 16 <= x + w - 16:
            d.rectangle([cx, y + h - 60, cx + 16, y + h - 44], fill=(255, 244, 200))
    d.rectangle([x + 14, y + h - 40, x + 118, y + h - 36], fill=(255, 255, 255))
    d.polygon(
        [(x + 96, y + h - 78), (x + 118, y + h - 78), (x + 118, y + h - 60)],
        fill=(60, 60, 60),
    )
    for wx in (x + 34, x + 88, x + 158, x + 232):
        d.ellipse([wx, y + h - 26, wx + 18, y + h - 8], fill=(30, 30, 30))
    d.line([x, y + h - 6, x + w, y + h - 6], fill=(60, 60, 60), width=3)
    d.line([x, y + h - 14, x + w, y + h - 14], fill=(60, 60, 60), width=2)


def scene_kyiv(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(245, 214, 160))
    d.ellipse([x + w - 52, y + 8, x + w - 12, y + 48], fill=(250, 200, 90))
    # skyline with domes
    d.rectangle([x + 8, y + h - 62, x + 52, y + h - 20], fill=(70, 60, 90))
    d.pieslice([x + 14, y + h - 84, x + 46, y + h - 52], 180, 360, fill=GOLD)
    d.rectangle([x + 28, y + h - 96, x + 32, y + h - 82], fill=GOLD)
    d.rectangle([x + 60, y + h - 44, x + 108, y + h - 20], fill=(90, 80, 110))
    d.pieslice([x + 72, y + h - 62, x + 96, y + h - 38], 180, 360, fill=GOLD)
    d.rectangle([x + 116, y + h - 70, x + 160, y + h - 20], fill=(60, 55, 80))
    d.rectangle([x + 168, y + h - 52, x + 214, y + h - 20], fill=(80, 70, 100))
    d.rectangle([x + 222, y + h - 40, x + w - 8, y + h - 20], fill=(70, 60, 90))
    # blast bursts
    for bx, by, r in ((x + 150, y + 26, 14), (x + 210, y + 44, 10)):
        d.ellipse([bx - r, by - r, bx + r, by + r], fill=(255, 120, 30))
        d.ellipse([bx - r // 2, by - r // 2, bx + r // 2, by + r // 2], fill=(255, 210, 60))
    # drones as small crosses
    for dx, dy in ((x + 60, y + 30), (x + 100, y + 52), (x + 190, y + 18)):
        d.line([dx - 6, dy, dx + 6, dy], fill=INK, width=2)
        d.line([dx, dy - 6, dx, dy + 6], fill=INK, width=2)
    d.rectangle([x, y + h - 20, x + w, y + h], fill=(110, 140, 90))


def scene_scales(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 228, 240))
    cx = x + w // 2
    d.rectangle([cx - 4, y + 18, cx + 4, y + h - 22], fill=(60, 60, 60))
    d.rectangle([cx - 26, y + h - 22, cx + 26, y + h - 14], fill=(60, 60, 60))
    d.line([cx - 78, y + 34, cx + 78, y + 34], fill=(60, 60, 60), width=4)
    d.ellipse([cx - 8, y + 26, cx + 8, y + 42], fill=GOLD)
    for sx, col in ((cx - 78, RED), (cx + 78, BLUE)):
        d.line([sx, y + 34, sx - 22, y + 66], fill=(60, 60, 60), width=2)
        d.line([sx, y + 34, sx + 22, y + 66], fill=(60, 60, 60), width=2)
        d.pieslice([sx - 26, y + 58, sx + 26, y + 84], 0, 180, fill=col)
        d.rectangle([sx - 26, y + 58, sx + 26, y + 64], fill=col)
    d.ellipse([x + 12, y + 8, x + 44, y + 40], outline=BLUE, width=3)
    d.line([x + 20, y + 16, x + 36, y + 32], fill=BLUE, width=2)
    d.line([x + 36, y + 16, x + 20, y + 32], fill=BLUE, width=2)


def scene_clipper(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=NIGHT)
    for sx, sy, r in (
        (x + 20, y + 16, 2), (x + 60, y + 34, 1), (x + 110, y + 12, 2),
        (x + 170, y + 26, 1), (x + 220, y + 14, 2), (x + 90, y + 52, 1),
        (x + 200, y + 60, 1), (x + 40, y + 60, 1),
    ):
        d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(255, 255, 255))
    # Earth arc at bottom
    d.ellipse([x - 40, y + h - 34, x + w + 40, y + h + 90], fill=(40, 110, 190))
    d.ellipse([x + 30, y + h - 22, x + 90, y + h + 8], fill=(60, 160, 90))
    d.ellipse([x + 150, y + h - 26, x + 210, y + h + 4], fill=(60, 160, 90))
    # dashed trajectory
    for i in range(0, 8):
        tx = x + 18 + i * 26
        ty = y + h - 30 - i * 7
        d.line([tx, ty, tx + 14, ty - 4], fill=(255, 220, 90), width=2)
    # spacecraft: body + long solar panels
    bx, by = x + w // 2 - 8, y + 34
    d.rectangle([bx - 34, by + 8, bx - 8, by + 20], fill=(120, 160, 220))
    d.rectangle([bx + 24, by + 8, bx + 50, by + 20], fill=(120, 160, 220))
    d.rectangle([bx - 8, by, bx + 24, by + 28], fill=(220, 225, 235))
    d.ellipse([bx + 4, by + 8, bx + 12, by + 16], fill=RED)
    d.polygon([(bx + 24, by + 6), (bx + 44, by + 14), (bx + 24, by + 22)], fill=GOLD)


def scene_satellite(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=NIGHT)
    for sx, sy, r in (
        (x + 16, y + 14, 2), (x + 52, y + 30, 1), (x + 120, y + 10, 2),
        (x + 200, y + 22, 1), (x + 230, y + 44, 2), (x + 90, y + 54, 1),
    ):
        d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(255, 255, 255))
    d.ellipse([x - 50, y + h - 26, x + w + 50, y + h + 110], fill=(40, 110, 190))
    d.ellipse([x + 40, y + h - 14, x + 110, y + h + 16], fill=(60, 160, 90))
    cx, cy = x + w // 2, y + 46
    d.rectangle([cx - 46, cy - 8, cx - 14, cy + 8], fill=(40, 90, 170))
    d.rectangle([cx + 14, cy - 8, cx + 46, cy + 8], fill=(40, 90, 170))
    d.rectangle([cx - 14, cy - 12, cx + 14, cy + 12], fill=(210, 215, 225))
    d.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=RED)
    for r, col in ((30, (255, 80, 60)), (42, (255, 160, 60))):
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=col, width=2)
    d.line([cx + 14, cy, cx + 62, cy - 18], fill=(255, 220, 90), width=2)
    d.ellipse([cx + 58, cy - 22, cx + 66, cy - 14], fill=(255, 220, 90))


SCENES = {
    "train": scene_train,
    "kyiv": scene_kyiv,
    "scales": scene_scales,
    "clipper": scene_clipper,
    "satellite": scene_satellite,
}


# ---------------------------------------------------------------- page
def draw_globe(d, cx, cy, r):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=BLUE, outline=INK, width=2)
    d.ellipse([cx - r // 2, cy - r, cx + r // 2, cy + r], outline=(255, 255, 255), width=1)
    d.line([cx - r, cy, cx + r, cy], fill=(255, 255, 255), width=1)
    d.arc([cx - r, cy - r // 2, cx + r, cy + r // 2], 200, 340, fill=(255, 255, 255), width=1)
    d.arc([cx - r, cy - r // 2, cx + r, cy + r // 2], 20, 160, fill=(255, 255, 255), width=1)


def render_scene(name, w, h):
    """Render one flat-vector scene on its own layer so nothing spills
    outside its box."""
    layer = Image.new("RGB", (w, h), PAPER)
    d2 = ImageDraw.Draw(layer)
    SCENES[name](d2, 0, 0, w, h)
    return layer


def draw_front_page(path):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    d.line([MARGIN, 16, W - MARGIN, 16], fill=INK, width=3)
    draw_globe(d, MARGIN + 24, 56, 22)
    title = "THE WORLD TODAY"
    tf = serif_b(58)
    tw = text_w(d, title, tf)
    d.text(((W - tw) / 2 + 16, 24), title, font=tf, fill=INK)
    d.line([MARGIN, 94, W - MARGIN, 94], fill=INK, width=2)
    date_line = "THURSDAY 3 DECEMBER 2026"
    df = sans_b(19)
    dw = text_w(d, date_line, df)
    d.text(((W - dw) / 2, 100), date_line, font=df, fill=INK)
    sub = "%d STORIES  \u00b7  %d REGIONS  \u00b7  ONE DAY, ONE PAGE" % (
        TOTAL_STORIES,
        len(REGIONS),
    )
    sf = sans(14)
    sw = text_w(d, sub, sf)
    d.text(((W - sw) / 2, 126), sub, font=sf, fill=GREY)
    d.line([MARGIN, 150, W - MARGIN, 150], fill=INK, width=2)

    # ---- lead story: Kim ends Beijing visit ----
    lead = FEATURED[0]
    ly = 158
    d.text((MARGIN, ly), lead["region"], font=sans_b(14), fill=RED)
    head = "KIM ENDS BEIJING VISIT"
    head_size = 44
    while head_size > 28:
        hf = serif_b(head_size)
        if text_w(d, head, hf) <= 620:
            break
        head_size -= 2
    d.text((MARGIN, ly + 18), head, font=hf, fill=INK)
    deck_lines = wrap(d, lead["deck"], sans(16), 600)
    yy = ly + 18 + head_size + 16
    for line in deck_lines:
        d.text((MARGIN, yy), line, font=sans(16), fill=INK)
        yy += 21
    d.text(
        (MARGIN, yy + 4),
        "Kim and Xi met for tea at Zhongnanhai; the train left Tianjin late Wednesday.",
        font=sans(13),
        fill=GREY,
    )
    # lead scene: the armoured train, right side
    sx, sy = 668, ly + 2
    sw_, sh_ = W - MARGIN - 668, 126
    img.paste(render_scene("train", sw_, sh_), (sx, sy))
    d.rectangle([sx, sy, sx + sw_, sy + sh_], outline=INK, width=2)
    d.text(
        (sx, sy + sh_ + 6),
        "Kim's armoured train leaves Tianjin for Pyongyang.",
        font=sans(12),
        fill=GREY,
    )

    # ---- scene row: four more featured stories ----
    row_y = 312
    col_w = (W - 2 * MARGIN - 3 * 12) // 4
    scene_h = 104
    for i, feat in enumerate(FEATURED[1:]):
        x = MARGIN + i * (col_w + 12)
        img.paste(render_scene(feat["scene"], col_w, scene_h), (x, row_y))
        d.rectangle([x, row_y, x + col_w, row_y + scene_h], outline=INK, width=2)
        d.text((x, row_y + scene_h + 6), feat["region"], font=sans_b(12), fill=RED)
        cap = wrap(d, feat["headline"], sans_b(13), col_w)
        cy = row_y + scene_h + 24
        for line in cap[:2]:
            d.text((x, cy), line, font=sans_b(13), fill=INK)
            cy += 15

    # ---- the day in brief ----
    sec_y = 480
    d.line([MARGIN, sec_y, W - MARGIN, sec_y], fill=INK, width=2)
    d.text((MARGIN, sec_y + 8), "THE DAY IN BRIEF", font=serif_b(20), fill=INK)
    right = "%d MORE STORIES" % len(STORIES)
    rf = sans_b(13)
    d.text((W - MARGIN - text_w(d, right, rf), sec_y + 12), right, font=rf, fill=RED)
    d.line([MARGIN, sec_y + 36, W - MARGIN, sec_y + 36], fill=LIGHT_LINE, width=1)

    list_y = sec_y + 44
    line_h = 20
    col_gap = 24
    col_w2 = (W - 2 * MARGIN - col_gap) // 2
    half = (len(STORIES) + 1) // 2
    tag_f = sans_b(13)
    head_f = sans(13)
    for idx, (region, headline) in enumerate(STORIES):
        col = 0 if idx < half else 1
        row = idx if idx < half else idx - half
        x = MARGIN + col * (col_w2 + col_gap)
        y = list_y + row * line_h
        shown = fit_one_line(d, region, headline, tag_f, head_f, col_w2)
        tx = x
        d.text((tx, y), region, font=tag_f, fill=RED)
        tx += text_w(d, region + "  ", tag_f)
        d.text((tx, y), shown, font=head_f, fill=INK)

    # ---- footer ----
    fy = H - 34
    d.line([MARGIN, fy - 8, W - MARGIN, fy - 8], fill=INK, width=2)
    foot = (
        "Drawn in code from the day's reporting  \u00b7  Sources: Reuters, BBC, AP, NASA  "
        "\u00b7  All events first reported 3 December 2026"
    )
    ff = sans(12)
    fw = text_w(d, foot, ff)
    d.text(((W - fw) / 2, fy + 2), foot, font=ff, fill=GREY)

    img.save(path, format="PNG", optimize=True)
    return path


if __name__ == "__main__":
    import sys

    out = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    draw_front_page(out)
    print("wrote", out)
