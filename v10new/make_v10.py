#!/usr/bin/env python3
"""Armuzz Intro v10 — penyempurnaan v9FixedFinal (video-level, tanpa render ulang scene).
Usage:  python3 make_v10.py SRC.mp4 DST.mp4 {16x9|9x16|1x1} [facemask.npz]
Efek (semua berbasis waktu video `tv`, 60 fps):
  1. Blur+gelapkan pantulan wajah di layar VS Code 7.0–8.5s (mask hasil track_face.py)
  2. Pattern-interrupt hook di 1.50s (punch-zoom 5% + flash tipis)
  3. Burn-in caption untuk bagian tanpa teks tagline (11.2–14.5s) — untuk autoplay tanpa suara
  4. Loop seamless: 0.6s terakhir dip-to-dark lalu hook naik dari gelap, frame akhir = frame pertama (tanpa ghost teks)
  5. Audio: fade-in 8 ms (anti-klik) + ekor 0.35 s fade-out cosine + limiter -3.6 dBFS pra-AAC (hasil akhir ≤ -1 dBTP); sumber audio sama untuk semua format
"""
import sys, subprocess, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
SRC, DST, FMT = sys.argv[1:4]
MASK = sys.argv[4] if len(sys.argv) > 4 else "facemask.npz"
AUDIO_SRC = sys.argv[5] if len(sys.argv) > 5 else SRC          # satu sumber audio untuk semua format (konsisten)
W, H = {"16x9": (1280, 720), "9x16": (1080, 1920), "1x1": (1080, 1080)}[FMT]
CARD = {"16x9": (0, 0, 1280, 720), "9x16": (0, 622, 1080, 608), "1x1": (0, 236, 1080, 608)}[FMT]
FPS = 60
def ss(x): x = np.clip(x, 0, 1); return x * x * (3 - 2 * x)

# ---------- face mask ----------
d = np.load(MASK); FM, OK, FT0 = d["mask"], d["ok"].copy(), float(d["t0"])
for i in range(1, len(OK) - 1):                              # isi lubang ≤2 frame
    if not OK[i]:
        a = i - 1
        while a >= 0 and not OK[a]: a -= 1
        b = i + 1
        while b < len(OK) and not OK[b]: b += 1
        if a >= 0 and b < len(OK) and b - a <= 3: FM[i] = ((FM[a].astype(int) + FM[b]) // 2).astype(np.uint8); OK[i] = True
cx, cy, cw, ch = CARD
def face_mask(t):
    i = int(round((t - FT0) * FPS))
    if i < 2 or i >= len(OK) - 2 or not OK[i]: return None
    env = ss((t - 7.0) / 0.15) * (1 - ss((t - 8.3) / 0.2))
    if env <= 0.01: return None
    idx = [j for j in range(i - 2, i + 3) if OK[j]]                  # smoothing temporal ±2 frame
    m = np.mean([FM[j] for j in idx], axis=0).astype(np.float32) / 255.0 * env
    m = cv2.resize(m, (cw, ch), interpolation=cv2.INTER_LINEAR)
    full = np.zeros((H, W), np.float32); full[cy:cy + ch, cx:cx + cw] = m
    return full

# ---------- caption ----------
def _font(sz):
    f = ImageFont.truetype("/usr/share/fonts/truetype/google-fonts/ofl/roboto/Roboto[wdth,wght].ttf", sz)
    try: f.set_variation_by_axes([100, 600])
    except Exception: pass
    return f
CAP_Y = {"16x9": 0.80, "9x16": 0.745, "1x1": 0.86}[FMT]; CAP_S = {"16x9": 1.0, "9x16": 1.3, "1x1": 1.15}[FMT]
def _caption_layer():
    l1, l2 = "Hi, I'm Armuzz", "Idea. Execute. Results, Special To You."
    f1, f2 = _font(int(26 * CAP_S)), _font(int(34 * CAP_S))
    tmp = ImageDraw.Draw(Image.new("RGB", (4, 4)))
    w1, w2 = tmp.textlength(l1, font=f1), tmp.textlength(l2, font=f2)
    pw, ph = int(max(w1, w2) + 56), int(f1.size + f2.size + 40)
    lay = Image.new("RGBA", (pw, ph), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle([0, 0, pw - 1, ph - 1], radius=ph // 3, fill=(14, 6, 9, 190), outline=(255, 58, 84, 200), width=2)
    d.text((pw / 2, 14 + f1.size / 2), l1, font=f1, fill=(255, 150, 165, 255), anchor="mm")
    d.text((pw / 2, 24 + f1.size + f2.size / 2), l2, font=f2, fill=(255, 255, 255, 255), anchor="mm")
    return np.array(lay).astype(np.float32), pw, ph
CAP, CPW, CPH = _caption_layer(); CAP_T0, CAP_T1 = 11.2, 14.5
def caption(fr, t):
    a = ss((t - CAP_T0) / 0.25) * (1 - ss((t - (CAP_T1 - 0.25)) / 0.25))
    if a <= 0.01: return fr
    x0, y0 = (W - CPW) // 2, int(H * CAP_Y) - int(14 * (1 - ss((t - CAP_T0) / 0.3)))
    al = CAP[..., 3:4] / 255.0 * a; reg = fr[y0:y0 + CPH, x0:x0 + CPW]
    fr[y0:y0 + CPH, x0:x0 + CPW] = reg * (1 - al) + CAP[..., :3] * al
    return fr

# ---------- frame fx ----------
def punch(fr, t):
    k = t - 1.50
    if k < 0 or k > 0.35: return fr
    e = np.exp(-k / 0.07); z = 1 + 0.05 * e
    M = cv2.getRotationMatrix2D((W / 2, H / 2), 0, z)
    fr = cv2.warpAffine(fr, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    return np.clip(fr * (1 + 0.14 * e), 0, 255)

def face_fx(fr, t):
    m = face_mask(t)
    if m is None: return fr
    ys, xs = np.where(m > 0.02)
    if len(ys) == 0: return fr
    y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    reg = fr[y0:y1, x0:x1]; sg = 11 * W / 1280
    bl = cv2.GaussianBlur(reg, (0, 0), sg) * 0.74
    a = (m[y0:y1, x0:x1] * 0.88)[..., None]
    fr[y0:y1, x0:x1] = reg * (1 - a) + bl * a
    return fr

# ---------- audio ----------
aud = subprocess.run(["ffmpeg", "-v", "error", "-i", AUDIO_SRC, "-vn", "-f", "f32le", "-ac", "2", "-ar", "48000", "-"],
                     stdout=subprocess.PIPE, check=True).stdout
A = np.frombuffer(aud, np.float32).reshape(-1, 2).copy(); n = len(A)
A[:int(0.008 * 48000)] *= np.linspace(0, 1, int(0.008 * 48000))[:, None]
k = int(0.35 * 48000); A[-k:] *= (np.cos(np.linspace(0, np.pi / 2, k)) ** 2)[:, None]
open("/tmp/_a0.f32", "wb").write(A.tobytes())
# limiter -3.6 dBFS pra-AAC (hasil akhir ≤ -1 dBTP): AAC re-encode tidak melewati ≈ -1 dBTP (v9 1:1 sempat +0.59 dBTP)
subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", "48000", "-ac", "2", "-i", "/tmp/_a0.f32",
                "-af", "alimiter=limit=0.66:attack=3:release=40:level=disabled", "-f", "f32le", "/tmp/_a.f32"], check=True)

if len(sys.argv) > 6 and sys.argv[6] == "audio-only":          # hanya hasilkan audio_v10.m4a (untuk remux tanpa render ulang video)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", "48000", "-ac", "2", "-i", "/tmp/_a.f32", "-c:a", "aac", "-b:a", "256k", "audio_v10.m4a"], check=True); sys.exit()
# ---------- video ----------
dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", SRC, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                        "-f", "f32le", "-ac", "2", "-ar", "48000", "-i", "/tmp/_a.f32",
                        "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-maxrate", "10M", "-bufsize", "20M",
                        "-pix_fmt", "yuv420p", "-profile:v", "high", "-c:a", "aac", "-b:a", "256k", "-shortest",
                        "-movflags", "+faststart", DST], stdin=subprocess.PIPE)
F0 = None; i = 0; LOOP = 0.55; DUR = 28.5
while True:
    b = dec.stdout.read(W * H * 3)
    if len(b) < W * H * 3: break
    fr = np.frombuffer(b, np.uint8).reshape(H, W, 3).astype(np.float32); t = i / FPS
    if F0 is None: F0 = fr.copy()
    fr = punch(fr, t); fr = face_fx(fr, t); fr = caption(fr, t)
    if t > DUR - LOOP:                                    # loop: outro meredup ke gelap (27.9–28.2) lalu hook naik dari gelap → frame akhir = frame awal
        s_ = 1 - ss((t - (DUR - LOOP)) / 0.3); f_ = ss((t - (DUR - LOOP + 0.3)) / (LOOP - 0.3 - 1 / FPS))
        fr = fr * s_ + F0 * f_
    enc.stdin.write(np.clip(fr, 0, 255).astype(np.uint8).tobytes()); i += 1
    if i % 300 == 0: print(FMT, i, "frames", flush=True)
enc.stdin.close(); enc.wait(); print("DONE", DST, i, "frames")
