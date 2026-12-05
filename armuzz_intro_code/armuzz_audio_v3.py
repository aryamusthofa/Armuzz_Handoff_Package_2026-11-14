#!/usr/bin/env python3
# Audio v3: lagu AUD-20261112-WA0942 dari detik 0, SFX tipis (lagu sudah penuh hit) yang dikunci ke grid lagu.
# Pakai: python3 armuzz_audio_v3.py out.wav /path/lagu.mp3
import os, sys, subprocess
import numpy as np
from scipy.signal import fftconvolve
from scipy.io import wavfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import armuzz_audio_v2 as A
from warpmap import vt, DROP_V, CARD_T, VDUR
from timing import LAND, TAKE

SR = A.SR; NV = int(VDUR * SR)

def build():
    pl = A.place
    # hook: riser menuju hit pertama (2.23) + glitch
    pl(A.reverse_riser(2.0), 0.15, .22); pl(A.glitch(0.4), 0.0, .26, pan=-0.2, pan_to=0.3)
    pl(A.glitch(0.34), vt(1.85), .20, pan=0.2, pan_to=-0.3)
    # kamera menyapu
    for i, (t, d, a, b) in enumerate([(2.42, .7, 500, 2600), (3.15, .4, 700, 3600), (3.75, .4, 800, 4000), (4.8, .5, 500, 2600),
                                      (6.2, .6, 400, 3800), (8.0, .6, 500, 3000), (9.4, .5, 700, 4200), (13.3, .5, 500, 5200)]):
        pl(A.whoosh(d, a, b), vt(t), .26, -0.5 if i % 2 else 0.5, 0.5 if i % 2 else -0.5)
    # maskot lompat & mendarat (di grid lagu)
    for i, (t0, t1) in enumerate(zip(TAKE, LAND)):
        pn = float(np.clip((i - 3.5) * 0.18, -0.6, 0.6))
        pl(A.fwip(), vt(t0), .20, pn); pl(A.slap(), vt(t1), .32, pn); pl(A.bubble(480 + i * 40, 1400 + i * 60), vt(t1), .14, pn)
    for t in (LAND[2] + 0.03, LAND[4] + 0.03): pl(A.mouse_click(), vt(t), .45)
    pl(A.whoosh(.7, 1200, 8500), vt(LAND[5]) - 0.1, .22); pl(A.whomp(110, 60, .5), vt(LAND[5]), .20)
    # build-up + DROP
    pl(A.reverse_riser(1.5), DROP_V - 1.55, .34)
    pl(A.whomp(70, 32, 1.4), DROP_V, .55); pl(A.cine_boom(), DROP_V, .42)
    # hero
    pl(A.whoosh(.7, 500, 5200), vt(15.4), .22); A.sparkle(vt(15.4), vt(19.6), 30, .04)
    for i, t in enumerate((18.2, 18.45, 18.7)): pl(A.bubble(700 + i * 120, 1700 + i * 100), vt(t), .22, -0.4 + i * 0.4)
    pl(A.downlifter(2.0), vt(19.6), .30)
    # kartu foto: "plak" kertas saat menghantam hit
    for i, t in enumerate(CARD_T): pl(A.slap(), t, .30, -0.5 if i % 2 == 0 else 0.5)
    pl(A.bubble(600, 1800), vt(25.6), .28); A.sparkle(vt(25.6), vt(27.0), 8, .05)

def load_music(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-t", str(VDUR + 0.5), "-i", path, "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"], capture_output=True).stdout
    m = np.frombuffer(raw, np.float32).reshape(-1, 2)[:NV].copy()
    m *= 0.20 / max(1e-6, float(np.sqrt((m ** 2).mean())))
    tt = np.arange(len(m)) / SR
    g = np.minimum(1, tt / 0.05) * np.minimum(1, (VDUR - tt) / 0.9)
    return m * g[:, None]

def master(out_path, music):
    build(); irs = A.make_ir()
    wet = [fftconvolve(A.SFX[c], irs[c])[:len(A.SFX[c])] for c in range(2)]
    sfx = [(A.SFX[c] + 0.5 * wet[c])[:NV] for c in range(2)]
    mus = load_music(music)
    out = np.stack([mus[:, c] + 0.95 * sfx[c] for c in range(2)], 1)
    out = np.tanh(out * 1.1) / 1.1; out = out / max(1e-6, np.abs(out).max()) * 0.9
    wavfile.write(out_path, SR, (out * 32767).astype(np.int16))
    for s in range(0, 24, 3):
        seg = out[s * SR:(s + 3) * SR]; print(f"{s:2d}-{s+3:2d}s rms={np.sqrt((seg**2).mean()):.3f} peak={np.abs(seg).max():.2f}")

if __name__ == "__main__":
    master(sys.argv[1], sys.argv[2])
