#!/usr/bin/env python3
"""
Armuzz Intro v9 — Full Python render engine.
UI editor 3D fly-through + maskot + partikel X + real-life photo gallery + cutout finale.
60 FPS, 30.0s, 1280×720 (master) or 1080×1920 (TikTok 9:16).

Identity v9:
  Pills: SOFTWARE ENGINEER • INFORMATIC ENGINEER • VIBE CODE ENGINEER // GEN AI DEV
  Tagline: Idea. Execute. Results, Special To You.
  CTA: Salam kenal! Tulis "X" di komen • Follow
  Hook: 100% AURA. NO FAKE SMILE. FROM BEGINNER TO ENGINEER

Usage:
  python3 armuzz_intro_v9.py video output.mp4           # 16:9 master
  python3 armuzz_intro_v9.py video output.mp4 portrait  # 9:16 TikTok
  python3 armuzz_intro_v9.py still 5.0 12.5 22.0        # render stills
  python3 armuzz_intro_v9.py chunk 0 500 out.mp4         # frame range
"""
import sys, os, math, random, subprocess
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from timing import LAND, TAKE, P
from warpmap import ot, vt, G, VDUR, CARD_T, FLASH_T, EXIT_V
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops, ImageOps, ImageEnhance
from scipy.ndimage import gaussian_filter, label
from scipy.interpolate import PchipInterpolator

HERE = os.path.dirname(os.path.abspath(__file__))
REFS = os.path.join(os.path.dirname(HERE), "references", "AssetsReferences")
ASSETS = os.path.join(os.path.dirname(HERE), "assets")
_CUR_TV = None

# ================================================================= CONFIG
# Parse portrait mode from argv later; default landscape
PORTRAIT = False
W, H = 1280, 720
FPS = 60
DUR = VDUR  # 28.5s

SW, SH = 2560, 1440        # static "editor" sheet size
FOC = 1100.0

# Font paths (Android/Termux)
ROBOTO = "/system/fonts/Roboto-"
SERIF_PATH = "/system/fonts/NotoSerif-Regular.ttf"
SERIF_BOLD = "/system/fonts/NotoSerif-Bold.ttf"

def fnt(style, size):
    """Load Roboto font. style: Regular, Medium, Bold, Black"""
    # Map Inter styles to Roboto equivalents
    style_map = {
        "Regular": "Regular", "Medium": "Medium", "SemiBold": "Bold",
        "Bold": "Bold", "ExtraBold": "Black", "Black": "Black",
    }
    s = style_map.get(style, style)
    return ImageFont.truetype(f"{ROBOTO}{s}.ttf", size)

def serif(size):
    return ImageFont.truetype(SERIF_PATH, size)

def serif_bold(size):
    return ImageFont.truetype(SERIF_BOLD, size)

def _make_emoji(ch, size=24):
    ef = ImageFont.truetype("/system/fonts/NotoColorEmoji.ttf", 109)
    im = Image.new("RGBA", (160, 160), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((0, 0), ch, font=ef, embedded_color=True)
    bb = im.getbbox()
    if bb:
        im = im.crop(bb)
    return im.resize((size, size), Image.LANCZOS)

EMOJI_WINK = _make_emoji("😜", 44)
EMOJI_BIG = _make_emoji("😜", 104)

# ---- Content config (ubah di sini, tanpa menyentuh layout) -------------
URL_TEXT = "armuzzdev.infinityfreeapp.com"
LOCATION_TEXT = "Central Java, Indonesia"
TIKTOK_HANDLE = "@armusfanz"
SEARCH_TEXT = "aryamusthofa"
CTA_TEXT = "Follow"


def _seg_layer(segs, size, style="Medium", color=(232, 198, 206)):
    """Build a one-line RGBA layer mixing text and colour emoji.

    segs: [("t", "text") | ("e", "😜"), ...]
    """
    f = fnt(style, size)
    asc, desc = f.getmetrics()
    items, total = [], 0
    for kind, val in segs:
        if kind == "t":
            w = f.getlength(val); items.append(("t", val, w)); total += w
        else:
            em = _make_emoji(val, int(size * 1.18))
            items.append(("e", em, em.width)); total += em.width
    L = Image.new("RGBA", (int(total) + 20, asc + desc + 16), (0, 0, 0, 0))
    d = ImageDraw.Draw(L); x = 10
    for kind, val, w in items:
        if kind == "t":
            d.text((x, 8 + asc), val, font=f, fill=color + (255,), anchor="ls")
            x += w
        else:
            L.alpha_composite(val, (int(x), int(8 + asc - val.height + 2)))
            x += w
    return L

RED = (255, 52, 78); HOT = (255, 100, 112); DEEP = (150, 18, 38)
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease_out(x): x = clamp(x); return 1 - (1 - x) ** 3
def ease_in(x): x = clamp(x); return x ** 3
def ease_io(x): x = clamp(x); return x * x * (3 - 2 * x)
def lerp(a, b, u): return a + (b - a) * u

rng = np.random.default_rng(11)
random.seed(11)

# ================================================================= MASCOT
def _clean_cutout(im, erode_px=1):
    """Remove the white/red fringe ring left by background removal.

    Erode the alpha by `erode_px`, then kill the low-alpha halo so the
    semi-transparent white edge does not read as a sticker outline.
    """
    a = im.getchannel("A")
    if erode_px > 0:
        a = a.filter(ImageFilter.MinFilter(erode_px * 2 + 1))
    a = a.point(lambda v: 0 if v < 26 else min(255, int((v - 26) * 255 / 229)))
    out = im.copy()
    out.putalpha(a)
    return out

_ARYA = _clean_cutout(Image.open(os.path.join(HERE, "mascot_arya.png")).convert("RGBA"))
MASCOT = [_ARYA, _ARYA]
SPR_W, SPR_H = _ARYA.size
ANCH = (SPR_W // 2, 454)

# ================================================================= UI STATIC
PXS = (2500 - 540) / 30.0  # pixels per second (v11: timeline 30s)
TOOLS = ["home", "select", "hand", "zoom", "rotate", "camera", "rect", "ellipse", "pen", "T", "brush", "stamp", "star", "plus"]
def tx(i): return 220 + i * 100
def icon(d, kind, cx, cy, c):
    w = 3
    if kind == "home": d.polygon([(cx-14, cy+2), (cx, cy-12), (cx+14, cy+2), (cx+10, cy+2), (cx+10, cy+13), (cx-10, cy+13), (cx-10, cy+2)], outline=c, width=w)
    elif kind == "select": d.polygon([(cx-9, cy-13), (cx-9, cy+11), (cx-3, cy+5), (cx+3, cy+15), (cx+7, cy+13), (cx+1, cy+3), (cx+9, cy+3)], fill=c)
    elif kind == "hand":
        d.rounded_rectangle((cx-10, cy-4, cx+10, cy+13), 6, outline=c, width=w)
        for i in range(4): d.line((cx-7+i*5, cy-4, cx-7+i*5, cy-13), fill=c, width=3)
    elif kind == "zoom": d.ellipse((cx-12, cy-12, cx+6, cy+6), outline=c, width=w); d.line((cx+4, cy+4, cx+13, cy+13), fill=c, width=4)
    elif kind == "rotate": d.arc((cx-12, cy-12, cx+12, cy+12), 30, 300, fill=c, width=w); d.polygon([(cx+11, cy-9), (cx+14, cy+2), (cx+3, cy-1)], fill=c)
    elif kind == "camera": d.rounded_rectangle((cx-14, cy-8, cx+14, cy+11), 4, outline=c, width=w); d.ellipse((cx-6, cy-4, cx+6, cy+8), outline=c, width=w)
    elif kind == "rect": d.rectangle((cx-13, cy-10, cx+13, cy+10), outline=c, width=w)
    elif kind == "ellipse": d.ellipse((cx-13, cy-10, cx+13, cy+10), outline=c, width=w)
    elif kind == "pen": d.polygon([(cx-3, cy-14), (cx+8, cy-3), (cx+3, cy+4), (cx-8, cy-7)], outline=c, width=w); d.line((cx+3, cy+4, cx-3, cy+13), fill=c, width=w)
    elif kind == "T": d.text((cx, cy), "T", font=fnt("Bold", 34), fill=c, anchor="mm")
    elif kind == "brush": d.line((cx-11, cy+11, cx+9, cy-9), fill=c, width=6); d.ellipse((cx-15, cy+7, cx-7, cy+15), fill=c)
    elif kind == "stamp": d.rectangle((cx-12, cy+4, cx+12, cy+12), outline=c, width=w); d.ellipse((cx-6, cy-12, cx+6, cy), outline=c, width=w)
    elif kind == "star":
        pts = [(cx + (14 if i % 2 == 0 else 6) * math.sin(i*math.pi/5), cy - (14 if i % 2 == 0 else 6) * math.cos(i*math.pi/5)) for i in range(10)]
        d.polygon(pts, outline=c, width=w)
    elif kind == "plus": d.line((cx-12, cy, cx+12, cy), fill=c, width=4); d.line((cx, cy-12, cx, cy+12), fill=c, width=4)

# v9 identity — updated layers
BARS = [(0, 28, (225, 62, 78), 40), (10, 28, (66, 128, 228), 40), (5, 24, (208, 168, 58), 40), (0, 28, (118, 118, 130), 22)]
LAYERS = ["SOFTWARE ENG", "INFORMATIC ENG", "VIBE CODE", "IDENTITY // X"]
DIAMONDS = [[3, 8, 12, 16, 20, 24], [11, 13, 17, 19, 22, 25], [6, 9, 14, 18, 21], [2, 10, 15, 23]]
def row_y(i): return 990 + i * 110

def build_static():
    im = Image.new("RGB", (SW, SH), (15, 15, 19)); d = ImageDraw.Draw(im)
    fs, fm, fb = fnt("Regular", 20), fnt("Medium", 22), fnt("Bold", 24)
    gray = (150, 150, 162); dim = (110, 110, 122)
    d.rectangle((0, 0, SW, 40), fill=(21, 21, 26))
    x = 24
    for m in ["Armuzz", "File", "Edit", "Composition", "Layer", "Effect", "Animation", "View", "Window", "Help"]:
        d.text((x, 9), m, font=fs, fill=(170, 170, 180)); x += d.textlength(m, font=fs) + 34
    d.rectangle((0, 40, SW, 100), fill=(27, 27, 33))
    for i, k in enumerate(TOOLS): icon(d, k, tx(i), 70, (176, 176, 188))
    x = 1760
    for m in ["Default", "Standard", "Review", "Learn"]:
        d.text((x, 58), m, font=fs, fill=gray); x += d.textlength(m, font=fs) + 36
    d.rounded_rectangle((2230, 52, 2520, 90), 8, fill=(18, 18, 22), outline=(50, 50, 58))
    d.text((2250, 59), "Search Help", font=fs, fill=dim)
    # panel kiri
    d.rectangle((0, 100, 520, 900), fill=(20, 20, 25), outline=(38, 38, 46))
    d.text((24, 112), "Project", font=fb, fill=(220, 220, 228)); d.line((20, 150, 140, 150), fill=RED, width=3)
    d.rectangle((60, 190, 160, 290), fill=(226, 80, 96))
    d.text((190, 196), "intro_final.mp4", font=fm, fill=(215, 215, 222))
    d.text((190, 232), "1280 x 720 (1.00)", font=fs, fill=dim)
    d.text((190, 262), "\u0394 0:00:30:00, 60.00 fps", font=fs, fill=dim)
    for i, n in enumerate(["armuzz_main.mp4", "randy_x_logo.svg", "overlay_neon.png", "portfolio.zip", "intro_sfx.wav"]):
        y = 350 + i * 50
        d.rounded_rectangle((26, y, 58, y + 30), 5, outline=(90, 90, 100), width=2)
        d.text((78, y + 2), n, font=fs, fill=gray)
    # viewer
    d.rectangle((520, 100, 1840, 900), fill=(10, 10, 12), outline=(38, 38, 46))
    d.text((540, 106), "Composition   Comp 1", font=fs, fill=dim)
    d.text((1560, 866), "Full", font=fs, fill=dim); d.text((1650, 866), "Active Camera", font=fs, fill=dim)
    # panel kanan
    d.rectangle((1840, 100, SW, 900), fill=(20, 20, 25), outline=(38, 38, 46))
    d.text((1870, 112), "Preview", font=fs, fill=dim)
    d.text((2010, 112), "Effects & Presets", font=fb, fill=(220, 220, 228))
    d.line((2010, 150, 2230, 150), fill=RED, width=3)
    for i in range(5): d.rounded_rectangle((1870 + i * 70, 170, 1920 + i * 70, 210), 8, fill=(34, 34, 40))
    d.polygon([(1992, 180), (1992, 200), (2008, 190)], fill=(180, 180, 190))
    d.rounded_rectangle((1870, 236, 2520, 276), 8, fill=(15, 15, 19), outline=(50, 50, 58))
    d.text((1890, 244), "Search presets", font=fs, fill=dim)
    d.text((1870, 296), "\u25be Animation Presets", font=fb, fill=(200, 200, 208))
    for i, n in enumerate(["Glow", "Glow Pulse", "Glow In \u2014 Text", "Neon Flicker", "Particle Burst"]):
        d.text((1920, 354 + i * 56), n, font=fm, fill=(190, 190, 200))
        d.ellipse((1890, 366 + i * 56, 1904, 380 + i * 56), outline=(110, 110, 120), width=2)
    d.text((1870, 650), "\u25be Obsolete", font=fb, fill=(200, 200, 208))
    d.text((1920, 704), "Glow (Legacy)", font=fm, fill=(150, 150, 160))
    # timeline
    d.rectangle((0, 900, SW, SH), fill=(17, 17, 21), outline=(38, 38, 46))
    d.text((24, 916), "0:00:00:00", font=fb, fill=(200, 200, 208))
    for s in range(31):
        x = 540 + s * PXS; major = (s % 5 == 0)
        d.line((x, 940 if major else 946, x, 952), fill=(90, 90, 100), width=2)
        if major: d.text((x + 6, 918), f"{s}s", font=fs, fill=dim)
    d.rectangle((540, 925, 540 + 2 * PXS, 933), fill=(76, 160, 88))
    for i in range(4):
        y = row_y(i)
        d.line((0, y + 62, SW, y + 62), fill=(30, 30, 36), width=2)
        d.rectangle((26, y - 10, 46, y + 10), fill=BARS[i][2])
        d.text((66, y - 14), LAYERS[i], font=fm, fill=(200, 200, 208))
        a, b, c, hh = BARS[i]
        d.rounded_rectangle((540 + a * PXS, y - hh // 2, 540 + b * PXS, y + hh // 2), 7, fill=c)
    return im

STATIC = build_static()

# ================================================================= 3D CAMERA
class Cam:
    def __init__(s, cx, cy, zoom, yaw, pitch, roll):
        s.cx, s.cy, s.zoom = cx, cy, zoom; s.d = FOC / zoom
        a, b, c = map(math.radians, (pitch, yaw, roll))
        Rx = np.array([[1, 0, 0], [0, math.cos(a), -math.sin(a)], [0, math.sin(a), math.cos(a)]])
        Ry = np.array([[math.cos(b), 0, math.sin(b)], [0, 1, 0], [-math.sin(b), 0, math.cos(b)]])
        Rz = np.array([[math.cos(c), -math.sin(c), 0], [math.sin(c), math.cos(c), 0], [0, 0, 1]])
        s.R = Rx @ Ry @ Rz
    def proj(s, x, y):
        q = s.R @ np.array([x - s.cx, y - s.cy, 0.0]); zc = s.d + q[2]
        return W / 2 + FOC * q[0] / zc, H / 2 + FOC * q[1] / zc, FOC / zc, zc

# Extended keyframes for 28.5s
KT = [0, 2.2, 3.4, 5.0, 6.3, 7.6, 8.9, 10.2, 12.3, 13.8, 15.2, 28.5]
KV = {
    "cx":    [1280, 1260, 820, 1180, 1180, 1600, 1180, 1050, 1500, 1500, 1180, 1180],
    "cy":    [720, 700, 60, 70, 120, 380, 500, 1130, 1130, 700, 490, 490],
    "zoom":  [0.5, 0.54, 0.98, 1.02, 0.94, 0.96, 0.94, 0.95, 0.95, 0.85, 1.0, 1.0],
    "yaw":   [0, -2, -16, 8, 16, 18, -14, -12, 10, 8, 0, 0],
    "pitch": [0, 4, 34, 32, 30, 12, 18, 33, 32, 20, 0, 0],
    "roll":  [0, 0, -4, 3, 4, 5, -3, 2, -2, 1, 0, 0],
}
CF = {k: PchipInterpolator(KT, v) for k, v in KV.items()}

def make_cam(t):
    v = {k: float(f(t)) for k, f in CF.items()}
    def build(k): return Cam(v["cx"], v["cy"], v["zoom"], v["yaw"] * k, v["pitch"] * k, v["roll"] * k)
    def ok(c): return all(c.proj(x, y)[3] > 0.10 * c.d for x, y in ((0, 0), (SW, 0), (SW, SH), (0, SH)))
    cam = build(1.0)
    if ok(cam): return cam
    lo, hi = 0.0, 1.0
    for _ in range(20):
        mid = (lo + hi) / 2
        if ok(build(mid)): lo = mid
        else: hi = mid
    return build(lo)

def persp_coeffs(src, dst):
    A, B = [], []
    for (x, y), (u, v) in zip(src, dst):
        A.append([u, v, 1, 0, 0, 0, -u * x, -v * x]); B.append(x)
        A.append([0, 0, 0, u, v, 1, -u * y, -v * y]); B.append(y)
    return np.linalg.solve(np.array(A, float), np.array(B, float))

def warp_sheet(sheet, cam):
    k = 0.5 if cam.zoom < 0.75 else 1.0
    img = sheet.reduce(2) if k == 0.5 else sheet
    rgba = img.convert("RGBA")
    corners = [(0, 0), (SW, 0), (SW, SH), (0, SH)]
    dst = [cam.proj(x, y)[:2] for x, y in corners]
    src = [(x * k, y * k) for x, y in corners]
    co = persp_coeffs(src, dst)
    return rgba.transform((W, H), Image.PERSPECTIVE, tuple(co), resample=Image.BICUBIC, fillcolor=(0, 0, 0, 0))

# ================================================================= MASCOT MOTION
def IDX(i): return (tx(i), 44)
def play_x(t): return 600 + (2300 - 600) * ease_io((t - 10.2) / 4.0)
A0 = (1180, 610)
# v11: hop schedule diperbaiki — dulu HOPS[5..7] punya t0 > t1 sehingga
# karakter "teleport" dan geraknya patah/terlalu cepat. Sekarang tiap hop
# mendarat TEPAT di 8th-note, dengan jeda kontak tanah kecil supaya gerak
# terbaca "boing... boing..." (kenyal), bukan blur.
HOPS = [
    (TAKE[0], LAND[0], A0, IDX(1), 260),
    (LAND[1] - 0.18, LAND[1], IDX(1), IDX(3), 150),
    (LAND[2] - 0.18, LAND[2], IDX(3), IDX(6), 150),
    (LAND[3] - 0.18, LAND[3], IDX(6), IDX(7), 110),
    (LAND[4] - 0.18, LAND[4], IDX(7), IDX(9), 130),
    (5.05, LAND[5], IDX(9), (2250, 340), 240),
    # v11.2: TAKE[6]=9.85 > LAND[6]=7.119 bikin hop ini tidak pernah jalan
    # dan karakter "teleport" 2250 -> 600. Take 5.90, arc 300 px (tidak ekstrem).
    (5.90, LAND[6], (2250, 340), (play_x(LAND[6]), 904), 300),
]

def _spring(u, amp=0.26, power=1.25):
    """Stretch 1.0 -> puncak -> 1.0. Kontinu di u=0 dan u=1 (tanpa pop)."""
    return 1.0 + amp * math.sin(math.pi * u) ** power

def mascot_state(t):
    # 1) Di dalam hop: spring + hang-time (landing tepat di beat)
    for i, (t0, t1, a, b, pk) in enumerate(HOPS):
        if t0 <= t < t1:
            u = (t - t0) / (t1 - t0)
            x = lerp(a[0], b[0], u); y = lerp(a[1], b[1], u)
            if i == 6: x = lerp(a[0], play_x(t), u)
            # hang-time: pangkat < 1 bikin karakter "mengambang" di puncak
            h = pk * (4.0 * u * (1.0 - u)) ** 0.72
            sy = _spring(u, 0.30, 1.12); sx = 1.0 / sy ** 0.78
            if u > 0.72:                      # whip di akhir lompatan
                k = (u - 0.72) / 0.28
                sy += 0.10 * math.sin(k * math.pi) * (1 - k)
                sx = 1.0 / sy ** 0.78
            return x, y, h, sx, sy, 1.0

    # 2) Menunggangi playhead (6-11 s video). v11.2: TIDAK lagi hop tiap
    #    8th-note (dulu 6x/detik -> "kedat-kedut"). Sekarang bob lembut
    #    berbasis WAKTU VIDEO + satu landing settle. Smooth, tidak monoton.
    if t >= LAND[6]:
        x, y = play_x(t), 904
        dtl = t - LAND[6]
        tvv = vt(t)
        ph = (tvv - vt(LAND[6])) / 1.10          # periode ~1.1 s video
        bob = 0.5 - 0.5 * math.cos(2 * math.pi * ph)
        h = 6.5 * bob * (1.0 - math.exp(-dtl * 4.0))
        sy = 1.0 + 0.030 * bob
        if dtl < 0.34:                            # squash mendarat (mulai dari 1.0, smooth)
            sy += -0.18 * (1.0 - math.exp(-dtl * 28.0)) * math.exp(-dtl * 11.0) * math.cos(dtl * 21.0)
        sx = 1.0 / max(0.55, sy) ** 0.80
        a = 1.0
        if t > 14.72:
            a = max(0.0, 1.0 - ease_in((t - 14.72) / 0.22))
        return x, y, h, sx, sy, a

    # 3) Diam di antara hop: anticipation + landing bounce + idle breathe
    cur = A0
    for (t0, t1, a, b, pk) in HOPS:
        if t >= t1: cur = b
    x, y = cur
    sx = sy = 1.0
    for i, (t0, t1, a, b, pk) in enumerate(HOPS):
        # Anticipation hanya di jeda kontak (tidak menabrak hop sebelumnya)
        _prev1 = HOPS[i - 1][1] if i > 0 else -1.0
        _a0 = max(_prev1, t0 - 0.20)
        if _a0 < t0 and _a0 <= t < t0:
            c = (t - _a0) / (t0 - _a0)
            sy = 1 - 0.16 * math.sin(math.pi * c); sx = 1 / sy ** 0.70
        # Landing bounce hanya kalau ada jeda kontak cukup (i>=4). Untuk
        # hop cepat (kontak ~0.09 s) bounce-nya bikin diskontinuitas saat
        # hop berikut lepas -> itu sumber "kedut".
        if i >= 4 and 0 <= t - t1 < 0.40:
            dt = t - t1
            sy = 1 - 0.30 * (1.0 - math.exp(-dt * 28.0)) * math.exp(-dt * 9.0) * math.cos(dt * 20.0)
            sx = 1 / max(0.6, sy) ** 0.80
    if sx == 1.0 and sy == 1.0:
        sy = 1 + 0.035 * math.sin(2 * math.pi * 0.9 * t); sx = 1 / sy ** 0.5
    return x, y, 0.0, sx, sy, 1.0

def active_tool(t):
    sel = None; hover = None
    if t >= LAND[4]: sel = 9
    elif LAND[2] <= t < TAKE[4]: sel = 6
    for (t0, t1, a, b, pk) in HOPS[:5]:
        if t1 <= t < t0 + 1.0 and t < TAKE[5]:
            hover = (b[0] - 220) // 100
    cur = None
    for (t0, t1, a, b, pk) in HOPS[:5]:
        if t >= t1: cur = (b[0] - 220) // 100
    return sel, cur if t < TAKE[5] else None

# ================================================================= SCENE RENDERING
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
RN = np.sqrt(((xx - 640) / 640) ** 2 + ((yy - 360) / 640) ** 2)
NOISE = rng.random((H, W)).astype(np.float32)
ORB = np.exp(-(RN / 0.62) ** 2)[..., None] * np.array([150, 26, 44], np.float32)
BASE_DARK = np.array([11, 9, 11], np.float32)
VIGN = (1 - 0.35 * np.clip(np.sqrt(((xx - 640) / 700) ** 2 + ((yy - 360) / 420) ** 2), 0, 1.3) ** 2)[..., None].astype(np.float32)

def make_x_icon(size=120):
    s = 4; n = size * s
    im = Image.new("RGBA", (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    p = n * 0.22
    for col, wd in (((255, 70, 92, 255), n * 0.17), ((255, 190, 196, 255), n * 0.06)):
        for a, b in (((p, p), (n - p, n - p)), ((p, n - p), (n - p, p))):
            d.line((*a, *b), fill=col, width=int(wd))
            for q in (a, b): d.ellipse((q[0]-wd/2, q[1]-wd/2, q[0]+wd/2, q[1]+wd/2), fill=col)
    glow = im.filter(ImageFilter.GaussianBlur(n * 0.06))
    out = Image.alpha_composite(glow, im)
    return out.resize((size, size), Image.LANCZOS)
ICON_X = make_x_icon(120)

def typed_text(img, text, font, pos, color, t, t0, cps, align="center", soft=6, rise=10, am=1.0):
    prog = (t - t0) * cps
    if prog <= 0 or am <= 0: return
    total = font.getlength(text)
    x0 = pos[0] - total / 2 if align == "center" else pos[0]
    asc, desc = font.getmetrics(); hb = asc + desc; pad = 40
    bx, by, bw, bh = int(x0 - pad), int(pos[1] - pad), int(total + 2 * pad), int(hb + 2 * pad)
    sharp = Image.new("RGBA", (bw, bh), (0, 0, 0, 0))
    sl = Image.new("RGBA", (bw, bh), (0, 0, 0, 0))
    ds, dl = ImageDraw.Draw(sharp), ImageDraw.Draw(sl)
    for i, ch in enumerate(text):
        a = clamp(prog - i)
        if a <= 0: break
        px = pad + font.getlength(text[:i]); s = clamp((a - 0.35) / 0.65); ry = (1 - ease_out(a)) * rise
        ds.text((px, pad + ry), ch, font=font, fill=tuple(int(c) for c in color) + (int(255 * s * am),))
        dl.text((px, pad + ry), ch, font=font, fill=tuple(int(c) for c in color) + (int(210 * a * (1 - s) * am),))
    sl = sl.filter(ImageFilter.GaussianBlur(soft))
    img.paste(sl, (bx, by), sl); img.paste(sharp, (bx, by), sharp)

def layer_paste(img, layer, pos, a, blur=0.0, rise=0.0):
    if a <= 0.01: return
    if blur > 0.3: layer = layer.filter(ImageFilter.GaussianBlur(blur))
    if a < 1:
        al = layer.getchannel("A").point(lambda v: int(v * a)); layer = layer.copy(); layer.putalpha(al)
    img.paste(layer, (int(pos[0]), int(pos[1] + rise)), layer)

# ================================================================= IDENTITY LAYERS (v9)
def make_title_layer():
    f = fnt("Bold", 74); tw = f.getlength("Armuzz"); icon_s = 84
    lw = int(icon_s + 24 + tw + 80); lh = 170
    L = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    L.alpha_composite(ICON_X.resize((icon_s, icon_s), Image.LANCZOS), (40, (lh - icon_s) // 2))
    d.text((40 + icon_s + 24, lh // 2), "Armuzz", font=f, fill=(255, 255, 255, 255), anchor="lm")
    return L
TITLE_L = make_title_layer()


def _make_big_title():
    """Wordmark besar untuk segmen identitas 11.5-16.7s (v11)."""
    f = serif_bold(96); txt = "Armuzz"; tw = f.getlength(txt)
    icon = 100; gap = 30
    lw = int(icon + gap + tw) + 40; lh = 190
    L = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    L.alpha_composite(ICON_X.resize((icon, icon), Image.LANCZOS), (20, (lh - icon) // 2))
    d.text((20 + icon + gap, lh // 2), txt, font=f, fill=(255, 255, 255, 255), anchor="lm")
    return L
BIG_TITLE = _make_big_title()

def make_chip(txt):
    f = fnt("Bold", 20)
    tw = f.getlength(txt); w, h = int(tw + 44), 46
    L = Image.new("RGBA", (w + 40, h + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((20, 20, 20 + w, 20 + h), 23, fill=(40, 8, 16, 150), outline=(255, 90, 106, 255), width=2)
    d.text((20 + w / 2, 20 + h / 2), txt, font=f, fill=(255, 226, 230, 255), anchor="mm")
    return L

# v9 identity pills
CHIPS = [make_chip(c) for c in ("SOFTWARE ENGINEER", "INFORMATIC ENGINEER", "VIBE CODE ENG // GEN AI")]
# Small caption shown during the editor fly-through so the first seconds
# already carry a readable message (previously ~7s of UI with no info).
OPEN_CHIP = make_chip("SOFTWARE ENGINEER  //  UI-UX")

def make_name_layer():
    f = fnt("Medium", 42); txt = "Arya Musthofa Roja"; hl = {0, 1, 5, 6}
    L = Image.new("RGBA", (int(f.getlength(txt)) + 80, 100), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    for i, ch in enumerate(txt):
        d.text((40 + f.getlength(txt[:i]), 50), ch, font=f, fill=(255, 100, 112, 255) if i in hl else (238, 228, 231, 255), anchor="lm")
    return L

def make_cap_layer():
    f = fnt("Regular", 27)
    segs = [("Ar", (255, 100, 112)), ("(ya) + ", (180, 148, 155)), ("Mu", (255, 100, 112)), ("(sthofa)  =  ", (180, 148, 155)), ("Armuzz", (255, 255, 255))]
    tot = sum(f.getlength(t_) for t_, _ in segs)
    L = Image.new("RGBA", (int(tot) + 80, 70), (0, 0, 0, 0)); d = ImageDraw.Draw(L); x = 40
    for t_, c in segs:
        d.text((x, 35), t_, font=f, fill=c + (255,), anchor="lm"); x += f.getlength(t_)
    return L

NAME_L = make_name_layer()
CAP_L = make_cap_layer()

# ================================================================= PARTICLES X
def build_particles(N=18000):
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).text((640, 372), "X", font=fnt("Black", 700), fill=255, anchor="mm")
    pts = np.argwhere(np.asarray(m) > 128)
    sel = pts[rng.integers(0, len(pts), N)]
    ty, tx_ = sel[:, 0].astype(np.float32) + rng.normal(0, .4, N), sel[:, 1].astype(np.float32) + rng.normal(0, .4, N)
    ang = rng.random(N) * 2 * np.pi; rad = rng.uniform(180, 700, N)
    return dict(tx=tx_, ty=ty, sx=tx_ + rad * np.cos(ang), sy=ty + rad * np.sin(ang) * .6,
                dl=rng.uniform(0, 1.2, N), du=rng.uniform(0.9, 1.5, N), b=rng.uniform(.45, 1.0, N),
                ph=rng.uniform(0, 6.28, N), vx=rng.normal(0, 150, N), vy=rng.normal(-120, 110, N), dd=rng.uniform(0, 1.5, N))
PT = build_particles()
T_ASM, T_DIS = 14.65, 19.6
PCOL = np.array([255, 84, 100], np.float32)
TITLE_MASK = (1 - 0.30 * np.maximum(np.exp(-(((xx - 640) / 360) ** 4 + ((yy - 320) / 78) ** 2)), np.exp(-(((xx - 640) / 360) ** 4 + ((yy - 432) / 78) ** 2))))[..., None].astype(np.float32)

def particles_layer(t):
    P = PT
    p = np.clip((t - T_ASM - P["dl"]) / P["du"], 0, 1); p = 1 - (1 - p) ** 3
    x = P["sx"] + (P["tx"] - P["sx"]) * p; y = P["sy"] + (P["ty"] - P["sy"]) * p
    al = p.copy()
    if t > T_DIS:
        dt = t - T_DIS
        x = x + P["vx"] * dt + 40 * np.sin(dt * 2 + P["ph"]) * dt; y = y + P["vy"] * dt
        al = al * np.clip(1 - (dt - P["dd"] * 0.6) / 0.9, 0, 1)
    # slow orbital drift after assembly so the X never freezes
    if t > 16.2:
        dt2 = t - 16.2
        x = x + 26.0 * np.sin(dt2 * 1.55 + P["ph"])
        y = y + 18.0 * np.cos(dt2 * 1.30 + P["ph"])
    tw = 0.72 + 0.28 * np.sin(t * 3.2 + P["ph"])
    if t > 16.40:                      # keep the X alive after assembly
        _dt = t - 16.40
        x = x + 13.0 * np.sin(_dt * 1.15 + P["ph"])
        y = y + 9.0 * np.cos(_dt * 0.95 + P["ph"] * 1.3)
    val = (al * P["b"] * tw).astype(np.float32)
    ix = np.clip(x.astype(np.int32), 0, W - 1); iy = np.clip(y.astype(np.int32), 0, H - 1)
    buf = np.zeros((H, W), np.float32); np.add.at(buf, (iy, ix), val)
    sharp = gaussian_filter(buf, 0.7) * 2.6
    small = buf.reshape(H // 2, 2, W // 2, 2).sum((1, 3))
    halo = np.asarray(Image.fromarray(gaussian_filter(small, 3.0)).resize((W, H), Image.BILINEAR)) * 7.0
    return (sharp * 0.90 + halo * 0.26)[..., None] * PCOL * TITLE_MASK

def orb_level(t):
    return float(np.interp(t, [9.3, 10.5, 14.4, 15.2, 19.4, 21.8, 22.5, 30.0], [0, .75, .8, 1.0, 1.0, .45, .3, .3]))

F_ARM = fnt("Black", 112)
def armuzz_word(img, t, color, am=1.0):
    asc, desc = F_ARM.getmetrics()
    typed_text(img, "ARMUZZ", F_ARM, (640, 360 - (asc + desc) / 2), color, t, 4.70, 16, soft=7, rise=14, am=am)

def _canvas_fx(pil, t):
    """Editor-like overlays so the canvas is not a plain gradient."""
    a = ease_out((t - 6.35) / 0.5) * (1 - ease_io((t - 8.85) / 0.55))
    if a <= 0.01:
        return pil
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    bx0, by0, bx1, by1 = 392, 282, 888, 438
    c = (255, 82, 100, int(235 * a))
    d.rectangle((bx0, by0, bx1, by1), outline=c, width=2)
    for hx, hy in ((bx0, by0), (bx1, by0), (bx0, by1), (bx1, by1)):
        d.rectangle((hx - 7, hy - 7, hx + 7, hy + 7), fill=(255, 255, 255, int(240 * a)), outline=c, width=2)
    f = fnt("Bold", 17)
    lbl = "TEXT  \u00b7  ARMUZZ"
    lw = int(f.getlength(lbl)) + 22
    d.rounded_rectangle((bx0, by0 - 34, bx0 + lw, by0 - 6), 6, fill=(255, 82, 100, int(235 * a)))
    d.text((bx0 + lw / 2, by0 - 20), lbl, font=f, fill=(255, 255, 255, int(255 * a)), anchor="mm")
    for i, (txt, cx, cy) in enumerate((("KEYFRAME", 960, 300), ("EASE OUT", 500, 512), ("60 FPS", 960, 512))):
        yy = cy - 18 * math.sin(t * 1.4 + i * 2.1)
        cf = fnt("Medium", 16)
        cw = int(cf.getlength(txt)) + 22
        d.rounded_rectangle((cx - cw / 2, yy - 15, cx + cw / 2, yy + 15), 8,
                            fill=(22, 12, 16, int(170 * a)), outline=(255, 110, 126, int(160 * a)), width=1)
        d.text((cx, yy), txt, font=cf, fill=(255, 190, 200, int(230 * a)), anchor="mm")
    rg = random.Random(int(t * 8))
    for _ in range(10):
        sx = rg.randint(bx0 - 40, bx1 + 40); sy = rg.randint(by0 - 40, by1 + 40)
        r = rg.randint(1, 3)
        d.ellipse((sx - r, sy - r, sx + r, sy + r), fill=(255, 255, 255, int(200 * a * rg.random())))
    pil.paste(L, (0, 0), L)
    return pil


_SCR = None


def _screen_layer():
    """Crop the real laptop screen (VS Code / flutter run) for the monitor shot."""
    global _SCR
    if _SCR is None:
        p = os.path.join(ASSETS, "Frame7-11ReferenceBackground.jpg")
        im = Image.open(p).convert("RGB")
        w0, h0 = im.size
        im = im.crop((int(w0 * 0.085), int(h0 * 0.085), int(w0 * 0.755), int(h0 * 0.79)))
        r = max(W / im.width, H / im.height)
        im = im.resize((int(im.width * r) + 1, int(im.height * r) + 1), Image.LANCZOS)
        x0 = (im.width - W) // 2; y0 = (im.height - H) // 2
        _SCR = im.crop((x0, y0, x0 + W, y0 + H))
    return _SCR


def _screen_zoom(t):
    z = 1.0 + 0.035 * clamp((t - 7.0) / 2.2)
    w2, h2 = int(W * z), int(H * z)
    im = _screen_layer().resize((w2, h2), Image.BILINEAR)
    x0 = (w2 - W) // 2; y0 = (h2 - H) // 2
    out = im.crop((x0, y0, x0 + W, y0 + H))
    return ImageEnhance.Brightness(out).enhance(1.16)


ASSETS = os.path.join(os.path.dirname(HERE), "assets")
_SCREEN = None


def screen_layer():
    """Layar monitor asli (VS Code) dari assets/Frame7-11ReferenceBackground.jpg."""
    global _SCREEN
    if _SCREEN is None:
        cache = os.path.join(HERE, "scratch", "screen_ref_1280.png")
        if os.path.exists(cache):
            _SCREEN = Image.open(cache).convert("RGB")
        else:
            src = os.path.join(ASSETS, "Frame7-11ReferenceBackground.jpg")
            if not os.path.exists(src):
                return None
            im = Image.open(src).convert("RGB")
            w0, h0 = im.size
            im = im.crop((int(w0 * .085), int(h0 * .085), int(w0 * .755), int(h0 * .79)))
            r = max(W / im.width, H / im.height)
            im = im.resize((int(im.width * r) + 1, int(im.height * r) + 1), Image.LANCZOS)
            x0 = (im.width - W) // 2; y0 = (im.height - H) // 2
            _SCREEN = im.crop((x0, y0, x0 + W, y0 + H))
            os.makedirs(os.path.dirname(cache), exist_ok=True)
            _SCREEN.save(cache)
    return _SCREEN


def _screen_at(t):
    """Slow zoom/pan supaya layar tidak terasa foto diam."""
    s = screen_layer()
    if s is None:
        return None
    z = 1.0 + 0.045 * clamp((t - 7.0) / 2.1)
    w2, h2 = int(W * z), int(H * z)
    s2 = s.resize((w2, h2), Image.BILINEAR)
    x0 = (w2 - W) // 2 + int(10 * math.sin((t - 7.0) * 0.9))
    y0 = (h2 - H) // 2 + int(6 * math.cos((t - 7.0) * 0.7))
    return s2.crop((x0, y0, x0 + W, y0 + H))


def white_scene(t):
    base = 242 - 22 * np.clip(RN, 0, 1.2) ** 2
    img = np.repeat(base[..., None], 3, -1).astype(np.float32)
    g = ease_out((t - 7.1) / 1.8)
    if g > 0:
        sc_ = 0.55 + 0.45 * g
        rr = np.sqrt(((xx - 640) / 560) ** 2 + ((yy - 360) / 230) ** 2) / sc_
        a = 0.95 * np.exp(-rr ** 3) * (0.80 + 0.20 * NOISE) * min(1.0, g * 1.6)
        img = img * (1 - a[..., None]) + np.array([120, 14, 30], np.float32) * a[..., None]
    pil = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))

    # faint artboard grid so the canvas is never a blank white wall
    if t < 6.0:
        d0 = ImageDraw.Draw(pil)
        for gx in range(0, W, 80):
            d0.line((gx, 0, gx, H), fill=(228, 222, 226), width=1)
        for gy in range(0, H, 80):
            d0.line((0, gy, W, gy), fill=(228, 222, 226), width=1)
        d0.text((40, 34), "COMP 01  \u00b7  1280\u00d7720  \u00b7  60 FPS",
                font=fnt("Medium", 20), fill=(158, 148, 154))

    # Shot layar memakai WAKTU VIDEO (tv) supaya tepat di detik 7.0-9.0
    _tv = _CUR_TV if _CUR_TV is not None else t
    sc_a = clamp((_tv - 7.02) / 0.38) * (1 - clamp((_tv - 8.92) / 0.28))

    gg = ease_io((t - 7.1) / 1.4)
    col = tuple(int(lerp(28, 255, gg)) for _ in range(3))
    armuzz_word(pil, t, col, am=1 - sc_a)
    if sc_a < 0.6:
        pil = canvas_photos(pil, t)
    if sc_a < 0.55:
        pil = _canvas_fx(pil, t)
    if sc_a > 0.01:
        pil = Image.blend(pil, _screen_zoom(_tv), sc_a)
    return pil

def dark_scene(t):
    o = orb_level(t)
    img = BASE_DARK + ORB * o
    if T_ASM - 0.1 <= t < 22.0: img = img + particles_layer(t)
    # Beat pulse + sweeping scan so the X never looks frozen
    if T_ASM <= t < 21.0:
        _k = (t - T_ASM) % P
        img = img * (1.0 + 0.075 * math.exp(-_k * 6.0))
        _sw = ((t * 0.95) % 1.5) - 0.25
        _dd = (xx / W) * 0.65 + (yy / H) * 0.35
        # v11: sinar lebih tipis & lebih redup — versi lama (sigma 0.06, amp 110)
        # terbaca seperti "kabut" di sudut frame.
        _band = np.exp(-((_dd - _sw) / 0.042) ** 2)
        img = img + _band[..., None] * np.array([86, 20, 28], np.float32)
    pil = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
    # v11: tekstur wall 100 foto samar di belakang outro supaya tidak kosong
    _tv0 = _CUR_TV if _CUR_TV is not None else t
    if 21.0 <= _tv0 < 27.65:
        _oa = ease_out((_tv0 - 21.0) / 0.9) * (1 - ease_io((_tv0 - 27.0) / 0.55))
        if _oa > 0.01:
            _hz = Image.eval(haze_layer(), lambda v: int(v * 0.40))
            pil.paste(_hz, (0, 0), Image.new("L", (W, H), int(255 * 0.32 * _oa)))
    # ARMUZZ word fading
    if 9.3 <= t < 11.2: armuzz_word(pil, t, (255, 255, 255), am=1 - ease_io((t - 10.5) / 0.7))
    # Preview text (timeline scrub) — v9: updated tagline
    if 10.8 <= t < 15.1:
        am = 1 - ease_io((t - 14.3) / 0.7)
        # Centred in the scene canvas so the camera fly-through cannot clip
        # the first/last word at the frame edge.
        typed_text(pil, "Hi, I'm Armuzz", fnt("Medium", 30), (640, 250), (205, 170, 176), t, 10.8, 14, align="center", soft=3, rise=6, am=am)
        typed_text(pil, "Idea. Execute. Results,", serif(52), (640, 294), (255, 255, 255), t, 11.9, 14, align="center", soft=4, rise=8, am=am)
    # HERO IDENTITY — v11: blok lama ini DIHAPUS karena identity_overlay()
    # sekarang menggambar wordmark/kartu di waktu VIDEO. Dulu blok ini jalan
    # di waktu animasi sehingga muncul DOBEL "Armuzz" + X icon di detik 12-14.
    # Shockwave ring + flash at DROP
    if 15.15 <= t < 16.3:
        k = t - 15.15
        arr = np.asarray(pil, np.float32)
        ring = np.exp(-((RN * 640 - k * 1500) / 14) ** 2) * (1 - clamp(k / 1.0)) * 170
        flash = 90 * max(0.0, 1 - k / 0.25)
        arr = arr + ring[..., None] * np.array([1.0, 0.45, 0.5], np.float32) + flash
        pil = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
    # OUTRO + CTA — v9: updated text
    if t >= 21.10:
        # v11: fade-out digeser lebih awal supaya outro bersih sebelum QRIS
        fin = 1 - ease_io((t - 26.85) / 0.35)  # ~video 27.34-27.67
        f1, f2 = fnt("Medium", 34), serif_bold(56)
        tagline = "Idea. Execute. Results,"
        W2 = f2.getlength(tagline); x0 = (640 - W2 / 2)
        a_icon = ease_out((t - 21.8) / 0.8) * fin
        layer_paste(pil, ICON_X.resize((54, 54), Image.LANCZOS), (x0 - 6, 238), a_icon, blur=(1 - a_icon) * 8)
        # Retimed outro: everything readable by ~24.1s so the CTA gets ~3.5s
        # of screen time instead of the previous ~1.9s.
        typed_text(pil, "Hi, I'm Armuzz", f1, (x0 + 56, 244), (205, 170, 176), t, 21.16, 30, align="left", soft=3, rise=6, am=fin)
        typed_text(pil, tagline, f2, (x0, 290), (255, 255, 255), t, 21.52, 40, align="left", soft=5, rise=10, am=fin)
        typed_text(pil, "Special To You.", fnt("Medium", 32), (x0 + 4, 352), (255, 180, 190), t, 21.92, 55, align="left", soft=4, rise=8, am=fin)
        typed_text(pil, "Arya Musthofa Roja", fnt("Medium", 30), (x0 + 4, 400), (228, 198, 204), t, 22.22, 55, align="left", soft=3, rise=4, am=fin)
        # Contact block: location + TikTok + search (replaces the old URL/CTA)
        lb = ease_out((t - 22.72) / 0.5) * fin
        layer_paste(pil, LOC_L, (x0 - 2, 436), lb, blur=(1 - lb) * 6, rise=(1 - lb) * 8)
        cb = ease_out((t - 22.92) / 0.5) * fin
        layer_paste(pil, CONTACT_L, (x0 - 2, 484), cb, blur=(1 - cb) * 6, rise=(1 - cb) * 8)
        ca = ease_out((t - 23.28) / 0.55) * fin
        if ca > 0.01:
            _ps = 1.0 + 0.055 * math.sin(2 * math.pi * 1.15 * max(0.0, t - 23.45))
            _cl = CTA_L.resize((int(CTA_L.width * _ps), int(CTA_L.height * _ps)), Image.BILINEAR)
            layer_paste(pil, _cl,
                        (x0 - 24 - (_cl.width - CTA_L.width) / 2,
                         526 - (_cl.height - CTA_L.height) / 2),
                        ca, blur=(1 - ca) * 8, rise=(1 - ca) * 12)
        # slow light sweep so the outro never freezes
        _sw = ((t - 21.1) * 0.38) % 1.25 - 0.12
        _arr = np.asarray(pil, np.float32)
        _xs = np.arange(W, dtype=np.float32) / W
        _band = np.exp(-((_xs - _sw) / 0.13) ** 2)[None, :, None]
        _arr = _arr + _band * 42 * fin + np.exp(-((_xs - (1.12 - _sw)) / 0.13) ** 2)[None, :, None] * 18 * fin
        pil = Image.fromarray(np.clip(_arr, 0, 255).astype(np.uint8))
        # Cutout finale — Arya in UNSIQ blazer
        if t >= 21.70 and CUTOUT_FINAL is not None:
            cut_a = ease_out((t - 21.70) / 0.9) * fin
            if cut_a > 0.01:
                # Place on right side, breathing camera
                breath = 1 + 0.024 * math.sin(2 * math.pi * 0.38 * t)
                sway = 11 * math.sin(2 * math.pi * 0.19 * t)
                cw, ch = int(CUTOUT_FINAL.width * breath), int(CUTOUT_FINAL.height * breath)
                cf = CUTOUT_FINAL.resize((cw, ch), Image.LANCZOS)
                cx, cy = W - cw - 20 + sway, H - ch - 6
                # soft contact shadow so he does not look pasted/floating
                if cut_a > 0.05:
                    shw, shh = int(cw * 0.72), 26
                    sh = Image.new("RGBA", (shw, shh), (0, 0, 0, 0))
                    ImageDraw.Draw(sh).ellipse((0, 0, shw - 1, shh - 1), fill=(0, 0, 0, int(150 * cut_a)))
                    sh = sh.filter(ImageFilter.GaussianBlur(9))
                    pil.paste(sh, (int(cx + cw / 2 - shw / 2), H - shh + 4), sh)
                layer_paste(pil, cf, (cx, cy), cut_a, blur=(1 - cut_a) * 6)
    return pil

def scene_frame(t):
    if t < 9.3: return white_scene(t)
    if t < 10.5:
        a = ease_io((t - 9.3) / 1.2)
        return Image.blend(white_scene(t), dark_scene(t), a)
    return dark_scene(t)

# ================================================================= HOOK & CTA (v9)
HOOKMASK = np.exp(-(((yy - 345) / 170) ** 2))[..., None].astype(np.float32)
def _hook_layer():
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.text((W / 2, 258), "WHO IS", font=fnt("Black", 66), fill=(255, 255, 255, 255), anchor="mm")
    d.text((W / 2, 372), "ARMUZZ?", font=fnt("Black", 176), fill=(255, 58, 84, 255), anchor="mm")
    return L
HOOK_L = _hook_layer()

# HUD render tag
def _hud_layer():
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    f = fnt("Medium", 18)
    d.text((W - 20, 20), "RENDER 60FPS", font=f, fill=(255, 100, 112, 160), anchor="rt")
    d.text((W - 20, 44), "v9.0 // PURE PYTHON", font=fnt("Regular", 14), fill=(180, 180, 190, 120), anchor="rt")
    return L
HUD_L = _hud_layer()

def hook_overlay(fr, t):
    if t >= 2.5: return fr
    vis = ease_out(t / 0.12 + 0.2) * (1 - ease_io((t - 2.0) / 0.5))
    if vis <= 0.01: return fr
    rg = random.Random(int(t * 60) * 7 + 3)
    arr = np.asarray(fr, np.float32) * (1 - 0.6 * vis * HOOKMASK)
    fr = Image.fromarray(arr.astype(np.uint8))
    L = HOOK_L.copy()
    _burst = None
    # v11: satu glitch masuk yang SINGKAT & bersih (0-0.30s saja).
    # Glitch acak lama (`rg.random() < 0.09`) dibuang — itu yang bikin
    # kedip kotor di sekitar detik 2 dan merusak hook.
    if t < 0.30:
        e = 1.0 - clamp(t / 0.30)
        for _ in range(2):
            y0 = rg.randint(200, 470); hh = rg.randint(10, 30); dx = int(rg.randint(-26, 26) * e)
            strip = L.crop((0, y0, W, y0 + hh)); L.paste((0, 0, 0, 0), (0, y0, W, y0 + hh)); L.paste(strip, (dx, y0))
        a = L.getchannel("A"); sh = max(1, int(5 * e))
        for col, dxx in (((255, 26, 84), sh), ((0, 214, 255), -sh)):
            m = ImageChops.offset(a, dxx, 0).point(lambda v: int(v * 0.50 * e * vis))
            fr.paste(Image.new("RGB", (W, H), col), (0, 0), m)
    # v11.2: glitch teks ala v9 — burst periodik, bukan acak tiap frame.
    # 4 burst di 1.0-2.45 s; tiap burst ~3-4 frame dengan strip shift + RGB split.
    if 1.0 <= t < 2.45 and vis > 0.05:
        _ph = (t - 1.0) % 0.42
        if _ph < 0.075:
            _bi = int((t - 1.0) / 0.42)
            _rr = random.Random(7000 + _bi)
            _e = 1.0 - _ph / 0.075
            for _n in range(2):
                _y0 = _rr.randint(215, 425); _hh = _rr.randint(16, 42)
                _dx = int(_rr.choice([-1, 1]) * _rr.randint(7, 16) * _e)
                _st = L.crop((0, _y0, W, _y0 + _hh))
                L.paste((0, 0, 0, 0), (0, _y0, W, _y0 + _hh))
                L.paste(_st, (_dx, _y0))
            _aa = L.getchannel("A"); _sh = max(2, int(_rr.randint(10, 20) * _e))
            _burst = (_e, _sh)
    a = L.getchannel("A").point(lambda v: int(v * vis)); L.putalpha(a)
    fr.paste(L, (0, 0), L)
    # chromatic aberration DI ATAS teks supaya glitch-nya kebaca (ala v9)
    if _burst is not None:
        _e2, _sh2 = _burst
        _al = L.getchannel("A")
        for _col, _dxx, _op in (((0, 214, 255), -_sh2, 0.45), ((255, 26, 84), _sh2, 0.40)):
            _m2 = ImageChops.offset(_al, _dxx, 0).point(lambda v: int(v * _op * _e2 * vis))
            fr.paste(Image.new("RGB", (W, H), _col), (0, 0), _m2)
    # pita gelap tipis supaya dua baris bawah tetap terbaca di atas timeline
    if vis > 0.01:
        _arr0 = np.asarray(fr, np.float32)
        _band0 = np.exp(-(((yy - 484) / 54) ** 2))[..., None] * (0.62 * vis)
        fr = Image.fromarray(np.clip(_arr0 * (1 - _band0), 0, 255).astype(np.uint8))
    # v9 hook text
    typed_text(fr, "100% AURA. NO FAKE SMILE.", fnt("Bold", 32), (W / 2, 458), (255, 226, 230), t, 0.6, 30, soft=4, rise=8, am=vis)
    _f2 = fnt("Medium", 22)
    _txt2 = "FROM BEGINNER TO ENGINEER"
    _em_gap = 8
    _em_w = EMOJI_WINK.width + _em_gap
    typed_text(fr, _txt2, _f2, (W / 2 - _em_w / 2, 496), (255, 180, 195), t, 1.2, 28, soft=3, rise=6, am=vis)
    _em_a = clamp((t - 1.2) * 28 - len(_txt2))
    if _em_a > 0:
        _em_s = clamp((_em_a - 0.35) / 0.65)
        _em_ry = (1 - ease_out(_em_a)) * 6
        _asc, _ = _f2.getmetrics()
        _ex = int(W / 2 - _em_w / 2 + _f2.getlength(_txt2) / 2 + _em_gap)
        _ey = int(496 + (_asc - EMOJI_WINK.height) / 2 + _em_ry)
        layer_paste(fr, EMOJI_WINK, (_ex, _ey), _em_s * vis, blur=(1 - _em_s) * 2.5)
    # v11: emoji besar dihapus — di v10 dia menutupi panel "Effects & Presets"
    # dan membuat hook terlihat berantakan. Emoji kecil inline tetap ada.
    return fr

def _cta_layer():
    f = fnt("Bold", 25)
    txt = CTA_TEXT
    w = int(f.getlength(txt) + 56)
    L = Image.new("RGBA", (w + 40, 96), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    # Pulsing pill button
    d.rounded_rectangle((20, 24, 20 + w, 72), 24, fill=(255, 52, 78, 70), outline=(255, 96, 112, 255), width=2)
    d.text((20 + w / 2, 48), txt, font=f, fill=(255, 236, 240, 255), anchor="mm")
    return L
CTA_L = _cta_layer()

# Outro contact block (location / TikTok / search)
LOC_L = _seg_layer([("t", LOCATION_TEXT + "  "), ("e", "\U0001F1EE\U0001F1E9")], 27)
CONTACT_L = _seg_layer([("t", f"{TIKTOK_HANDLE}  (TikTok)   \u00b7   Search: {SEARCH_TEXT}")], 24,
                       color=(198, 168, 176))

BUILD_LOG_CHIP = make_chip("BUILD LOG  \u00b7  FLUTTER & UI-UX")


# ================================================================= IDENTITY SEGMEN (v11)
# Semua timing di sini berbasis WAKTU VIDEO (tv), karena warpmap memampatkan
# video 11.5-17.4s jadi ~0.14s waktu animasi — kalau pakai `t`, teks langsung
# hilang dan layar jadi kosong (bug v10 di detik 12-16).
_SCARD = None


def _plate(fr, a, cx=640, cy=330, rx=520, ry=210, strength=0.55):
    """Gelapkan area di belakang teks supaya tetap terbaca di atas partikel X."""
    if a <= 0.01:
        return fr
    arr = np.asarray(fr, np.float32)
    m = np.exp(-((((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2) * 1.6))[..., None]
    arr = arr * (1.0 - strength * a * m)
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))


def _editor_card():
    """Kartu 'build log' BESAR: layar VS Code + ARMUZZ di tengah + hiasan."""
    global _SCARD
    if _SCARD is None:
        s = screen_layer()
        if s is None:
            return None
        cw, chh = 840, 472
        sw, sh = s.size
        cwid = int(sw * 0.72)
        chgt = int(cwid / (cw / chh))
        y0 = max(0, (sh - chgt) // 2)
        shot = s.crop((0, y0, cwid, y0 + chgt)).resize((cw, chh), Image.LANCZOS).convert("RGBA")
        # gelapkan + pita gelap horizontal di tengah supaya ARMUZZ terbaca
        arr = np.asarray(shot.convert("RGB"), np.float32) * 0.84
        _b = np.exp(-(((np.arange(chh, dtype=np.float32)[:, None] - chh * 0.50) / (chh * 0.21)) ** 2))
        arr = arr * (1.0 - 0.66 * _b[..., None])
        shot = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")

        card = Image.new("RGBA", (cw + 48, chh + 74), (0, 0, 0, 0))
        g = Image.new("RGBA", card.size, (0, 0, 0, 0))
        ImageDraw.Draw(g).rounded_rectangle((10, 18, cw + 38, chh + 56), 18, fill=(255, 52, 78, 150))
        card.alpha_composite(g.filter(ImageFilter.GaussianBlur(16)))
        d = ImageDraw.Draw(card)
        d.rounded_rectangle((24, 32, 24 + cw, 32 + chh), 14, fill=(15, 12, 17, 255),
                            outline=(255, 86, 102, 235), width=2)
        card.paste(shot, (24, 32))
        d.rectangle((25, 33, 23 + cw, 55), fill=(22, 18, 24, 235))
        for i, c in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]):
            d.ellipse((38 + i * 18, 40, 48 + i * 18, 50), fill=c)
        d.text((24 + cw - 14, 44), "PREVIEW  \u00b7  1280\u00d7720", font=fnt("Medium", 13),
               fill=(160, 160, 172), anchor="rm")
        card.alpha_composite(make_chip("BUILD LOG  //  2026"), (40, 66))

        # ---- ARMUZZ tepat di tengah gambar (dengan shadow lembut)
        _ft = serif_bold(118)
        _tx = 24 + cw / 2.0
        _ty = 32 + chh / 2.0 + 6
        _tw = _ft.getlength("ARMUZZ")
        sh = Image.new("RGBA", (max(2, int(_tw) + 90), 190), (0, 0, 0, 0))
        ImageDraw.Draw(sh).text((sh.width / 2, 100), "ARMUZZ", font=_ft,
                                fill=(0, 0, 0, 200), anchor="mm")
        card.alpha_composite(sh.filter(ImageFilter.GaussianBlur(13)),
                             (int(_tx - sh.width / 2), int(_ty - 100)))
        d.text((_tx, _ty), "ARMUZZ", font=_ft, fill=(255, 255, 255, 255), anchor="mm")
        d.rectangle((_tx - 150, _ty + 54, _tx + 150, _ty + 58), fill=(255, 52, 78, 255))
        d.text((_tx, _ty + 82), "IDEA   \u00b7   EXECUTE   \u00b7   RESULTS", font=fnt("Bold", 20),
               fill=(255, 196, 206, 240), anchor="mm")

        # corner brackets tipis (aksen, bukan ramai)
        for (bx, by, sx_, sy_) in ((24, 32, 1, 1), (24 + cw, 32, -1, 1),
                                   (24, 32 + chh, 1, -1), (24 + cw, 32 + chh, -1, -1)):
            d.line((bx, by, bx + 34 * sx_, by), fill=(255, 86, 102, 255), width=3)
            d.line((bx, by, bx, by + 34 * sy_), fill=(255, 86, 102, 255), width=3)
        _SCARD = card
    return _SCARD


def identity_overlay(fr, tv):
    if tv < 11.50 or tv >= 16.80:
        return fr
    # --- FASE A: wordmark + tagline (11.50 - 14.48)
    # v11.2: teks detik 13 dipanjangkan sampai ~14.5 (dulu mati di 13.64)
    aA = clamp((tv - 11.50) / 0.40) * (1 - clamp((tv - 14.24) / 0.22))
    if aA > 0.01:
        fr = _plate(fr, aA, 640, 330, 480, 205, 0.52)
        ea = clamp((tv - 11.50) / 0.55)
        sc = 0.88 + 0.12 * ease_out(ea) + 0.03 * math.sin(math.pi * ea)
        tw_, th_ = int(BIG_TITLE.width * sc), int(BIG_TITLE.height * sc)
        tl = BIG_TITLE.resize((tw_, th_), Image.BILINEAR)
        tl.putalpha(tl.getchannel("A").point(lambda v: int(v * aA)))
        fr.paste(tl, (int(640 - tw_ / 2), int(236 - th_ / 2)), tl)
        typed_text(fr, "Idea. Execute. Results,", serif(46), (640, 358), (255, 255, 255),
                   tv, 11.95, 18, align="center", soft=4, rise=8, am=aA)
        typed_text(fr, "Hi, I'm Armuzz", fnt("Medium", 25), (640, 420), (208, 172, 180),
                   tv, 12.48, 22, align="center", soft=3, rise=5, am=aA)
        # Pills identitas mengisi bagian bawah supaya tidak kosong
        _tot = sum(c_.width for c_ in CHIPS) + 40 * (len(CHIPS) - 1)
        _xs = 640 - _tot / 2
        for i, c in enumerate(CHIPS):
            _ca = ease_out(clamp((tv - (12.70 + i * 0.12)) / 0.35)) * aA
            if _ca > 0.01:
                layer_paste(fr, c, (_xs, 492 - c.height / 2), _ca,
                            blur=(1 - _ca) * 8, rise=(1 - _ca) * 12)
            _xs += c.width + 40
    # --- FASE B: kartu editor BESAR (14.46 - 16.45) + ARMUZZ di TENGAH gambar
    aB = clamp((tv - 14.46) / 0.42) * (1 - clamp((tv - 16.15) / 0.30))
    card = _editor_card()
    if aB > 0.01 and card is not None:
        a = clamp((tv - 14.46) / 0.42)
        e = ease_out(a)
        sc = 0.78 + 0.22 * e + 0.05 * math.sin(math.pi * a) * (1 - a * 0.5)
        bob = 6 * math.sin(2 * math.pi * 0.40 * (tv - 14.46))
        rot = -2.4 + 1.8 * math.sin(2 * math.pi * 0.26 * (tv - 14.46))
        w2, h2 = int(card.width * sc), int(card.height * sc)
        im = card.resize((w2, h2), Image.BILINEAR).rotate(rot, expand=True, resample=Image.BICUBIC)
        im.putalpha(im.getchannel("A").point(lambda v: int(v * aB)))
        fr.paste(im, (int(640 - w2 / 2 + 10 * math.sin(2 * math.pi * 0.18 * (tv - 14.46))),
                      int(320 - h2 / 2 + bob)), im)
    return fr


# ================================================================= QRIS END-CARD (v11)
QRIS_SRC = "/storage/emulated/0/Download/Kode QRIS Arya Musthofa Gamers Dev, Digital & Kreatif.png"
_QRIS_L = None


def _qris_layer():
    """QRIS FULL poster — nama pemilik terlihat, QR tetap besar & tajam."""
    global _QRIS_L
    if _QRIS_L is None:
        src = QRIS_SRC
        if not os.path.exists(src):
            cand = [p for p in glob_paths() if "qris" in os.path.basename(p).lower()]
            src = cand[0] if cand else None
        if not src or not os.path.exists(src):
            return None
        try:
            poster = Image.open(src).convert("RGB")
        except Exception:
            return None
        ph_h = 640
        ph_w = int(poster.width * ph_h / poster.height)
        poster = poster.resize((ph_w, ph_h), Image.LANCZOS)
        pad = 10
        w, h = ph_w + pad * 2, ph_h + pad * 2
        card = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        g = Image.new("RGBA", card.size, (0, 0, 0, 0))
        ImageDraw.Draw(g).rounded_rectangle((3, 3, w - 3, h - 3), 16, fill=(255, 52, 78, 150))
        card.alpha_composite(g.filter(ImageFilter.GaussianBlur(13)))
        d = ImageDraw.Draw(card)
        d.rounded_rectangle((pad - 3, pad - 3, w - pad + 3, h - pad + 3), 12,
                            fill=(255, 255, 255, 255))
        pm = Image.new("L", (ph_w, ph_h), 0)
        ImageDraw.Draw(pm).rounded_rectangle((0, 0, ph_w - 1, ph_h - 1), 10, fill=255)
        card.paste(poster, (pad, pad), pm)
        _QRIS_L = card
    return _QRIS_L


def glob_paths():
    out = []
    for root in ("/storage/emulated/0/Download", "/storage/emulated/0/Documents"):
        try:
            for f in os.listdir(root):
                if f.lower().endswith(".png"):
                    out.append(os.path.join(root, f))
        except Exception:
            pass
    return out


def qris_overlay(fr, tv):
    if tv < 27.58 or tv >= 29.46:
        return fr
    card = _qris_layer()
    if card is None:
        return fr
    vin = clamp((tv - 27.58) / 0.45)
    a = vin * (1 - clamp((tv - 29.12) / 0.30))
    if a <= 0.01:
        return fr
    if vin > 0.001:
        fr = Image.blend(fr, Image.new("RGB", (W, H), (8, 6, 9)), 0.86 * vin)
    a_in = clamp((tv - 27.58) / 0.5)
    e = ease_out(a_in)
    sc = (0.84 + 0.16 * e + 0.035 * math.sin(math.pi * a_in)) * (1 - 0.02 * clamp((tv - 29.0) / 0.4))
    w2, h2 = int(card.width * sc), int(card.height * sc)
    im = card.resize((w2, h2), Image.BILINEAR)
    im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
    cy = 338 + 5 * math.sin(2 * math.pi * 0.5 * (tv - 27.58))
    fr.paste(im, (int(640 - w2 / 2), int(cy - h2 / 2)), im)
    # caption kecil di bawah poster (opsional, tidak memaksa)
    _ca = a * clamp((tv - 27.70) / 0.25)
    if _ca > 0.01:
        typed_text(fr, "QRIS  \u00b7  opsional, tanpa paksaan", fnt("Medium", 18),
                   (640, 686), (198, 158, 166), tv, 27.70, 45, align="center",
                   soft=2, rise=3, am=_ca)
    return fr

# ================================================================= PHOTO CARDS (v9: 5 real photos)
def _load_ref(name):
    """Load a reference photo with EXIF transpose"""
    path = os.path.join(REFS, name)
    if not os.path.exists(path):
        # Fallback: try with quotes stripped
        for f in os.listdir(REFS):
            if name.replace("'", "") in f.replace("'", ""):
                path = os.path.join(REFS, f)
                break
    img = Image.open(path).convert("RGBA")
    img = ImageOps.exif_transpose(img)
    return img

def _photo_card(photo, tag, card_w=268, card_h=330):
    """Build a polaroid-style card with photo and tag"""
    pw = card_w - 32
    card = Image.new("RGBA", (card_w + 60, card_h + 60), (0, 0, 0, 0))
    # Red glow behind
    glow = Image.new("RGBA", card.size, (0, 0, 0, 0))
    ImageDraw.Draw(glow).rounded_rectangle((30, 30, 30 + card_w, 30 + card_h), 8, fill=(255, 52, 78, 210))
    card.alpha_composite(glow.filter(ImageFilter.GaussianBlur(14)))
    # Card body
    d = ImageDraw.Draw(card)
    d.rounded_rectangle((30, 30, 30 + card_w, 30 + card_h), 8, fill=(20, 18, 22, 240))
    # Dark glass effect
    d.rounded_rectangle((30 + 16, 30 + 16, 30 + 16 + pw, 30 + 16 + pw), 6, fill=(30, 28, 34, 255))
    # Photo — fit to square
    crop = photo.copy()
    cw, ch = crop.size
    if cw > ch:
        x0 = (cw - ch) // 2; crop = crop.crop((x0, 0, x0 + ch, ch))
    elif ch > cw:
        y0 = (ch - cw) // 2; crop = crop.crop((0, y0, cw, y0 + cw))
    crop = crop.resize((pw, pw), Image.LANCZOS)
    card.paste(crop, (30 + 16, 30 + 16), crop if crop.mode == "RGBA" else None)
    # Tag text — drawn as a band over the photo's lower edge so overlapping
    # cards can never cover the label (previously the top-left tag was hidden).
    f = fnt("Medium", 19)
    while f.size > 12 and f.getlength(tag) > pw - 18:
        f = fnt("Medium", f.size - 1)
    d = ImageDraw.Draw(card)
    band_top = 30 + 16 + pw - 38
    d.rectangle((30 + 16, band_top, 30 + 16 + pw, 30 + 16 + pw), fill=(10, 10, 12, 215))
    d.text((30 + 16 + pw / 2, band_top + 19), tag, font=f, fill=(255, 226, 230, 255), anchor="mm")
    return card

def _build_v9_cards():
    """Build 5 real-life proof cards from references"""
    cards = []
    card_data = [
        ("IMG_20260113_084345_037.jpg", "TECH // FLUTTER & UI-UX"),
        ("890.jpg",                     "DIENG CYBER \u2022 SANGAT BAIK"),
        ("IMG_20260420_140403_895.jpg",  "INFORMATICS \u2022 UNSIQ"),
        ("UMC (451 of 562).jpg",        "ON STAGE \u2022 SPEAKER"),
        ("UMC (193 of 225).jpg",        "NOT JUST BEHIND A SCREEN."),
    ]
    for fname, tag in card_data:
        try:
            photo = _load_ref(fname)
            cards.append(_photo_card(photo, tag))
        except Exception as e:
            print(f"Warning: Could not load {fname}: {e}", file=sys.stderr)
            # Fallback: gradient card
            grad = Image.new("RGBA", (268, 268), (40, 8, 18, 255))
            cards.append(_photo_card(grad, tag))
    return cards

CARDS = _build_v9_cards()


# ================================================================= FOTO DI DALAM KANVAS
# v11: foto referensi tidak lagi "dipin" di tepi frame. Mereka terbang MASUK
# ke dalam kanvas putih (koordinat kanvas 1280x720) satu per satu, jadi ikut
# kamera/zoom kanvas dan tidak terlihat melayang di luar layar.
_CPH = None
CP_PLAN = [
    (3.55, (118, 140), (-320, -60), -7.0),
    (4.15, (962, 140), ( 320, -60),  6.0),
    (4.75, (160, 438), (-340,  70),  5.0),
    (5.35, (940, 438), ( 340,  70), -6.0),
]


def _canvas_photo_cards():
    global _CPH
    if _CPH is None:
        picks = [
            ("IMG_20260113_084345_037.jpg", "FLUTTER", "UI-UX"),
            ("890.jpg",                     "DIENG",   "CYBER"),
            ("IMG_20260420_140403_895.jpg", "UNSIQ",   "INFORMATICS"),
            ("UMC (451 of 562).jpg",        "STAGE",   "SPEAKER"),
        ]
        cards = []
        for name, tag, sub in picks:
            try:
                ph = _load_ref(name)
            except Exception:
                continue
            s = min(ph.size)
            ph = ph.crop(((ph.width - s) // 2, (ph.height - s) // 2,
                          (ph.width + s) // 2, (ph.height + s) // 2)).resize((176, 176), Image.LANCZOS)
            card = Image.new("RGBA", (216, 264), (0, 0, 0, 0))
            sh = Image.new("RGBA", card.size, (0, 0, 0, 0))
            ImageDraw.Draw(sh).rounded_rectangle((10, 14, 210, 258), 10, fill=(0, 0, 0, 130))
            card.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)))
            d = ImageDraw.Draw(card)
            d.rounded_rectangle((8, 8, 208, 256), 10, fill=(250, 247, 245, 255))
            card.paste(ph, (20, 20))
            d.text((108, 212), tag, font=fnt("Bold", 16), fill=(38, 26, 30, 255), anchor="mm")
            d.text((108, 234), sub, font=fnt("Medium", 13), fill=(150, 120, 128, 255), anchor="mm")
            cards.append(card)
        _CPH = cards
    return _CPH


def canvas_photos(pil, t):
    cards = _canvas_photo_cards()
    if not cards:
        return pil
    for i, card in enumerate(cards):
        if i >= len(CP_PLAN):
            break
        t0, (x, y), (ox, oy), rot0 = CP_PLAN[i]
        a = clamp((t - t0) / 0.55)
        if a <= 0.001:
            continue
        e = ease_out(a)
        sc = 0.72 + 0.28 * e + 0.06 * math.sin(math.pi * a) * (1 - a)
        cx = x + ox * (1 - e)
        cy = y + oy * (1 - e) - 14 * math.sin(math.pi * a) * (1 - a) + 3.5 * math.sin(t * 1.5 + i * 1.4)
        rot = rot0 * (1 - e) + 2.2 * math.sin(t * 1.1 + i * 1.7)
        w2, h2 = max(2, int(card.width * sc)), max(2, int(card.height * sc))
        im = card.resize((w2, h2), Image.BILINEAR).rotate(rot, expand=True, resample=Image.BICUBIC)
        im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
        pil.paste(im, (int(cx - im.width / 2), int(cy - im.height / 2)), im)
    return pil

# ================================================================= 100-PHOTO WALL
# Every image in references/AssetsReferences (100 files) is tiled into a
# 10x10 mosaic so they all appear inside the frame at once.
_WALL = None
_DIAG = None


def _build_wall():
    names = sorted(f for f in os.listdir(REFS)
                   if f.lower().endswith((".jpg", ".jpeg", ".png")))[:100]
    cols = rows = 10
    cw, ch = W // cols, H // rows
    mosaic = Image.new("RGB", (W, H), (14, 8, 11))
    for i, n in enumerate(names):
        try:
            im = ImageOps.exif_transpose(Image.open(os.path.join(REFS, n)).convert("RGB"))
            r = max(cw / im.width, ch / im.height)
            im = im.resize((int(im.width * r) + 1, int(im.height * r) + 1), Image.BILINEAR)
            x0 = (im.width - cw) // 2; y0 = (im.height - ch) // 2
            im = im.crop((x0, y0, x0 + cw, y0 + ch))
        except Exception:
            im = Image.new("RGB", (cw, ch), (40, 18, 24))
        mosaic.paste(im, ((i % cols) * cw, (i // cols) * ch))
    d = ImageDraw.Draw(mosaic)
    for c in range(1, cols):
        d.line((c * cw, 0, c * cw, H), fill=(10, 6, 8), width=2)
    for rr in range(1, rows):
        d.line((0, rr * ch, W, rr * ch), fill=(10, 6, 8), width=2)
    return mosaic


def wall_layer():
    global _WALL
    if _WALL is None:
        p = os.path.join(HERE, "scratch", "wall_100_v10.png")
        if os.path.exists(p):
            _WALL = Image.open(p).convert("RGB")
        else:
            os.makedirs(os.path.dirname(p), exist_ok=True)
            _WALL = _build_wall()
            _WALL.save(p)
            print(f"wall built: {p}", file=sys.stderr)
    return _WALL


_HAZE = None
_PINS = None


def haze_layer():
    global _HAZE
    if _HAZE is None:
        _HAZE = wall_layer().filter(ImageFilter.GaussianBlur(18))
    return _HAZE


def photo_haze(fr, a):
    """120 foto sebagai tekstur latar tipis (hook & identity)."""
    if a <= 0.01:
        return fr
    fr.paste(haze_layer(), (0, 0), Image.new("L", (W, H), int(255 * a)))
    return fr


def _pin_tiles():
    global _PINS
    if _PINS is None:
        wl = wall_layer()
        cw, ch = W // 10, H // 10
        picks = [(1, 1), (8, 1), (2, 7), (7, 7), (4, 4), (5, 2)]
        out = []
        for (c, r) in picks:
            tile = wl.crop((c * cw, r * ch, (c + 1) * cw, (r + 1) * ch)).resize((120, 120), Image.LANCZOS)
            card = Image.new("RGBA", (132, 132), (0, 0, 0, 0))
            d = ImageDraw.Draw(card)
            d.rounded_rectangle((0, 0, 131, 131), 8, fill=(16, 10, 14, 225),
                                outline=(255, 120, 136, 170), width=1)
            card.paste(tile, (6, 6))
            out.append(card)
        _PINS = out
    return _PINS


PIN_POS = [(24, 24), (W - 156, 24), (24, H - 156), (W - 156, H - 156),
           (W - 156, H // 2 - 66), (24, H // 2 - 66)]


def pinned_photos(fr, t):
    """Thumbnail referensi yang 'dipin' di tepi frame saat editor berjalan."""
    if 6.85 <= t <= 9.15:      # jangan menutupi shot layar VS Code
        return fr
    a = ease_out((t - 3.0) / 0.6) * (1 - ease_io((t - 8.6) / 0.5))
    # sembunyikan pin saat layar VS Code tampil (6.9-9.1s) supaya tidak menutupi
    a *= (1 - clamp((t - 6.9) / 0.35))
    if a <= 0.01:
        return fr
    tiles = _pin_tiles()
    for i, (x, y) in enumerate(PIN_POS):
        bob = 4 * math.sin(t * 1.3 + i * 1.7)
        layer_paste(fr, tiles[i], (x, y + bob), a * 0.55)
    return fr


def _diag_mask():
    global _DIAG
    if _DIAG is None:
        yy2, xx2 = np.mgrid[0:H, 0:W].astype(np.float32)
        _DIAG = (xx2 / W) * 0.55 + (yy2 / H) * 0.45
    return _DIAG


def wall_overlay(fr, tv):
    """10x10 photo wall (all 100 reference images) with a diagonal reveal."""
    if tv < 16.32 or tv >= 21.05:
        return fr
    a = ease_out((tv - 16.32) / 0.45) * (1 - ease_io((tv - 20.75) / 0.30))
    if a <= 0.01:
        return fr
    zoom = 1.0 + 0.12 * ease_io((tv - 16.32) / 4.73)
    w2, h2 = int(W * zoom), int(H * zoom)
    wall = wall_layer().resize((w2, h2), Image.BILINEAR)
    x0 = (w2 - W) // 2; y0 = (h2 - H) // 2
    wall = wall.crop((x0, y0, x0 + W, y0 + H))
    wall = Image.eval(wall, lambda v: int(v * 0.70))
    prog = clamp((tv - 16.32) / 0.80)
    # IRIS reveal (bukan fade): X membuka jadi 100 foto dari tengah
    _rr = np.sqrt((xx - W / 2) ** 2 + (yy - H * 0.46) ** 2) / (0.78 * W)
    _rad = 0.04 + prog * 1.25
    m = np.clip((_rad - _rr) / 0.09, 0, 1) * a
    fr.paste(wall, (0, 0), Image.fromarray((m * 255).astype(np.uint8)))
    return fr


WALL_CHIP = make_chip("100 FRAMES  //  ONE JOURNEY")
# 5 card positions: 4 corners + center hero
CARD_POS = [(196, 220), (1046, 240), (196, 486), (1054, 505), (620, 350)]
CARD_ROT = [-7, 6, 5, -6, 0]
CARD_SCALE = [1.0, 1.0, 1.0, 1.0, 1.25]  # center card is bigger

def cards_overlay(fr, tv):
    out = fr
    for ft in FLASH_T:
        a = tv - ft
        if 0 <= a < 0.16:
            v = int(130 * (1 - a / 0.16))
            out = ImageChops.add(out, Image.new("RGB", (W, H), (v, v, v)))
    for i, t0 in enumerate(CARD_T):
        a = tv - t0
        if a < 0: continue
        e = ease_out(a / 0.09)
        ex = ease_in((tv - EXIT_V) / 0.35)
        if ex >= 1: continue
        base_sc = CARD_SCALE[i] if i < len(CARD_SCALE) else 1.0
        pop = 1 + 0.55 * (1 - e) + 0.06 * math.sin(math.pi * clamp(a / 0.18))
        sc_ = base_sc * pop * (1 - 0.25 * ex)
        rot = (CARD_ROT[i] if i < len(CARD_ROT) else 0) * (1 + 0.7 * (1 - e)) + ex * (CARD_ROT[i] if i < len(CARD_ROT) else 0) * 2
        c = CARDS[i] if i < len(CARDS) else CARDS[0]
        im = c.resize((int(c.width * sc_), int(c.height * sc_)), Image.BILINEAR).rotate(rot, expand=True, resample=Image.BICUBIC)
        im.putalpha(im.getchannel("A").point(lambda v, k=e * (1 - ex): int(v * k)))
        x, y = CARD_POS[i] if i < len(CARD_POS) else (640, 360)
        dx = ex * (-1 if x < W / 2 else 1) * 260
        bob = 3 * math.sin(tv * 2.2 + i) if a > 0.3 else 0
        out.paste(im, (int(x + dx - im.width / 2), int(y + bob - im.height / 2)), im)
    return out

# ================================================================= CUTOUT FINALE
def _load_cutout_finale():
    """Load the UNSIQ blazer cutout for outro"""
    path = os.path.join(REFS, "IMG_20260826_114347_061.png")
    if not os.path.exists(path):
        return None
    im = Image.open(path).convert("RGBA")
    im = ImageOps.exif_transpose(im)
    # Remove the hard white fringe from the background removal
    im = _clean_cutout(im, erode_px=2)
    # Resize to fit right side of frame
    target_h = int(H * 0.75)
    ratio = target_h / im.height
    im = im.resize((int(im.width * ratio), target_h), Image.LANCZOS)
    # Add subtle red rim glow
    alpha = im.getchannel("A")
    glow = alpha.filter(ImageFilter.GaussianBlur(8))
    glow_layer = Image.new("RGBA", im.size, (255, 52, 78, 0))
    glow_alpha = glow.point(lambda v: min(255, int(v * 0.4)))
    glow_layer.putalpha(glow_alpha)
    result = Image.alpha_composite(glow_layer, im)
    return result

CUTOUT_FINAL = _load_cutout_finale()

# ================================================================= SHEET DYNAMIC + FRAME
def blend_rect(img, box, color, alpha):
    w, h = box[2] - box[0], box[3] - box[1]
    if w <= 0 or h <= 0: return
    img.paste(color, box, Image.new("L", (w, h), int(255 * alpha)))

def sheet_for(t):
    im = STATIC.copy(); d = ImageDraw.Draw(im)
    im.paste(scene_frame(t), (540, 130))
    sel, hov = active_tool(t)
    if hov is not None and hov != sel:
        blend_rect(im, (tx(hov) - 36, 46, tx(hov) + 36, 96), (255, 255, 255), 0.10)
    if sel is not None:
        blend_rect(im, (tx(sel) - 36, 46, tx(sel) + 36, 96), RED, 0.55)
        d.rounded_rectangle((tx(sel) - 36, 46, tx(sel) + 36, 96), 8, outline=RED, width=3)
    if t >= LAND[5]:
        blend_rect(im, (1850, 340, 2550, 394), RED, 0.35)
        d.rectangle((1850, 340, 1856, 394), fill=RED)
        d.rounded_rectangle((1870 + 2 * 70, 170, 1920 + 2 * 70, 210), 8, fill=RED)
        d.polygon([(2022, 180), (2022, 200), (2038, 190)], fill=(255, 255, 255))
    px = play_x(t); ct = (px - 540) / PXS
    for i, row in enumerate(DIAMONDS):
        for s in row:
            xx_ = 540 + s * PXS; yy_ = row_y(i) + 34; lit = px >= xx_
            d.polygon([(xx_, yy_ - 9), (xx_ + 9, yy_), (xx_, yy_ + 9), (xx_ - 9, yy_)],
                      fill=(255, 120, 132) if lit else (80, 80, 92))
    d.line((px, 925, px, 1420), fill=(255, 92, 112), width=3)
    d.polygon([(px - 12, 905), (px + 12, 905), (px + 12, 925), (px, 940), (px - 12, 925)], fill=(255, 92, 112))
    d.text((1180, 868), f"0:00:{int(ct):02d}:{int((ct % 1) * 60):02d}", font=fnt("Medium", 26), fill=(232, 232, 238), anchor="mm")
    return im

yb, xb = np.mgrid[0:H, 0:W].astype(np.float32)
rb = np.sqrt(((xb - 640) / 900) ** 2 + ((yb - 330) / 600) ** 2)
gb = np.clip(1 - rb, 0, 1) ** 2
BG = Image.fromarray(np.stack([8 + 34 * gb, 5 + 8 * gb, 7 + 13 * gb], -1).astype(np.uint8))
DUST = [(random.random() * W, random.random() * H, random.uniform(1, 3), random.uniform(6, 22)) for _ in range(90)]
grng = np.random.default_rng(5)

def post(frame):
    small = frame.resize((320, 180), Image.BILINEAR).point(lambda v: max(0, v - 165) * 1.5)
    bloom = small.filter(ImageFilter.GaussianBlur(6)).resize((W, H), Image.BILINEAR)
    frame = ImageChops.add(frame, bloom)
    a = np.asarray(frame, np.float32) * VIGN + grng.normal(0, 2.0, (H, W, 1)).astype(np.float32)
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

def world_frame(t):
    cam = make_cam(t)
    fr = BG.copy(); dd = ImageDraw.Draw(fr)
    for (x, y, r, sp) in DUST:
        yy_ = (y - t * sp) % H; c = 60 + int(40 * math.sin(t + x))
        dd.ellipse((x - r/2, yy_ - r/2, x + r/2, yy_ + r/2), fill=(c, int(c * .55), int(c * .6)))
    wp = warp_sheet(sheet_for(t), cam); fr.paste(wp, (0, 0), wp)
    mx, my, h, sx, sy, al = mascot_state(t)
    if al > 0.01:
        u, v, sc, zc = cam.proj(mx, my)
        sx = 1 + (sx - 1) * 0.78; sy = 1 + (sy - 1) * 0.78
        scale = 0.5 * sc
        spr = MASCOT[0]
        w_, h_ = max(2, int(SPR_W * scale * sx * al)), max(2, int(SPR_H * scale * sy * al))
        im = spr.resize((w_, h_), Image.BILINEAR)
        ax, ay = ANCH[0] / SPR_W * w_, ANCH[1] / SPR_H * h_
        vy = v - h * sc
        sh = Image.new("RGBA", (int(300 * scale) + 4, int(36 * scale) + 4), (0, 0, 0, 0))
        ImageDraw.Draw(sh).ellipse((0, 0, sh.width - 1, sh.height - 1), fill=(0, 0, 0, int(110 * (1 - clamp(h / 300) * .7))))
        fr.paste(sh, (int(u - sh.width / 2), int(v - sh.height / 2)), sh)
        # Keep the head inside the frame instead of slicing it at the top edge.
        py = int(vy - ay)
        if py < 2:
            py = 2
        fr.paste(im, (int(u - ax), py), im)
    return fr

# ================================================================= MOTION BLUR (adaptive sub-frame)
def _is_fast_motion(t):
    """Check if current time is in a fast-motion segment"""
    fast_ranges = [
        (2.1, 14.8),    # camera fly-through
        (15.0, 15.7),   # drop shockwave
        (17.3, 20.1),   # card gallery hits
        (29.34, 30.0),  # loop collapse
    ]
    for a, b in fast_ranges:
        if a <= t <= b: return True
    return False

def render_frame_blur(t, tv_val=None):
    """Render with adaptive temporal motion blur (3 sub-samples)"""
    tv_val = t if tv_val is None else tv_val
    if _is_fast_motion(t):
        dt = 1.0 / FPS
        weights = [0.22, 0.56, 0.22]
        offsets = [-0.36 * dt, 0, 0.36 * dt]
        frames = []
        for off in offsets:
            t_sub = max(0, min(t + off, DUR - 0.001))
            tv_sub = max(0, min(tv_val + off, DUR - 0.001))
            frames.append(np.asarray(_render_single(t_sub, tv_sub), np.float32))
        blended = frames[0] * weights[0] + frames[1] * weights[1] + frames[2] * weights[2]
        return Image.fromarray(np.clip(blended, 0, 255).astype(np.uint8))
    return _render_single(t, tv_val)

def _render_single(t, tv=None):
    """Render a single frame without motion blur"""
    global _CUR_TV
    tv = t if tv is None else tv
    _CUR_TV = tv
    if t >= 15.3:
        fr = scene_frame(t)
    elif t >= 15.0:
        a = (t - 15.0) / 0.3
        fr = Image.blend(world_frame(t), scene_frame(t), a)
    else:
        fr = world_frame(t)
    # Camera shake at drop
    if 15.2 <= t < 15.7:
        k = (t - 15.2) / 0.5; amp = 14 * (1 - k) ** 2
        fr = ImageChops.offset(fr, int(amp * math.sin(k * 40)), int(amp * math.cos(k * 33)))
    # X hold: gerak WAJIB berbasis waktu VIDEO (tv), karena warpmap
    # memampatkan 13.6-17.4s video jadi ~0.14s waktu animasi.
    # v11: zoom in/out multi-fase + pan supaya detik 11+ tidak monoton.
    if 11.46 <= tv < 21.06:
        _k = tv - 11.46
        if tv < 14.00:                                   # push-in identitas
            _z = 1.00 + 0.13 * ease_io((tv - 11.46) / 2.54)
        elif tv < 16.40:                                 # pull-back ke kartu editor
            _z = 1.13 - 0.09 * ease_io((tv - 14.00) / 2.40)
        elif tv < 19.60:                                 # push-in wall kartu
            _z = 1.04 + 0.075 * ease_io((tv - 16.40) / 3.20)
        else:                                            # pull-out outro
            _z = 1.115 - 0.115 * ease_io((tv - 19.60) / 1.46)
        _z += 0.012 * math.sin(2 * math.pi * 0.50 * _k)
        _w2, _h2 = int(W * _z), int(H * _z)
        _im = fr.resize((_w2, _h2), Image.BILINEAR)
        _px = 34 * math.sin(2 * math.pi * 0.16 * _k)
        _py = 20 * math.cos(2 * math.pi * 0.13 * _k)
        _x0 = (_w2 - W) // 2 + int(_px); _y0 = (_h2 - H) // 2 + int(_py)
        _x0 = max(0, min(_x0, _w2 - W)); _y0 = max(0, min(_y0, _h2 - H))
        fr = _im.crop((_x0, _y0, _x0 + W, _y0 + H))
        # beat pulse + light sweep, juga berbasis tv
        _arr = np.asarray(fr, np.float32)
        _ph = ((tv - 11.464) % 0.2716) / 0.2716
        _arr = _arr * (1.0 + 0.085 * math.exp(-(_ph * 0.2716 / 0.06) ** 2))
        _sw = ((tv * 0.55) % 1.6) - 0.3
        _xs = np.arange(W, dtype=np.float32) / W
        _b = np.exp(-((_xs - _sw) / 0.11) ** 2)[None, :, None]
        fr = Image.fromarray(np.clip(_arr + _b * 26, 0, 255).astype(np.uint8))
    # Teks & kartu identitas (berbasis tv, bukan t)
    fr = identity_overlay(fr, tv)
    # v11: "kabut" di detik 1-2 DIHAPUS total (tidak masuk akal & bikin hook
    # terlihat kotor). Haze hanya tersisa sedikit di transisi identitas.
    if 9.6 <= tv < 12.3:
        fr = photo_haze(fr, 0.10 * (1 - ease_io((tv - 11.5) / 0.7)))
    # Ken Burns outro (basis tv) supaya tidak terasa berhenti
    if tv >= 21.0:
        _k = tv - 21.0
        _z = 1.0 + 0.085 * ease_io(_k / 8.5) + 0.012 * math.sin(2 * math.pi * 0.3 * _k)
        _w2, _h2 = int(W * _z), int(H * _z)
        _im2 = fr.resize((_w2, _h2), Image.BILINEAR)
        _px2 = int(16 * math.sin(2 * math.pi * 0.085 * _k))
        _py2 = int(9 * math.cos(2 * math.pi * 0.065 * _k))
        _x2 = max(0, min((_w2 - W) // 2 + _px2, _w2 - W))
        _y2 = max(0, min((_h2 - H) // 2 + _py2, _h2 - H))
        fr = _im2.crop((_x2, _y2, _x2 + W, _y2 + H))
    # v11: pinned_photos (foto di tepi frame) DIHAPUS — foto sekarang ada
    # di dalam kanvas lewat canvas_photos().
    # glitch cut into the drop (not a fade)
    if 15.02 <= t < 15.24:
        _k = (t - 15.02) / 0.22
        _sh = int(12 * (1 - _k))
        if _sh > 0:
            _a = np.asarray(fr, np.int16).copy()
            _a[..., 0] = np.roll(_a[..., 0], _sh, axis=1)
            _a[..., 2] = np.roll(_a[..., 2], -_sh, axis=1)
            fr = Image.fromarray(np.clip(_a, 0, 255).astype(np.uint8))
    fr = hook_overlay(fr, t)
    # v11: hook punch-in (dorongan halus 0-0.30s) — memperkuat hook tanpa glitch
    if tv < 0.34:
        _pz = 1.0 + 0.065 * (1 - ease_out(tv / 0.34))
        _pw, _ph = int(W * _pz), int(H * _pz)
        _pi = fr.resize((_pw, _ph), Image.BILINEAR)
        _pcx = (_pw - W) // 2; _pcy = (_ph - H) // 2
        fr = _pi.crop((_pcx, _pcy, _pcx + W, _pcy + H))
    # Early readable caption during the fly-through
    if 3.2 <= t < 9.2:
        _a = ease_out((t - 3.2) / 0.5) * (1 - ease_io((t - 8.65) / 0.55))
        layer_paste(fr, OPEN_CHIP, (42, H - 108), _a, rise=(1 - _a) * 12)
    fr = wall_overlay(fr, tv)
    if 16.9 <= tv < 20.6:
        _wa = ease_out((tv - 16.9) / 0.30) * (1 - ease_io((tv - 20.15) / 0.35))
        if _wa > 0.01:
            layer_paste(fr, WALL_CHIP, (640 - WALL_CHIP.width / 2, 24), _wa, rise=(1 - _wa) * 10)
    fr = cards_overlay(fr, tv)
    f = post(fr)
    # QRIS end-card digambar SETELAH post supaya QR tetap tajam & bisa discan
    f = qris_overlay(f, tv)
    # v11.1: fade-in mulai dari HITAM PENUH -> frame 0 identik dengan frame akhir
    # (loop piksel-identik; sebelumnya frame 0 masih 65% terlihat)
    if tv < 0.18:
        f = Image.blend(Image.new("RGB", (W, H), (0, 0, 0)), f, ease_out(tv / 0.18))
    # v11: loop bridge dipindah ke 29.34-30.0 (QRIS sempat tampil penuh)
    if tv > 29.34:
        fade = ease_io((tv - 29.34) / 0.66)
        f = Image.blend(f, Image.new("RGB", (W, H), (0, 0, 0)), fade)
    # 3 frame terakhir dipaksa hitam murni -> loop_diff ~ 0
    if tv >= 29.95:
        f = Image.new("RGB", (W, H), (0, 0, 0))
    return f

def render_frame(t, tv=None):
    return render_frame_blur(t, tv)

# ================================================================= MAIN
if __name__ == "__main__":
    mode = sys.argv[1]

    # Check for portrait mode
    if "portrait" in sys.argv:
        PORTRAIT = True
        W, H = 1080, 1920
        print("Portrait mode: 1080x1920", flush=True)
        # Would need to rebuild static layers, grids etc for portrait
        # For now, render landscape and let FFmpeg handle the crop/pad

    if mode == "still":
        stills_dir = os.path.join(HERE, "stills")
        os.makedirs(stills_dir, exist_ok=True)
        for s in sys.argv[2:]:
            if s == "portrait": continue
            ts = float(s)
            render_frame(ot(ts), ts).save(os.path.join(stills_dir, f"v{ts:05.2f}.png"))
            print(f"Still saved: t={ts}", flush=True)
        print("stills done")
    elif mode == "chunk":
        a, b, out = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
        pr = subprocess.Popen(
            ["ffmpeg", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
             "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
             "-c:v", "libx264", "-preset", "veryfast", "-crf", "16",
             "-pix_fmt", "yuv420p", "-g", "60", out],
            stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)
        for i in range(a, b):
            pr.stdin.write(render_frame(ot(i / FPS), i / FPS).tobytes())
            if i % 60 == 0: print(f"chunk {a}-{b}: {i-a}/{b-a}", flush=True)
        pr.stdin.close(); pr.wait()
        print(f"chunk done {a} {b}")
    elif mode == "video":
        out = sys.argv[2]
        pr = subprocess.Popen(
            ["ffmpeg", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
             "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
             "-c:v", "libx264",  "-preset", "medium", "-crf", "18",
             "-pix_fmt", "yuv420p", "-movflags", "+faststart", out],
            stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)
        n = int(DUR * FPS)
        for i in range(n):
            pr.stdin.write(render_frame(ot(i / FPS), i / FPS).tobytes())
            if i % 60 == 0: print(f"{i}/{n} ({100*i/n:.0f}%)", flush=True)
        pr.stdin.close(); pr.wait()
        print(f"done: {out} ({n} frames, {DUR}s @ {FPS}fps)")
