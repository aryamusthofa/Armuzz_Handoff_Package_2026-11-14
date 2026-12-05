#!/usr/bin/env python3
# Audio v2: musik "X-COOL (Super Slowed)" dipotong mulai MUSIC_START (drop lagu = reveal video), + SFX natural
# hasil sintesis (foley klik/ketik, whoosh udara, pop gelembung, dentuman sinematik) + reverb ruangan.
# Pakai:  python3 armuzz_audio_v2.py out.wav "/path/musik.mp3"
import os, sys, math, subprocess
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from timing import MUSIC_START, BEAT, GRID0, DROP, LAND, TAKE, B

SR = 44100; DUR = 27.0; N = int(SR * DUR)
rng = np.random.default_rng(7)
SFX = [np.zeros(N, np.float32), np.zeros(N, np.float32)]

def place(sig, t0, gain=1.0, pan=0.0, pan_to=None):
    i = int(t0 * SR)
    if i >= N or i < 0: return
    sig = np.asarray(sig, np.float32)[:N - i]
    p = np.full(len(sig), pan, np.float32) if pan_to is None else np.linspace(pan, pan_to, len(sig), dtype=np.float32)
    a = (p + 1) * math.pi / 4
    SFX[0][i:i + len(sig)] += sig * gain * np.cos(a); SFX[1][i:i + len(sig)] += sig * gain * np.sin(a)

def tv(d): return np.arange(int(d * SR)) / SR
def sos_bp(lo, hi): return butter(2, [lo, min(hi, SR / 2 - 200)], btype="band", fs=SR, output="sos")
def lp(x, fc, o=2): return sosfilt(butter(o, fc, btype="low", fs=SR, output="sos"), x)
def hp(x, fc, o=2): return sosfilt(butter(o, fc, btype="high", fs=SR, output="sos"), x)
def noise(n): return rng.normal(0, 1, n)

def sweep_noise(dur, f0, f1, q=1.45):
    n = int(dur * SR); nz = noise(n); out = np.zeros(n)
    hop = int(0.03 * SR); win = np.hanning(2 * hop)
    for k in range(0, n - 2 * hop, hop):
        fc = f0 * (f1 / f0) ** (k / n)
        out[k:k + 2 * hop] += sosfilt(sos_bp(fc / 1.4, fc * q), nz[k:k + 2 * hop] * win)
    return out

# ------------------------------------------------------------------ elemen suara (natural)
def whoosh(dur, f0, f1):
    s = sweep_noise(dur, f0, f1); u = np.linspace(0, 1, len(s))
    air = lp(noise(len(s)), 900) * 0.25                         # "udara" bawah
    env = np.sin(np.pi * u ** 0.85) ** 2
    return (s * 0.9 + air) * env

def key_thock(heavy=1.0):
    t = tv(0.1); nz = noise(len(t))
    click = sosfilt(sos_bp(1600, 5200), nz) * np.exp(-t * 360)
    thump = np.sin(2 * np.pi * rng.uniform(140, 210) * t) * np.exp(-t * 65) * 0.8 * heavy
    return (click * 0.8 + thump) * rng.uniform(0.75, 1.0)

def mouse_click():
    d = key_thock(0.4); t = tv(0.06); up = hp(noise(len(t)), 2500) * np.exp(-t * 500) * 0.35
    out = np.zeros(int(0.2 * SR)); out[:len(d)] += d; i = int(0.075 * SR); out[i:i + len(up)] += up
    return out

def woodtick():
    t = tv(0.06); return (np.sin(2 * np.pi * rng.uniform(900, 1250) * t) * np.exp(-t * 110) + hp(noise(len(t)), 3500) * np.exp(-t * 400) * 0.3) * 0.8

def fwip(dur=0.13):
    s = sweep_noise(dur, 700, 3800); u = np.linspace(0, 1, len(s)); return s * np.sin(np.pi * u) ** 1.5

def slap():
    t = tv(0.12); nz = sosfilt(sos_bp(1800, 4500), noise(len(t))) * np.exp(-t * 170)
    thud = np.sin(2 * np.pi * 105 * t) * np.exp(-t * 45)
    return nz * 0.9 + thud * 0.9

def bubble(f0=520, f1=1500):
    t = tv(0.16); f = f0 + (f1 - f0) * (1 - np.exp(-t * 55)); ph = 2 * np.pi * np.cumsum(f) / SR
    return np.sin(ph) * np.exp(-t * 26) * np.minimum(1, t * 900) + hp(noise(len(t)), 4000) * np.exp(-t * 300) * 0.12

def whomp(f0=95, f1=48, dur=0.55):
    t = tv(dur); f = f1 + (f0 - f1) * np.exp(-t * 9); ph = 2 * np.pi * np.cumsum(f) / SR
    return np.sin(ph) * np.exp(-t * 6.5) * np.minimum(1, t * 200)

def sparkle(t0, t1, n, gain=0.05):
    for t in rng.uniform(t0, t1, n):
        d = float(rng.uniform(0.05, 0.22)); tt = tv(d); f = float(rng.uniform(3200, 9500))
        s = (np.sin(2 * np.pi * f * tt) + 0.4 * np.sin(2 * np.pi * f * 2.76 * tt)) * np.exp(-tt * (18 / d * 0.2)) * np.minimum(1, tt * 2000)
        place(s, float(t), gain * float(rng.uniform(0.5, 1.0)), pan=float(rng.uniform(-0.9, 0.9)))

def glitch(dur=0.45):
    out = np.zeros(int(dur * SR)); t = 0.0
    while t < dur - 0.04:
        l = float(rng.uniform(0.012, 0.045)); n = int(l * SR)
        bit = np.round(noise(n) * 3) / 3; seg = bit * (0.8 if rng.random() < 0.7 else 0.3)
        seg = hp(seg, float(rng.uniform(800, 3000)))
        i = int(t * SR); out[i:i + n] += seg[:len(out) - i]; t += l + float(rng.uniform(0.008, 0.05))
    return out

def cine_boom():
    t = tv(3.2)
    sub = np.sin(2 * np.pi * np.cumsum(30 + 34 * np.exp(-t * 5)) / SR) * np.exp(-t * 1.25)
    body = np.tanh(2.4 * np.sin(2 * np.pi * np.cumsum(55 + 85 * np.exp(-t * 14)) / SR)) * np.exp(-t * 3.2) * 0.8
    crash = lp(hp(noise(len(t)), 1800), 9000) * np.exp(-t * 2.4) * 0.35
    crack = hp(noise(len(t)), 3000) * np.exp(-t * 60) * 0.7
    return (sub * 1.1 + body + crash + crack) * np.minimum(1, t * 800)

def reverse_riser(dur):
    n = int(dur * SR); u = np.linspace(0, 1, n)
    s = sweep_noise(dur, 350, 11000)[:n] * u ** 2.6
    tone = np.sin(2 * np.pi * np.cumsum(180 * (2200 / 180) ** u) / SR) * 0.18 * u ** 3
    return s * 0.9 + tone

def downlifter(dur):
    n = int(dur * SR); u = np.linspace(0, 1, n)
    return sweep_noise(dur, 9000, 300)[:n] * (1 - u) ** 1.8 * 0.8

def make_ir(rt=1.25, pre=0.018):
    n = int(rt * 1.3 * SR); t = np.arange(n) / SR
    irs = []
    for _ in range(2):
        ir = lp(noise(n), 6500) * np.exp(-t * 6.9 / rt); sh = int(pre * SR); ir = np.concatenate([np.zeros(sh), ir])[:n]
        irs.append(ir / np.sqrt((ir ** 2).sum()))
    return irs

# ------------------------------------------------------------------ jadwal SFX
def play_x_time(xd):
    for tt_ in np.linspace(10.2, 14.2, 800):
        u = min(max((tt_ - 10.2) / 4.0, 0), 1); px = 600 + 1700 * (u * u * (3 - 2 * u))
        if px >= xd: return tt_
    return None

def build_sfx():
    # --- HOOK 0-2.5 dtk: pattern interrupt
    place(whomp(70, 38, 0.9), GRID0, 0.55); place(glitch(0.45), 0.0, 0.40, pan=-0.2, pan_to=0.3)
    for i, ch in enumerate("100% CODE. 0% EDITING SOFTWARE."):
        if ch != " ": place(key_thock(0.6), 0.8 + i / 26, 0.07, pan=float(rng.uniform(-.3, .3)))
    place(glitch(0.42), 1.85, 0.32, pan=0.2, pan_to=-0.3); place(whoosh(0.55, 300, 3500), 1.95, 0.40, -0.6, 0.6)
    # --- kamera & maskot
    for i, (t, d, a, b_) in enumerate([(2.42, .8, 500, 2600), (3.15, .5, 700, 3600), (3.75, .5, 800, 4000), (4.8, .7, 500, 2600),
                                       (6.2, .9, 400, 3800), (8.0, .9, 500, 3000), (9.4, .9, 700, 4200), (13.3, 1.0, 500, 5200)]):
        place(whoosh(d, a, b_), t, .38, -0.55 if i % 2 else 0.55, 0.55 if i % 2 else -0.55)
    for i, (t0, t1) in enumerate(zip(TAKE, LAND)):
        pn = float(np.clip((i - 3.5) * 0.18, -0.6, 0.6))
        place(fwip(), t0, .30, pn); place(slap(), t1, .55, pn); place(bubble(480 + i * 40, 1400 + i * 60), t1, .22, pn)
    for t in (LAND[2] + 0.03, LAND[4] + 0.03): place(mouse_click(), t, .6)
    # --- glow dipilih di panel
    place(whoosh(.9, 1200, 8500), LAND[5] - 0.12, .30); place(whomp(110, 60, .5), LAND[5], .28); sparkle(LAND[5], 8.4, 22, .06)
    for i in range(6): place(key_thock(1.2), 6.2 + i / 8.5, .14, pan=-0.15 + i * 0.06)
    for i, ch in enumerate("Hi, I'm Armuzz"):
        if ch != " ": place(key_thock(0.5), 10.8 + i / 12, .06, pan=-.3)
    for i, ch in enumerate("Code it. Stream it. Ship it."):
        if ch != " ": place(key_thock(0.5), 11.9 + i / 12, .06, pan=-.3)
    # tick keyframe saat playhead lewat
    for row in [[3, 8, 12, 16, 20, 24], [11, 13, 17, 19, 22, 25], [6, 9, 14, 18, 21], [2, 10, 15, 23]]:
        for s in row:
            tp = play_x_time(540 + s * (2500 - 540) / 27)
            if tp and LAND[6] < tp < 14.2: place(woodtick(), tp, .09, pan=float(rng.uniform(-.5, .5)))
    # --- build-up -> JEDA -> DROP
    place(reverse_riser(1.7), DROP - 1.75, .50)
    for t in (B(24), B(25)): place(whomp(120, 60, .35), t, .26)
    place(whoosh(.4, 600, 7000), DROP - .45, .35)
    place(bubble(900, 300), 15.12, .35)                     # maskot "pop" keluar
    place(cine_boom(), DROP, 1.0)
    place(whoosh(1.0, 6000, 400), DROP, .30)
    # --- hero
    place(whoosh(.9, 500, 5200), 15.4, .28); sparkle(15.4, 17.7, 46, .055)
    place(whoosh(.6, 900, 4200), 16.4, .22); place(woodtick(), 16.55, .10)
    place(woodtick(), 17.35, .10)
    for i in range(3): place(bubble(700 + i * 120, 1700 + i * 100), 18.2 + i * .25, .30, pan=-0.4 + i * 0.4)
    place(downlifter(2.0), 19.6, .42)
    # --- penutup + CTA
    for i, ch in enumerate("Hi, I'm Armuzz"):
        if ch != " ": place(key_thock(0.4), 21.9 + i / 12, .05)
    for i, ch in enumerate("Code it. Stream it. Ship it."):
        if ch != " ": place(key_thock(0.4), 22.6 + i / 16, .05)
    for i, ch in enumerate("Arya Musthofa Roja"):
        if ch != " ": place(key_thock(0.4), 24.0 + i / 28, .05)
    for i in range(len("armuzzdev.infinityfreeapp.com")): place(key_thock(0.3), 24.7 + i / 30, .035)
    place(bubble(600, 1800), 25.6, .34); sparkle(25.6, 26.4, 10, .05)

def load_music(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(MUSIC_START), "-t", str(DUR + 0.5), "-i", path,
                          "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"], capture_output=True).stdout
    m = np.frombuffer(raw, np.float32).reshape(-1, 2)[:N].copy()
    if len(m) < N: m = np.vstack([m, np.zeros((N - len(m), 2), np.float32)])
    m *= 0.20 / max(1e-6, float(np.sqrt((m ** 2).mean())))            # samakan level
    tt = np.arange(N) / SR
    g = np.minimum(1, tt / 0.06)                                       # masuk cepat (hook langsung kena)
    g *= np.minimum(1, (DUR - tt) / 1.4)                               # fade keluar
    # JEDA singkat sebelum drop: musik "tersedot" lalu menghantam tepat di DROP
    dip = np.where((tt > DROP - 0.16) & (tt < DROP), 0.06, 1.0)
    dip = lp(dip, 90, 1)
    return m * (g * dip)[:, None]

def master(out_path, music_path):
    build_sfx()
    irs = make_ir()
    wet = [fftconvolve(SFX[c], irs[c])[:N] for c in range(2)]
    sfx = [SFX[c] + 0.55 * wet[c] * 0.9 for c in range(2)]
    mus = load_music(music_path)
    out = np.stack([mus[:, c] + 0.95 * sfx[c] for c in range(2)], 1)
    out = np.tanh(out * 1.1) / 1.1
    out = out / max(1e-6, np.abs(out).max()) * 0.9
    wavfile.write(out_path, SR, (out * 32767).astype(np.int16))
    for s in range(0, 27, 3):
        seg = out[s * SR:(s + 3) * SR]; print(f"{s:2d}-{s+3:2d}s rms={np.sqrt((seg**2).mean()):.3f} peak={np.abs(seg).max():.2f}")

if __name__ == "__main__":
    master(sys.argv[1], sys.argv[2])
