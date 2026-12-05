"""French Revolution sample in a bean-character cartoon style. Everything is drawn in code (PIL)."""
import math, random, subprocess, pathlib
from PIL import Image, ImageDraw, ImageFilter, ImageFont
D = pathlib.Path("/tmp/fr"); W, H = 1080, 1920; FPS = 30; S = 2      # S = supersampling
random.seed(3)
OUT = (34, 24, 18)                                                     # ink outline colour
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"

def f(sz, serif=False): return ImageFont.truetype(SERIF if serif else FONT, sz)
def shade(c, k): return tuple(max(0, min(255, int(v * k))) for v in c)

# ---------------------------------------------------------------- the bean character
SKIN = (238, 170, 110)
def character(outfit="peasant", face="neutral", mouth="smile", arms=("down", "down"), prop=None, sweat=False):
    w, h = 520 * S, 980 * S
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    lw = 7 * S
    cx = w // 2
    body = {"peasant": (150, 105, 60), "king": (40, 70, 150), "noble": (110, 50, 120), "priest": (35, 32, 40),
            "queen": (236, 150, 180), "rebel": (60, 90, 140), "worker": (120, 85, 55)}[outfit]
    # legs
    if outfit != "queen":
        for dx in (-45, 45):
            d.line([cx + dx * S, 760 * S, cx + dx * S, 930 * S], fill=OUT, width=9 * S)
            d.ellipse([cx + dx * S - 32 * S, 915 * S, cx + dx * S + 24 * S, 950 * S], fill=OUT)
    # body
    if outfit == "queen":
        d.polygon([(cx - 90 * S, 470 * S), (cx + 90 * S, 470 * S), (cx + 230 * S, 940 * S), (cx - 230 * S, 940 * S)], fill=body, outline=OUT)
        d.line([(cx - 90 * S, 470 * S), (cx - 230 * S, 940 * S)], fill=OUT, width=lw); d.line([(cx + 90 * S, 470 * S), (cx + 230 * S, 940 * S)], fill=OUT, width=lw)
        d.line([(cx - 230 * S, 940 * S), (cx + 230 * S, 940 * S)], fill=OUT, width=lw)
        for k in range(4):
            y = (600 + k * 85) * S; d.arc([cx - (130 + k * 25) * S, y - 30 * S, cx + (130 + k * 25) * S, y + 30 * S], 0, 180, fill=shade(body, .8), width=5 * S)
    else:
        d.ellipse([cx - 150 * S, 430 * S, cx + 150 * S, 800 * S], fill=body, outline=OUT, width=lw)
    # outfit details
    if outfit == "king":
        d.polygon([(cx - 165 * S, 470 * S), (cx - 60 * S, 450 * S), (cx - 40 * S, 790 * S), (cx - 150 * S, 760 * S)], fill=(245, 242, 235), outline=OUT)
        d.polygon([(cx + 165 * S, 470 * S), (cx + 60 * S, 450 * S), (cx + 40 * S, 790 * S), (cx + 150 * S, 760 * S)], fill=(245, 242, 235), outline=OUT)
        for k in range(10):
            x = cx + random.choice((-1, 1)) * random.randint(70, 140) * S; y = random.randint(500, 740) * S
            d.ellipse([x - 5 * S, y - 9 * S, x + 5 * S, y + 9 * S], fill=OUT)
        for y in (540, 620, 700):
            d.text((cx, y * S), "⚜", font=f(40 * S), fill=(235, 195, 60), anchor="mm")
    if outfit in ("noble", "king"):
        d.polygon([(cx - 40 * S, 450 * S), (cx + 40 * S, 450 * S), (cx, 540 * S)], fill=(250, 250, 245), outline=OUT)
    if outfit == "noble":
        for y in (590, 650, 710): d.ellipse([cx - 9 * S, y * S - 9 * S, cx + 9 * S, y * S + 9 * S], fill=(235, 195, 60), outline=OUT)
    if outfit == "priest":
        d.rectangle([cx - 30 * S, 445 * S, cx + 30 * S, 470 * S], fill=(250, 250, 250), outline=OUT)
        d.line([cx, 540 * S, cx, 660 * S], fill=(235, 195, 60), width=10 * S); d.line([cx - 35 * S, 580 * S, cx + 35 * S, 580 * S], fill=(235, 195, 60), width=10 * S)
    if outfit in ("peasant", "worker"):
        d.rectangle([cx + 40 * S, 640 * S, cx + 95 * S, 690 * S], fill=shade(body, .7), outline=OUT, width=4 * S)   # a patch
        d.line([cx - 140 * S, 600 * S, cx + 140 * S, 600 * S], fill=shade(body, .6), width=12 * S)                 # rope belt
    if outfit == "rebel":
        d.polygon([(cx - 40 * S, 450 * S), (cx + 40 * S, 450 * S), (cx, 520 * S)], fill=(240, 240, 240), outline=OUT)
        d.line([cx - 140 * S, 610 * S, cx + 140 * S, 610 * S], fill=(200, 40, 40), width=16 * S)
    # arms
    hands = {}
    for side, pose in zip((-1, 1), arms):
        sx, sy = cx + side * 135 * S, 520 * S
        if pose == "down": ex, ey = cx + side * 190 * S, 720 * S
        elif pose == "up": ex, ey = cx + side * 210 * S, 300 * S
        elif pose == "out": ex, ey = cx + side * 260 * S, 560 * S
        elif pose == "front": ex, ey = cx + side * 120 * S, 650 * S
        elif pose == "shrug": ex, ey = cx + side * 240 * S, 440 * S
        else: ex, ey = cx + side * 190 * S, 720 * S
        d.line([sx, sy, ex, ey], fill=OUT, width=9 * S)
        d.ellipse([ex - 22 * S, ey - 22 * S, ex + 22 * S, ey + 22 * S], fill=SKIN, outline=OUT, width=5 * S)
        hands[side] = (ex, ey)
    # props held in the right hand (side +1) unless stated
    if prop == "drumstick":
        x, y = hands[1]; d.ellipse([x - 10 * S, y - 95 * S, x + 50 * S, y - 20 * S], fill=(180, 100, 40), outline=OUT, width=5 * S)
        d.line([x, y, x + 12 * S, y - 30 * S], fill=(245, 240, 225), width=12 * S)
    if prop == "bowl":
        x, y = hands[1]; x2, y2 = hands[-1]; mx = (x + x2) // 2; my = max(y, y2)
        d.chord([mx - 110 * S, my - 70 * S, mx + 110 * S, my + 60 * S], 0, 180, fill=(170, 120, 70), outline=OUT, width=6 * S)
    if prop == "pike":
        x, y = hands[1]; d.line([x, y + 140 * S, x, y - 420 * S], fill=(110, 75, 40), width=12 * S)
        d.polygon([(x - 18 * S, y - 420 * S), (x + 18 * S, y - 420 * S), (x, y - 490 * S)], fill=(190, 190, 200), outline=OUT)
    if prop == "flag":
        x, y = hands[1]; d.line([x, y + 140 * S, x, y - 420 * S], fill=(110, 75, 40), width=12 * S)
        for k, c in enumerate(((30, 60, 160), (245, 245, 245), (210, 40, 40))):
            d.rectangle([x + k * 70 * S, y - 420 * S, x + (k + 1) * 70 * S, y - 270 * S], fill=c, outline=OUT, width=4 * S)
    if prop == "cake":
        x, y = hands[1]; d.rectangle([x - 70 * S, y - 110 * S, x + 70 * S, y - 25 * S], fill=(250, 225, 200), outline=OUT, width=5 * S)
        d.rectangle([x - 70 * S, y - 125 * S, x + 70 * S, y - 95 * S], fill=(245, 150, 180), outline=OUT, width=5 * S)
        d.ellipse([x - 12 * S, y - 155 * S, x + 12 * S, y - 128 * S], fill=(210, 30, 50))
        d.ellipse([x - 95 * S, y - 30 * S, x + 95 * S, y], fill=(250, 250, 250), outline=OUT, width=4 * S)
    if prop == "sack":
        d.ellipse([cx - 230 * S, 120 * S, cx + 230 * S, 520 * S], fill=(200, 170, 110), outline=OUT, width=lw)
        d.text((cx, 330 * S), "TAXES", font=f(70 * S), fill=OUT, anchor="mm")
    if prop == "purse":
        x, y = hands[1]; d.ellipse([x - 30 * S, y - 10 * S, x + 30 * S, y + 50 * S], fill=(230, 190, 70), outline=OUT, width=4 * S)
    # head
    hy = 300 * S if prop != "sack" else 560 * S
    if prop == "sack": pass
    R = 175 * S
    d.ellipse([cx - R, hy - R, cx + R, hy + R], fill=SKIN, outline=OUT, width=lw)
    # cheeks
    for dx in (-95, 95): d.ellipse([cx + dx * S - 30 * S, hy + 40 * S, cx + dx * S + 30 * S, hy + 75 * S], fill=(245, 140, 110))
    # face
    ey = hy - 10 * S
    for dx in (-60, 60):
        x = cx + dx * S
        if face in ("happy", "smug_laugh"):
            d.arc([x - 28 * S, ey - 20 * S, x + 28 * S, ey + 25 * S], 200, 340, fill=OUT, width=8 * S)
        elif face == "smug":
            d.chord([x - 26 * S, ey - 18 * S, x + 26 * S, ey + 18 * S], 0, 180, fill=OUT)
            d.line([x - 30 * S, ey, x + 30 * S, ey], fill=OUT, width=7 * S)
        elif face == "shocked":
            d.ellipse([x - 30 * S, ey - 34 * S, x + 30 * S, ey + 34 * S], fill="white", outline=OUT, width=6 * S)
            d.ellipse([x - 11 * S, ey - 11 * S, x + 11 * S, ey + 11 * S], fill=OUT)
        else:
            d.ellipse([x - 15 * S, ey - 18 * S, x + 15 * S, ey + 18 * S], fill=OUT)
        # brows
        sg = dx // 60          # -1 left eye, +1 right eye; "outer" side is x + 35*sg
        if face == "angry":   # outer end high, inner end low
            d.line([x + 38 * S * sg, ey - 72 * S, x - 25 * S * sg, ey - 38 * S], fill=OUT, width=10 * S)
        if face in ("worried", "sad"):   # outer end low, inner end high
            d.line([x + 35 * S * sg, ey - 42 * S, x - 25 * S * sg, ey - 66 * S], fill=OUT, width=8 * S)
        if face == "smug":
            d.line([x - 35 * S, ey - 55 * S, x + 35 * S, ey - 48 * S - 10 * S * (dx // 60)], fill=OUT, width=8 * S)
    my = hy + 80 * S
    if mouth == "smile": d.arc([cx - 60 * S, my - 50 * S, cx + 60 * S, my + 25 * S], 20, 160, fill=OUT, width=8 * S)
    elif mouth == "grin":
        d.chord([cx - 75 * S, my - 45 * S, cx + 75 * S, my + 45 * S], 0, 180, fill=(120, 30, 30), outline=OUT, width=7 * S)
        d.rectangle([cx - 55 * S, my, cx + 55 * S, my + 14 * S], fill="white")
    elif mouth == "open": d.ellipse([cx - 38 * S, my - 22 * S, cx + 38 * S, my + 38 * S], fill=(120, 30, 30), outline=OUT, width=7 * S)
    elif mouth == "o": d.ellipse([cx - 28 * S, my - 20 * S, cx + 28 * S, my + 50 * S], fill=(90, 20, 20), outline=OUT, width=7 * S)
    elif mouth == "frown": d.arc([cx - 50 * S, my + 5 * S, cx + 50 * S, my + 60 * S], 200, 340, fill=OUT, width=8 * S)
    elif mouth == "flat": d.line([cx - 40 * S, my + 10 * S, cx + 40 * S, my + 10 * S], fill=OUT, width=8 * S)
    elif mouth == "snarl":
        d.chord([cx - 60 * S, my - 10 * S, cx + 60 * S, my + 50 * S], 180, 360, fill=(120, 30, 30), outline=OUT, width=7 * S)
        d.rectangle([cx - 45 * S, my - 2 * S, cx + 45 * S, my + 12 * S], fill="white")
    if sweat:
        d.polygon([(cx + 150 * S, hy - 90 * S), (cx + 135 * S, hy - 50 * S), (cx + 165 * S, hy - 50 * S)], fill=(150, 210, 250))
        d.ellipse([cx + 133 * S, hy - 62 * S, cx + 167 * S, hy - 28 * S], fill=(150, 210, 250))
    # hats and hair
    top = hy - R
    if outfit == "king":
        d.polygon([(cx - 110 * S, top + 30 * S), (cx - 110 * S, top - 90 * S), (cx - 55 * S, top - 30 * S), (cx, top - 110 * S),
                   (cx + 55 * S, top - 30 * S), (cx + 110 * S, top - 90 * S), (cx + 110 * S, top + 30 * S)], fill=(240, 195, 50), outline=OUT)
        for x in (-55, 0, 55): d.ellipse([cx + x * S - 13 * S, top - 5 * S, cx + x * S + 13 * S, top + 21 * S], fill=(200, 30, 50))
    if outfit in ("noble", "queen", "king"):
        n = 5 if outfit != "queen" else 9
        for k in range(n):
            a = math.pi * (0.95 + 1.1 * k / (n - 1)); rr = R + (10 if outfit != "queen" else 30) * S
            x = cx + math.cos(a) * rr; y = hy + math.sin(a) * rr * (1.0 if outfit != "queen" else 1.25)
            if outfit == "king" and y < top + 40 * S: continue
            q = (48 if outfit != "queen" else 70) * S
            d.ellipse([x - q, y - q, x + q, y + q], fill=(235, 232, 228), outline=OUT, width=5 * S)
        if outfit == "queen":
            d.ellipse([cx - 110 * S, top - 230 * S, cx + 110 * S, top + 30 * S], fill=(235, 232, 228), outline=OUT, width=5 * S)
            d.ellipse([cx + 40 * S, top - 210 * S, cx + 110 * S, top - 150 * S], fill=(240, 130, 160), outline=OUT, width=4 * S)
    if outfit == "rebel":
        d.polygon([(cx - 150 * S, top + 70 * S), (cx - 120 * S, top - 60 * S), (cx + 80 * S, top - 90 * S), (cx + 160 * S, top - 10 * S),
                   (cx + 120 * S, top + 20 * S), (cx + 150 * S, top + 70 * S)], fill=(200, 35, 40), outline=OUT)
        d.ellipse([cx - 120 * S, top + 10 * S, cx - 70 * S, top + 60 * S], fill=(40, 70, 170), outline=OUT, width=4 * S)
        d.ellipse([cx - 108 * S, top + 22 * S, cx - 82 * S, top + 48 * S], fill="white")
    if outfit in ("peasant", "worker"):
        d.chord([cx - 175 * S, top - 30 * S, cx + 175 * S, top + 150 * S], 180, 360, fill=(110, 80, 50), outline=OUT, width=lw)
        d.rectangle([cx - 210 * S, top + 55 * S, cx + 210 * S, top + 72 * S], fill=(110, 80, 50), outline=OUT, width=4 * S)
    if outfit == "priest":
        d.chord([cx - 160 * S, top - 20 * S, cx + 160 * S, top + 120 * S], 180, 360, fill=(30, 30, 35), outline=OUT, width=lw)
    return im.resize((w // S, h // S), Image.LANCZOS)

# ---------------------------------------------------------------- backgrounds
def grain(im, a=10):
    n = Image.effect_noise(im.size, a).convert("L"); return Image.blend(im, Image.merge("RGB", (n, n, n)), 0.06)

def vignette(im):
    v = Image.new("L", im.size, 0); dv = ImageDraw.Draw(v)
    dv.ellipse([-W * 0.25, -H * 0.12, W * 1.25, H * 1.12], fill=255); v = v.filter(ImageFilter.GaussianBlur(160))
    dark = Image.new("RGB", im.size, (20, 12, 8)); return Image.composite(im, dark, v)

def palace(feast=True):
    im = Image.new("RGB", (W, H), (120, 70, 50)); d = ImageDraw.Draw(im)
    for y in range(0, 1250, 4): d.line([0, y, W, y], fill=(150 - y // 20, 95 - y // 25, 60 - y // 40))
    for x in range(-60, W + 100, 330):                       # gold panels and columns
        d.rectangle([x + 60, 160, x + 250, 1050], outline=(220, 175, 70), width=8)
        d.rectangle([x + 285, 0, x + 330, 1250], fill=(225, 205, 170), outline=OUT, width=3)
    d.ellipse([W // 2 - 140, 40, W // 2 + 140, 200], fill=(240, 200, 90), outline=OUT, width=4)   # chandelier
    for k in range(7): d.ellipse([W // 2 - 150 + k * 50 - 10, 190, W // 2 - 150 + k * 50 + 10, 230], fill=(255, 240, 170))
    d.rectangle([0, 1250, W, H], fill=(150, 40, 45))
    for x in range(0, W, 120): d.line([x, 1250, x - 200, H], fill=(130, 30, 38), width=4)
    if feast:
        d.rectangle([60, 1240, W - 60, 1320], fill=(245, 240, 230), outline=OUT, width=5)
        d.rectangle([60, 1320, W - 60, 1560], fill=(110, 60, 30), outline=OUT, width=5)
        for x, c in ((200, (180, 100, 40)), (420, (230, 80, 70)), (660, (240, 200, 80)), (880, (140, 60, 120))):
            d.ellipse([x - 90, 1175, x + 90, 1265], fill=c, outline=OUT, width=5)
            d.ellipse([x - 110, 1235, x + 110, 1270], fill=(245, 245, 245), outline=OUT, width=4)
    return vignette(grain(im))

def street():
    im = Image.new("RGB", (W, H), (150, 190, 215)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 300], fill=(170, 200, 220))
    for x, h, c in ((0, 1000, (180, 150, 115)), (380, 1100, (165, 130, 100)), (760, 950, (190, 160, 120))):
        d.rectangle([x, 1300 - h, x + 380, 1300], fill=c, outline=OUT, width=5)
        for wx in range(x + 50, x + 340, 130):
            for wy in range(1300 - h + 80, 1100, 230): d.rectangle([wx, wy, wx + 70, wy + 110], fill=(70, 60, 55), outline=OUT, width=4)
    d.rectangle([250, 850, 830, 1300], fill=(120, 75, 45), outline=OUT, width=6)                 # bakery front
    d.rectangle([300, 900, 780, 1150], fill=(60, 40, 30), outline=OUT, width=5)
    for k in range(4): d.ellipse([330 + k * 110, 1050, 420 + k * 110, 1110], fill=(220, 160, 80), outline=OUT, width=4)
    d.rectangle([330, 740, 750, 840], fill=(240, 225, 190), outline=OUT, width=6)
    d.text((540, 790), "BOULANGERIE", font=f(46, True), fill=(120, 40, 30), anchor="mm")
    d.rectangle([0, 1300, W, H], fill=(150, 140, 125))
    for y in range(1300, H, 60):
        for x in range((y // 60 % 2) * 60 - 60, W, 120): d.rectangle([x, y, x + 115, y + 55], outline=(120, 110, 100), width=3)
    return vignette(grain(im))

def tax_office():
    im = Image.new("RGB", (W, H), (110, 80, 55)); d = ImageDraw.Draw(im)
    for x in range(0, W, 90): d.rectangle([x, 0, x + 86, 1300], fill=(125 + (x // 90 % 2) * 10, 88, 58))
    d.rectangle([120, 220, 520, 620], fill=(175, 205, 225), outline=OUT, width=8); d.line([320, 220, 320, 620], fill=OUT, width=6); d.line([120, 420, 520, 420], fill=OUT, width=6)
    d.rectangle([640, 200, 960, 300], fill=(240, 225, 190), outline=OUT, width=5); d.text((800, 250), "IMPÔTS", font=f(50, True), fill=(120, 40, 30), anchor="mm")
    d.rectangle([0, 1300, W, H], fill=(90, 60, 40))
    for y in range(1300, H, 70): d.line([0, y, W, y], fill=(70, 45, 30), width=4)
    return vignette(grain(im))

def bastille(fire=True):
    im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im)
    for y in range(H): d.line([0, y, W, y], fill=(min(255, 120 + y // 9), max(40, 80 + y // 30), 60))
    for x in (40, 380, 720):                                  # towers
        d.rectangle([x, 300, x + 320, 1350], fill=(120, 110, 100), outline=OUT, width=6)
        for k in range(5): d.rectangle([x + k * 64, 255, x + k * 64 + 40, 305], fill=(120, 110, 100), outline=OUT, width=5)
        for y in range(340, 1340, 50):
            for bx in range(x + (y // 50 % 2) * 40, x + 320, 80): d.rectangle([bx, y, bx + 78, y + 48], outline=(95, 85, 78), width=3)
        d.rectangle([x + 140, 500, x + 180, 600], fill=(30, 25, 25))
    d.chord([440, 1050, 640, 1350], 180, 360, fill=(40, 30, 25), outline=OUT, width=6); d.rectangle([440, 1200, 640, 1350], fill=(40, 30, 25))
    if fire:
        for k in range(9):
            x = random.randint(0, W); y = random.randint(80, 300); r = random.randint(60, 140)
            d.ellipse([x - r, y - r, x + r, y + r], fill=(90, 80, 80))
    d.rectangle([0, 1350, W, H], fill=(110, 95, 80))
    return vignette(grain(im.filter(ImageFilter.GaussianBlur(1))))

# ---------------------------------------------------------------- the storyboard
#  each shot: background, characters [(sprite_a, sprite_b_alt or None, x, y, scale, talks)], seconds, caption
def C(*a, **k): return character(*a, **k)
pal, st, tax, bas, pal2 = palace(), street(), tax_office(), bastille(), palace(False)
shots = [
  (pal, [(C("king", "happy", "grin", ("down", "out"), "drumstick"), C("king", "happy", "open", ("down", "out"), "drumstick"), 540, 1250, 1.0, True)], 2.6,
   "1789. France is broke…"),
  (pal, [(C("king", "smug", "smile", ("front", "out"), "drumstick"), C("king", "smug", "open", ("front", "out"), "drumstick"), 540, 1500, 1.5, True)], 2.4,
   "…but King Louis XVI is still feasting at Versailles."),
  (st, [(C("peasant", "worried", "frown"), None, 300, 1800, 0.95, False),
        (C("worker", "sad", "flat", ("front", "front"), "bowl"), C("worker", "sad", "open", ("front", "front"), "bowl"), 790, 1820, 0.95, True)], 2.8,
   "Bread now eats up most of a worker's daily pay."),
  (st, [(C("worker", "worried", "o", ("front", "front"), "bowl", sweat=True), None, 540, 1900, 1.55, False)], 2.0, ""),
  (tax, [(C("noble", "smug", "smile", ("down", "front"), "purse"), C("noble", "smug_laugh", "grin", ("down", "front"), "purse"), 250, 1780, 0.85, True),
         (C("priest", "smug", "smile"), None, 520, 1780, 0.85, False),
         (C("peasant", "worried", "frown", ("up", "up"), "sack", sweat=True), None, 830, 1800, 0.85, False)], 3.2,
   "Nobles and priests pay almost no tax. Ordinary people pay nearly all of it."),
  (bas, [(C("rebel", "angry", "snarl", ("down", "up"), "flag"), C("rebel", "angry", "open", ("down", "up"), "flag"), 200, 1840, 0.8, True),
         (C("worker", "angry", "snarl", ("up", "up"), "pike"), None, 540, 1880, 0.85, False),
         (C("rebel", "angry", "open", ("up", "up"), "pike"), C("rebel", "angry", "snarl", ("up", "up"), "pike"), 880, 1840, 0.8, True)], 3.0,
   "14 July 1789: angry Parisians storm the Bastille."),
  (bas, [(C("rebel", "shocked", "o", ("shrug", "shrug")), None, 540, 1900, 1.4, False)], 2.4,
   "Inside? Just seven prisoners."),
  (pal2, [(C("queen", "neutral", "smile", ("down", "front"), "cake"), C("queen", "neutral", "open", ("down", "front"), "cake"), 540, 1720, 1.1, True)], 2.6,
   "And “Let them eat cake”?"),
  (pal2, [(C("queen", "shocked", "o", ("shrug", "shrug")), None, 540, 1800, 1.5, False)], 2.8,
   "There's no proof Marie Antoinette ever said it."),
]

# ---------------------------------------------------------------- render
cap_font = f(52)
proc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                         "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", str(D / "video.mp4")],
                        stdin=subprocess.PIPE)
cuts, t0 = [], 0.0
for si, (bg, chars, secs, cap) in enumerate(shots):
    n = int(secs * FPS); cuts.append(t0); t0 += secs
    push = 1.06 if si % 2 == 0 else 1.0
    for fi in range(n):
        t = fi / FPS
        frame = bg.copy()
        for (a, b, x, y, sc, talks) in chars:
            spr = b if (b is not None and talks and int(t / 0.14) % 2 == 1 and t > 0.2) else a
            if not talks and b is not None and t > secs / 2: spr = b         # a pose change halfway
            sw, sh = int(spr.width * sc), int(spr.height * sc)
            s2 = spr.resize((sw, sh), Image.BILINEAR)
            frame.paste(s2, (int(x - sw / 2), int(y - sh)), s2)
        z = 1 + (push - 1) * (fi / n) if push > 1 else 1.06 - 0.06 * (fi / n)
        if z > 1.001:
            cw, ch = int(W / z), int(H / z); frame = frame.crop(((W - cw) // 2, (H - ch) // 3, (W - cw) // 2 + cw, (H - ch) // 3 + ch)).resize((W, H), Image.BILINEAR)
        if cap:
            dd = ImageDraw.Draw(frame)
            import textwrap
            lines = textwrap.wrap(cap, 30); y = 230
            for ln in lines:
                dd.text((W // 2, y), ln, font=cap_font, fill="white", anchor="mm", stroke_width=6, stroke_fill=(20, 15, 10)); y += 68
        proc.stdin.write(frame.tobytes())
proc.stdin.close(); proc.wait()
total = t0
# music + a soft whoosh at each cut
music = "/home/claude/youtube/music/Media_Right_Productions_-_Jazz_In_Paris.mp3"
wh = "".join(f"aevalsrc='0.25*sin(2*PI*(300+900*t)*t)*exp(-9*t)':s=44100:d=0.35,adelay={int(c*1000)}|{int(c*1000)}[w{k}];" for k, c in enumerate(cuts[1:]))
mix = "[0:a]volume=0.55,atrim=0:" + f"{total:.2f}" + f",afade=t=out:st={total-1.2:.2f}:d=1.2[m];" + wh + "[m]" + "".join(f"[w{k}]" for k in range(len(cuts) - 1)) + \
      f"amix=inputs={len(cuts)}:normalize=0[a]"
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", music, "-i", str(D / "video.mp4"), "-filter_complex", mix, "-map", "1:v", "-map", "[a]",
                "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest", str(D / "french_revolution_sample.mp4")], check=True)
print("done", round(total, 1))
