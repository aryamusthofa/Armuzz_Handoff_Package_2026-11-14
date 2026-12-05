#!/usr/bin/env python3
"""make_portrait.py — 16:9 master → 9:16 vertical, native recomposition.

Why this exists
---------------
The original pipeline exported 9:16 as
    scale=1080:-2, pad=1080:1920:black
which produced a 1080x608 strip between ~656px black bars and shrank the
hook/outro typography to an unreadable size on a phone.

This module recomposes each frame at 1080x1920:

  * background : master frame, cover-scaled + blurred + red-tinted
                 (fills the whole canvas, no black bars)
  * hook       : NATIVE portrait typography (0-2.6s)
  * body       : the 16:9 frame as a bordered card (2.6-21.6s)
  * outro      : NATIVE portrait typography + cutout (21.45-27.5s)
  * QRIS card  : NATIVE portrait QR end-card (27.58-29.4s)

Usage
-----
    python3 make_portrait.py in.mp4 out.mp4
    python3 make_portrait.py in.mp4 --still 2.2 out.png
"""
import io
import math
import os
import subprocess
import sys

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import armuzz_intro_v9 as V  # noqa: E402  (reuse fonts, helpers, assets)

PW, PH = 1080, 1920
CARD_W, CARD_H = 1080, 608
CARD_Y = 620
BORDER = 2
ACCENT = (255, 90, 112)

HOOK_END = 2.60
CARD_IN = (2.60, 2.95)
CARD_OUT = (21.15, 21.45)
S = 1.45


def _f(style, size):
    return V.fnt(style, int(size * S))


# ------------------------------------------------------------------ caches
_VIGN = None
_SCRIM = None
_CUTOUT_CACHE = {}


def _vignette():
    """Precomputed vignette multiplier (RGB)."""
    global _VIGN
    if _VIGN is None:
        yy, xx = np.mgrid[0:PH, 0:PW].astype(np.float32)
        r = np.sqrt(((xx - PW / 2) / (PW * 0.72)) ** 2 + ((yy - PH / 2) / (PH * 0.72)) ** 2)
        m = np.clip(1.06 - 0.55 * r ** 2, 0, 1)
        _VIGN = Image.fromarray((m * 255).astype(np.uint8)).convert("RGB")
    return _VIGN


def _scrim():
    """Precomputed soft radial scrim (RGBA, blurred once)."""
    global _SCRIM
    if _SCRIM is None:
        small = Image.new("L", (PW // 5, PH // 5), 0)
        ImageDraw.Draw(small).ellipse((-36, 96, PW // 5 + 36, 272), fill=255)
        small = small.filter(ImageFilter.GaussianBlur(16)).resize((PW, PH), Image.BILINEAR)
        _SCRIM = Image.new("RGBA", (PW, PH), (0, 0, 0, 0))
        _SCRIM.putalpha(small)
        _SCRIM = Image.composite(Image.new("RGBA", (PW, PH), (10, 6, 10, 165)),
                                 Image.new("RGBA", (PW, PH), (0, 0, 0, 0)), small)
    return _SCRIM


_HI = None
_LOC = None
_CON = None


def _loc_layer():
    global _LOC
    if _LOC is None:
        _LOC = V._seg_layer([("t", V.LOCATION_TEXT + "  "),
                             ("e", "\U0001F1EE\U0001F1E9")], int(27 * S))
    return _LOC


def _contact_layer():
    global _CON
    if _CON is None:
        _CON = V._seg_layer(
            [("t", f"{V.TIKTOK_HANDLE}  (TikTok)   \u00b7   Search: {V.SEARCH_TEXT}")],
            int(24 * S), color=(198, 168, 176))
    return _CON


def _hi_layer():
    global _HI
    if _HI is None:
        f = _f("Medium", 38)
        txt = "Hi, I'm Armuzz"
        w = int(f.getlength(txt)) + 24
        _HI = Image.new("RGBA", (w, 80), (0, 0, 0, 0))
        ImageDraw.Draw(_HI).text((6, 40), txt, font=f, fill=(205, 170, 176, 255), anchor="lm")
    return _HI


def _cutout(height):
    key = height
    if key not in _CUTOUT_CACHE:
        ratio = height / V.CUTOUT_FINAL.height
        _CUTOUT_CACHE[key] = V.CUTOUT_FINAL.resize(
            (int(V.CUTOUT_FINAL.width * ratio), height), Image.LANCZOS)
    return _CUTOUT_CACHE[key]


# ------------------------------------------------------------------ layers
def _background(frame):
    """Cover-scale to 1080x1920, heavy blur, red tint + vignette (fast path)."""
    fw, fh = frame.size
    sc = max(PW / fw, PH / fh)
    cw, ch = PW / sc, PH / sc
    x0, y0 = (fw - cw) / 2, (fh - ch) / 2
    small = frame.crop((x0, y0, x0 + cw, y0 + ch)).resize(
        (PW // 5, PH // 5), Image.BILINEAR).filter(ImageFilter.GaussianBlur(10))
    bg = small.resize((PW, PH), Image.BILINEAR)
    r, g, b = bg.split()
    r = r.point(lambda v: min(255, int(v * 1.22 + 14)))
    g = g.point(lambda v: min(255, int(v * 0.86 + 14)))
    b = b.point(lambda v: min(255, int(v * 0.92 + 14)))
    bg = Image.merge("RGB", (r, g, b))
    return ImageChops.multiply(bg, _vignette())


def _card(frame):
    card = frame.convert("RGB").resize((CARD_W, CARD_H), Image.LANCZOS)
    out = Image.new("RGBA", (CARD_W + 2 * BORDER, CARD_H + 2 * BORDER), ACCENT + (255,))
    out.paste(card, (BORDER, BORDER))
    return out



def _kenburns(img, t, amp=0.04, fx=0.11, fy=0.09):
    """Zoom+pan halus berbasis waktu supaya frame tidak pernah benar-benar diam."""
    z = 1.0 + amp * (0.5 + 0.5 * math.sin(2 * math.pi * fx * t))
    w2, h2 = int(PW * z), int(PH * z)
    im = img.resize((w2, h2), Image.BILINEAR)
    px = int(14 * math.sin(2 * math.pi * 0.083 * t))
    py = int(9 * math.cos(2 * math.pi * 0.067 * t))
    x0 = max(0, min((w2 - PW) // 2 + px, w2 - PW))
    y0 = max(0, min((h2 - PH) // 2 + py, h2 - PH))
    return im.crop((x0, y0, x0 + PW, y0 + PH))


def _sweep(img, t, strength=30):
    a = np.asarray(img, np.float32)
    sw = ((t * 0.42) % 1.5) - 0.25
    xs = np.arange(PW, dtype=np.float32) / PW
    band = np.exp(-((xs - sw) / 0.13) ** 2)[None, :, None]
    band2 = np.exp(-((xs - (1.1 - sw)) / 0.13) ** 2)[None, :, None]
    a = a + band * strength + band2 * (strength * 0.55)
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def _hook(bg, t):
    img = bg.convert("RGBA")
    a = V.ease_out(t / 0.28) * (1 - V.ease_io((t - 2.15) / 0.45))
    if a <= 0.01:
        return img
    img.alpha_composite(Image.new("RGBA", (PW, PH), (0, 0, 0, int(140 * a))))

    d = ImageDraw.Draw(img)
    y0 = 700
    big_size = int(190 * S)
    f_big = V.fnt("Black", big_size)
    while big_size > 60 and f_big.getlength("ARMUZZ?") > PW * 0.90:
        big_size -= 4
        f_big = V.fnt("Black", big_size)
    d.text((PW / 2, y0), "WHO IS", font=_f("Black", 70), fill=(255, 255, 255, int(255 * a)), anchor="mm")
    d.text((PW / 2, y0 + 128), "ARMUZZ?", font=f_big, fill=(255, 58, 84, int(255 * a)), anchor="mm")

    V.typed_text(img, "100% AURA. NO FAKE SMILE.", _f("Bold", 40),
                 (PW / 2, y0 + 300), (255, 226, 230), t, 0.50, 38, soft=5, rise=10, am=a)
    line2 = "FROM BEGINNER TO ENGINEER"
    f2 = _f("Medium", 28)
    em = V.EMOJI_WINK.resize((int(32 * S), int(32 * S)), Image.LANCZOS)
    gap = 10
    shift = (em.width + gap) / 2
    V.typed_text(img, line2, f2, (PW / 2 - shift, y0 + 362), (255, 180, 195),
                 t, 1.02, 40, soft=4, rise=8, am=a)
    ea = V.clamp((t - 1.15) * 28 - len(line2))
    if ea > 0:
        es = V.clamp((ea - 0.35) / 0.65)
        asc, _ = f2.getmetrics()
        ex = int(PW / 2 - shift + f2.getlength(line2) / 2 + gap)
        ey = int(y0 + 362 + (asc - em.height) / 2 + (1 - V.ease_out(ea)) * 8)
        V.layer_paste(img, em, (ex, ey), es * a)
    # Big emoji accent (matches the landscape hook)
    ba = V.ease_out((t - 1.30) / 0.40) * a
    if ba > 0.01:
        bs = 0.55 + 0.45 * V.ease_out((t - 1.30) / 0.50)
        bem = V.EMOJI_BIG.resize((max(2, int(V.EMOJI_BIG.width * bs * 1.5)),
                                  max(2, int(V.EMOJI_BIG.height * bs * 1.5))), Image.LANCZOS)
        V.layer_paste(img, bem, (PW - bem.width - 30, 560),
                      ba, blur=(1 - bs) * 6, rise=(1 - bs) * 16)
    return img


def _outro(bg, t):
    img = bg.convert("RGBA")
    # v11: outro kelar sebelum QRIS (video 27.05-27.40)
    fin = 1 - V.ease_io((t - 27.05) / 0.35)
    if fin > 0.01:
        sc = _scrim().copy()
        sc.putalpha(sc.getchannel("A").point(lambda v: int(v * fin)))
        img.alpha_composite(sc)

    # v11.1: wordmark samar di area atas supaya 40% atas tidak kosong
    if fin > 0.01:
        wa = V.ease_out((t - 21.55) / 0.9) * fin * 0.13
        if wa > 0.01:
            wm = V.BIG_TITLE
            _s = 780.0 / wm.width
            wm2 = wm.resize((max(2, int(wm.width * _s)), max(2, int(wm.height * _s))), Image.LANCZOS)
            wm2.putalpha(wm2.getchannel("A").point(lambda v: int(v * wa)))
            _wy = 300 + 9 * math.sin(2 * math.pi * 0.16 * t)
            img.paste(wm2, (int((PW - wm2.width) // 2), int(_wy - wm2.height / 2)), wm2)

    x0 = 96
    icon_s = 66
    a_icon = V.ease_out((t - 21.8) / 0.7) * fin
    V.layer_paste(img, V.ICON_X.resize((icon_s, icon_s), Image.LANCZOS),
                  (x0, 600), a_icon, blur=(1 - a_icon) * 8)
    hi_a = V.ease_out((t - 21.72) / 0.35) * fin
    h = max(0.0, min(1.0, hi_a))
    V.layer_paste(img, _hi_layer(), (x0 + icon_s + 18, 580), hi_a,
                  blur=(1 - h) * 6, rise=(1 - h) * 10)

    V.typed_text(img, "Idea. Execute. Results,", V.serif_bold(int(56 * S)), (x0, 680),
                 (255, 255, 255), t, 21.66, 40, align="left", soft=6, rise=12, am=fin)
    V.typed_text(img, "Special To You.", _f("Medium", 40), (x0 + 4, 800),
                 (255, 180, 190), t, 22.10, 55, align="left", soft=4, rise=8, am=fin)
    V.typed_text(img, "Arya Musthofa Roja", _f("Medium", 36), (x0 + 4, 880),
                 (228, 198, 204), t, 22.45, 55, align="left", soft=3, rise=4, am=fin)

    # Contact block (location / TikTok / search)
    a_loc = V.ease_out((t - 23.00) / 0.45) * fin
    V.layer_paste(img, _loc_layer(), (x0 - 2, 944), a_loc,
                  blur=(1 - a_loc) * 6, rise=(1 - a_loc) * 8)
    a_con = V.ease_out((t - 23.20) / 0.45) * fin
    V.layer_paste(img, _contact_layer(), (x0 + 2, 1006), a_con,
                  blur=(1 - a_con) * 6, rise=(1 - a_con) * 8)

    ca = V.ease_out((t - 23.55) / 0.55) * fin
    if ca > 0.01:
        f = _f("Bold", 30)
        txt = V.CTA_TEXT
        tw = int(f.getlength(txt) + 70)
        ph = 76
        pill = Image.new("RGBA", (tw + 24, ph + 24), (0, 0, 0, 0))
        pd = ImageDraw.Draw(pill)
        pd.rounded_rectangle((12, 12, 12 + tw, 12 + ph), ph // 2,
                             fill=(255, 52, 78, 110), outline=(255, 96, 112, 255), width=3)
        pd.text((12 + tw / 2, 12 + ph / 2), txt, font=f, fill=(255, 236, 240, 255), anchor="mm")
        _ps = 1.0 + 0.055 * math.sin(2 * math.pi * 1.15 * max(0.0, t - 23.7))
        _pw, _ph = int(pill.width * _ps), int(pill.height * _ps)
        _pill = pill.resize((max(2, _pw), max(2, _ph)), Image.BILINEAR)
        V.layer_paste(img, _pill,
                      (x0 - 12 - (_pill.width - pill.width) / 2,
                       1064 - (_pill.height - pill.height) / 2),
                      ca, blur=(1 - ca) * 8, rise=(1 - ca) * 12)

    if t >= 22.2 and V.CUTOUT_FINAL is not None:
        ca2 = V.ease_out((t - 22.2) / 0.9) * fin
        if ca2 > 0.01:
            cf = _cutout(int(PH * 0.52))
            cw, ch = cf.size
            _sway = 11 * math.sin(2 * math.pi * 0.19 * t)
            cx, cy = PW - cw - 20 + _sway, PH - ch - 70
            shw = int(cw * 0.8)
            sh = Image.new("L", (shw, 30), 0)
            ImageDraw.Draw(sh).ellipse((0, 0, shw - 1, 29), fill=int(150 * ca2))
            sh = sh.filter(ImageFilter.GaussianBlur(9))
            img.paste((0, 0, 0), (int(cx + cw / 2 - shw / 2), PH - 52), sh)
            V.layer_paste(img, cf, (cx, cy), ca2, blur=(1 - ca2) * 6)
    return img


def _qris_portrait(bg, t):
    """QRIS end-card native untuk 9:16 (QR besar & tajam, bukan hasil zoom)."""
    if t < 27.58 or t >= 29.46:
        return bg.convert("RGBA")
    card = V._qris_layer()
    if card is None:
        return bg.convert("RGBA")
    img = bg.convert("RGBA")
    vin = max(0.0, min(1.0, (t - 27.58) / 0.45))
    if vin > 0:
        img.alpha_composite(Image.new("RGBA", (PW, PH), (8, 6, 9, int(220 * vin))))
    a = vin * (1 - max(0.0, min(1.0, (t - 29.12) / 0.30)))
    if a <= 0.01:
        return img
    ain = max(0.0, min(1.0, (t - 27.58) / 0.5))
    e = V.ease_out(ain)
    # v11.2: full poster diperbesar (QR ~550 px) supaya nama pemilik & QR jelas
    sc = 1.78 * (0.82 + 0.18 * e + 0.045 * math.sin(math.pi * ain))
    w2, h2 = int(card.width * sc), int(card.height * sc)
    im = card.resize((w2, h2), Image.BILINEAR)
    im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
    cy = 878 + 8 * math.sin(2 * math.pi * 0.5 * (t - 27.58))
    img.paste(im, (int((PW - w2) // 2), int(cy - h2 // 2)), im)
    # caption kecil di bawah poster
    ca = a * max(0.0, min(1.0, (t - 27.74) / 0.30))
    if ca > 0.01:
        V.typed_text(img, "QRIS  \u00b7  opsional, tanpa paksaan", V.fnt("Medium", 34),
                     (PW / 2, 1516), (198, 158, 166), t, 27.74, 24, align="center",
                     soft=3, rise=4, am=ca)
    return img


def compose(frame, t):
    bg = _background(frame)
    if t < HOOK_END:
        return _kenburns(_hook(bg, t).convert("RGB"), t, amp=0.030, fx=0.13, fy=0.10)
    if t >= 27.58:
        out = _qris_portrait(bg, t)
    elif t >= 21.45:
        out = _outro(bg, t)
    else:
        out = bg.convert("RGBA")
    if CARD_IN[0] <= t < CARD_OUT[1]:
        if t < CARD_IN[1]:
            a = V.ease_io((t - CARD_IN[0]) / (CARD_IN[1] - CARD_IN[0]))
        elif t > CARD_OUT[0]:
            a = 1 - V.ease_io((t - CARD_OUT[0]) / (CARD_OUT[1] - CARD_OUT[0]))
        else:
            a = 1.0
        card = _card(frame)
        if a < 1:
            card = card.copy()
            card.putalpha(card.getchannel("A").point(lambda v: int(v * a)))
        out.alpha_composite(card, ((PW - card.width) // 2, CARD_Y))
    img = out.convert("RGB")
    # v11: jangan Ken Burns QRIS — kode harus diam supaya bisa discan
    if 20.9 <= t < 27.58:
        img = _kenburns(img, t, amp=0.050, fx=0.075, fy=0.055)
        img = _sweep(img, t, strength=30)
    return img


# ------------------------------------------------------------------ drivers
def _extract(src, t):
    t = float(t)
    p = subprocess.run(
        ["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", src,
         "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "-"],
        stdout=subprocess.PIPE, check=True)
    return Image.open(io.BytesIO(p.stdout)).convert("RGB")


def still(src, t, out_path):
    compose(_extract(src, t), float(t)).save(out_path)
    print(f"still: {out_path}")


def run(src, dst):
    dur = float(subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", src], stdout=subprocess.PIPE, text=True, check=True).stdout.strip())
    fps = 60
    n = int(round(dur * fps))
    tmp = dst + ".video.mp4"
    enc = subprocess.Popen(
        ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
         "-s", f"{PW}x{PH}", "-r", str(fps), "-i", "-",
         "-c:v", "libx264", "-preset", "medium", "-crf", "19",
         "-pix_fmt", "yuv420p", "-g", "60", tmp],
        stdin=subprocess.PIPE)
    dec = subprocess.Popen(
        ["ffmpeg", "-v", "error", "-i", src, "-f", "rawvideo",
         "-pix_fmt", "rgb24", "-s", f"{V.W}x{V.H}", "-"],
        stdout=subprocess.PIPE)
    fb = V.W * V.H * 3
    for i in range(n):
        raw = dec.stdout.read(fb)
        if len(raw) < fb:
            break
        pr = compose(Image.frombytes("RGB", (V.W, V.H), raw), i / fps)
        enc.stdin.write(pr.tobytes())
        if i % 120 == 0:
            print(f"{i}/{n} ({100*i/n:.0f}%)", flush=True)
    dec.stdout.close(); dec.wait()
    enc.stdin.close(); enc.wait()
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", tmp, "-i", src,
                    "-map", "0:v:0", "-map", "1:a?", "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "192k", "-shortest",
                    "-movflags", "+faststart", dst], check=True)
    os.remove(tmp)
    print(f"portrait done: {dst}", flush=True)


if __name__ == "__main__":
    if len(sys.argv) >= 5 and sys.argv[2] == "--still":
        still(sys.argv[1], sys.argv[3], sys.argv[4])
    elif len(sys.argv) >= 3:
        run(sys.argv[1], sys.argv[2])
    else:
        sys.exit(__doc__)
