#!/usr/bin/env python3
# armuzz_audio_v9.py — Audio engine v9: lagu AUD-20261112-WA0942 + SFX sintetis + SFX sampled
# Durasi: 28.5s, 48 kHz stereo
# Loudness: short-term RMS balance (target 0.235) + true-peak limit -1 dBFS
# Pakai: python3 armuzz_audio_v9.py out.wav /path/lagu.mp3 [--sfx-dir /path/sfx]
import os, sys, math, subprocess, glob
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from timing import DROP, LAND, TAKE, B, G0, P
from warpmap import vt, DROP_V, CARD_T, FLASH_T, EXIT_V, VDUR, G

SR = 48000; DUR = VDUR; N = int(SR * DUR)
rng = np.random.default_rng(42)
SFX = [np.zeros(N, np.float32), np.zeros(N, np.float32)]

def place(sig, t0, gain=1.0, pan=0.0, pan_to=None):
    i = int(t0 * SR)
    if i >= N or i < 0: return
    sig = np.asarray(sig, np.float32)[:N - i]
    p = np.full(len(sig), pan, np.float32) if pan_to is None else np.linspace(pan, pan_to, len(sig), dtype=np.float32)
    a = (p + 1) * math.pi / 4
    SFX[0][i:i + len(sig)] += sig * gain * np.cos(a)
    SFX[1][i:i + len(sig)] += sig * gain * np.sin(a)

def tv(d): return np.arange(int(d * SR)) / SR
def sos_bp(lo, hi): return butter(2, [lo, min(hi, SR / 2 - 200)], btype="band", fs=SR, output="sos")
def lp(x, fc, o=2): return sosfilt(butter(o, fc, btype="low", fs=SR, output="sos"), x)
def hp(x, fc, o=2): return sosfilt(butter(o, fc, btype="high", fs=SR, output="sos"), x)
def noise(n): return rng.normal(0, 1, n).astype(np.float32)

# ------------------------------------------------------------------ SFX primitives
def sweep_noise(dur, f0, f1, q=1.45):
    n = int(dur * SR); nz = noise(n); out = np.zeros(n, np.float32)
    hop = int(0.03 * SR); win = np.hanning(2 * hop).astype(np.float32)
    for k in range(0, n - 2 * hop, hop):
        fc = f0 * (f1 / f0) ** (k / n)
        out[k:k + 2 * hop] += sosfilt(sos_bp(fc / 1.4, fc * q), nz[k:k + 2 * hop] * win)
    return out

def whoosh(dur, f0, f1):
    s = sweep_noise(dur, f0, f1); u = np.linspace(0, 1, len(s), dtype=np.float32)
    air = lp(noise(len(s)), 900) * 0.25
    env = np.sin(np.pi * u ** 0.85).astype(np.float32) ** 2
    return (s * 0.9 + air) * env

def key_thock(heavy=1.0):
    t = tv(0.1); nz = noise(len(t))
    click = sosfilt(sos_bp(1600, 5200), nz) * np.exp(-t * 360)
    thump = np.sin(2 * np.pi * rng.uniform(140, 210) * t) * np.exp(-t * 65) * 0.8 * heavy
    return (click * 0.8 + thump) * rng.uniform(0.75, 1.0)

def mouse_click():
    d = key_thock(0.4); t = tv(0.06); up = hp(noise(len(t)), 2500) * np.exp(-t * 500) * 0.35
    out = np.zeros(int(0.2 * SR), np.float32); out[:len(d)] += d
    i = int(0.075 * SR); out[i:i + len(up)] += up
    return out

def woodtick():
    t = tv(0.06)
    return (np.sin(2 * np.pi * rng.uniform(900, 1250) * t) * np.exp(-t * 110)
            + hp(noise(len(t)), 3500) * np.exp(-t * 400) * 0.3) * 0.8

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
    out = np.zeros(int(dur * SR), np.float32); t = 0.0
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
    n = int(dur * SR); u = np.linspace(0, 1, n, dtype=np.float32)
    s = sweep_noise(dur, 350, 11000)[:n] * u ** 2.6
    tone = np.sin(2 * np.pi * np.cumsum(180 * (2200 / 180) ** u) / SR) * 0.18 * u ** 3
    return s * 0.9 + tone

def downlifter(dur):
    n = int(dur * SR); u = np.linspace(0, 1, n, dtype=np.float32)
    return sweep_noise(dur, 9000, 300)[:n] * (1 - u) ** 1.8 * 0.8

def chime(f=880, dur=1.1):
    """Lonceng lembut (end-card / cutout), bukan 'ding' murah."""
    t = tv(dur)
    out = np.zeros(len(t), np.float32)
    for k, a in ((1.0, 1.0), (2.01, 0.42), (3.00, 0.24), (4.03, 0.12)):
        out += a * np.sin(2 * np.pi * f * k * t) * np.exp(-t * (2.2 + k * 0.55))
    return out * np.minimum(1, t * 320)

# Deep cinematic impact for 0.0-1.3s dead zone
def opening_impact():
    t = tv(1.4)
    # sub boom
    sub = np.sin(2 * np.pi * np.cumsum(55 + 70 * np.exp(-t * 8)) / SR) * np.exp(-t * 2.0)
    # metallic transient
    metal = hp(noise(len(t)), 2000) * np.exp(-t * 40) * 0.6
    # reverse swell into first beat
    u = np.linspace(0, 1, len(t), dtype=np.float32)
    swell = sweep_noise(1.4, 200, 6000)[:len(t)] * u ** 3.5 * 0.4
    return (sub * 0.7 + metal + swell) * np.minimum(1, t * 600)

# Shutter/camera click SFX for card gallery
def shutter_click():
    t = tv(0.15)
    mech = sosfilt(sos_bp(2000, 8000), noise(len(t))) * np.exp(-t * 120)
    mirror = np.sin(2 * np.pi * 4500 * t) * np.exp(-t * 300) * 0.5
    return (mech * 0.9 + mirror) * 1.2

def make_ir(rt=1.25, pre=0.018):
    n = int(rt * 1.3 * SR); t = np.arange(n) / SR
    irs = []
    for _ in range(2):
        ir = lp(noise(n), 6500) * np.exp(-t * 6.9 / rt)
        sh = int(pre * SR); ir = np.concatenate([np.zeros(sh), ir])[:n]
        irs.append(ir / np.sqrt((ir ** 2).sum() + 1e-12))
    return irs

# ------------------------------------------------------------------ Load sampled SFX
def load_sfx_file(path, max_dur=3.0):
    """Load an external audio file, return mono float32 at SR"""
    try:
        raw = subprocess.run(
            ["ffmpeg", "-v", "error", "-t", str(max_dur), "-i", path,
             "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"],
            capture_output=True, timeout=10
        ).stdout
        if len(raw) < 100: return None
        return np.frombuffer(raw, np.float32).copy()
    except:
        return None

# ------------------------------------------------------------------ SFX schedule
def build_sfx(sfx_dir=None):
    # --- 0.0-1.3s: Fill the dead zone with cinematic opening
    place(opening_impact(), 0.0, 0.65)
    place(glitch(0.45), 0.0, 0.42, pan=-0.2, pan_to=0.3)
    place(reverse_riser(2.0), 0.15, 0.30)

    # --- HOOK 0-2.5s: pattern interrupt + glitch teks (sync dengan burst visual)
    for i, ch in enumerate("100% AURA. NO FAKE SMILE."):
        if ch != " ": place(key_thock(0.6), 0.8 + i / 26, 0.08, pan=float(rng.uniform(-.3, .3)))
    for _tb in (1.02, 1.44, 1.86, 2.28):
        place(glitch(0.075), _tb, 0.16, pan=(0.5 if int(_tb * 10) % 2 else -0.5))
    place(glitch(0.42), 1.85, 0.26, pan=0.2, pan_to=-0.3)
    place(whoosh(0.55, 300, 3500), 1.95, 0.42, -0.6, 0.6)

    # --- Kamera & maskot fly-through
    for i, (t, d, a, b) in enumerate([
        (2.42, .7, 500, 2600), (3.15, .4, 700, 3600), (3.75, .4, 800, 4000),
        (4.8, .5, 500, 2600), (6.2, .6, 400, 3800), (8.0, .6, 500, 3000),
        (9.4, .5, 700, 4200), (13.3, .5, 500, 5200)
    ]):
        place(whoosh(d, a, b), vt(t), .28, -0.5 if i % 2 else 0.5, 0.5 if i % 2 else -0.5)

    # Maskot hop & land — pakai jadwal yang SAMA dengan renderer (v11.2)
    _hop_pairs = [(TAKE[0], LAND[0])] + [(LAND[i] - 0.18, LAND[i]) for i in (1, 2, 3, 4)] \
                 + [(5.05, LAND[5]), (5.90, LAND[6])]
    for i, (t0, t1) in enumerate(_hop_pairs):
        pn = float(np.clip((i - 3.5) * 0.18, -0.6, 0.6))
        place(fwip(), vt(t0), .22, pn)
        place(slap(), vt(t1), .38, pn)
        place(bubble(480 + i * 40, 1400 + i * 60), vt(t1), .16, pn)

    for t in (LAND[2] + 0.03, LAND[4] + 0.03):
        place(mouse_click(), vt(t), .50)

    # Glow activation
    place(whoosh(.7, 1200, 8500), vt(LAND[5]) - 0.1, .24)
    place(whomp(110, 60, .5), vt(LAND[5]), .22)
    sparkle(vt(LAND[5]), vt(8.4), 22, .06)

    # Timeline scrub
    for i in range(6):
        place(key_thock(1.2), vt(6.2 + i / 8.5), .14, pan=-0.15 + i * 0.06)

    # Identity text (video 11.5-14.5) — ketikan lembut
    for i, ch in enumerate("Idea. Execute. Results,"):
        if ch != " ": place(key_thock(0.3), 11.98 + i * 0.040, .035)
    for i, ch in enumerate("Hi, I'm Armuzz"):
        if ch != " ": place(key_thock(0.3), 12.50 + i * 0.038, .030)
    # v11.2: kartu build-log BESAR masuk ~14.45 (ganti tick ARMUZZ yang dulu)
    place(reverse_riser(0.45), 14.08, .16)
    place(whoosh(.55, 600, 5200), 14.42, .32, -0.3, 0.3)
    place(chime(880, .7), 14.56, .085)
    place(woodtick(), 16.92, .14, -0.3)

    # Build-up → DROP
    place(reverse_riser(1.5), DROP_V - 1.55, .40)
    for t in (B(24), B(25)):
        place(whomp(120, 60, .35), t, .28)
    place(whoosh(.4, 600, 7000), DROP_V - .45, .38)
    place(bubble(900, 300), vt(15.12), .38)
    place(cine_boom(), DROP_V, .90)
    place(whoosh(1.0, 6000, 400), DROP_V, .32)

    # Hero identity reveal
    place(whoosh(.7, 500, 5200), vt(15.4), .24)
    sparkle(vt(15.4), vt(19.6), 36, .05)
    place(whoosh(.6, 900, 4200), vt(16.4), .22)
    place(woodtick(), vt(16.55), .12)
    place(woodtick(), vt(17.35), .12)
    for i in range(3):
        place(bubble(700 + i * 120, 1700 + i * 100), vt(18.2 + i * .25), .24, pan=-0.4 + i * 0.4)

    # 5 kartu foto: shutter click + slap pada setiap hit
    for i, ct in enumerate(CARD_T):
        place(shutter_click(), ct, .50, -0.5 if i % 2 == 0 else 0.5)
        place(slap(), ct, .35, -0.5 if i % 2 == 0 else 0.5)
        # Card 5 (hero center) gets extra boom
        if i == 4:
            place(whomp(90, 42, 0.6), ct, .40)
            place(cine_boom(), ct, .30)

    place(downlifter(2.0), vt(19.6), .35)

    # --- Outro + CTA + QRIS (v11: semua dihitung pada WAKTU VIDEO, 22-30s)
    for i, ch in enumerate("Hi, I'm Armuzz"):
        if ch != " ": place(key_thock(0.4), 21.30 + i * 0.038, .070)
    for i, ch in enumerate("Idea. Execute. Results,"):
        if ch != " ": place(key_thock(0.4), 21.66 + i * 0.028, .070)
    for i, ch in enumerate("Special To You."):
        if ch != " ": place(key_thock(0.35), 22.11 + i * 0.021, .045)
    for i, ch in enumerate("Arya Musthofa Roja"):
        if ch != " ": place(key_thock(0.35), 22.46 + i * 0.025, .050)
    # Cutout masuk dari kanan
    place(whoosh(.65, 500, 5200), 21.70, .26, -0.3, 0.4)
    place(chime(760, .9), 21.90, .10)
    # Chip lokasi/kontak
    place(woodtick(), 23.00, .16, -0.2)
    place(woodtick(), 23.20, .16, 0.2)
    # CTA pop
    place(bubble(620, 1800), 23.55, .34, 0.1)
    sparkle(23.55, 24.60, 14, .045)
    place(bubble(600, 1800), 25.60, .32, 0.0)
    sparkle(25.60, 27.30, 16, .050)
    # isi celah 24.6-25.5 & 26.1-27.1 supaya tidak ada 0.5s tanpa SFX
    sparkle(24.60, 25.55, 10, .030)
    sparkle(26.10, 27.10, 10, .032)
    # --- QRIS end-card (27.58-29.4)
    place(reverse_riser(0.75), 27.42, .26)
    place(whoosh(.55, 300, 4200), 27.55, .34, -0.4, 0.4)
    place(chime(660, 1.1), 27.70, .17)
    place(chime(990, 0.9), 27.86, .09)
    sparkle(27.72, 29.10, 22, .050)
    # Loop bridge
    place(downlifter(0.7), 29.30, .24)

    # --- Load sampled SFX from device if available
    if sfx_dir:
        _load_sampled_sfx(sfx_dir)

def _load_sampled_sfx(sfx_dir):
    """Try to load vine-boom and other impact SFX from Download folder"""
    candidates = {
        "vine-boom": ["vine-boom*.mp3", "Vine-boom*.mp3"],
        "core-sound": ["core-sound*.mp3"],
        "bone-crack": ["bone-crack*.mp3"],
    }
    for name, patterns in candidates.items():
        for pat in patterns:
            files = glob.glob(os.path.join(sfx_dir, pat))
            if files:
                sig = load_sfx_file(files[0])
                if sig is not None:
                    # Place at key impact moments
                    if "vine" in name or "core" in name:
                        place(sig, DROP_V, .15)  # subtle layer at drop
                    if "bone" in name or "crack" in name:
                        # Layer at card hits
                        for ct in CARD_T[:3]:
                            place(sig[:int(0.3 * SR)], ct, .08, pan=float(rng.uniform(-0.4, 0.4)))
                break

# ------------------------------------------------------------------ Music loader
def load_music(path):
    raw = subprocess.run(
        ["ffmpeg", "-v", "error", "-t", str(DUR + 0.5), "-i", path,
         "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"],
        capture_output=True
    ).stdout
    m = np.frombuffer(raw, np.float32).reshape(-1, 2)[:N].copy()
    if len(m) < N:
        m = np.vstack([m, np.zeros((N - len(m), 2), np.float32)])
    # Normalize
    m *= 0.22 / max(1e-6, float(np.sqrt((m ** 2).mean())))
    tt = np.arange(N) / SR
    # Fade in (quick) & fade out at tail
    g = np.minimum(1, tt / 0.05) * np.minimum(1, (DUR - tt) / 1.2)
    return m * g[:, None]

# ------------------------------------------------------------------ Master
def master(out_path, music_path, sfx_dir=None):
    build_sfx(sfx_dir)
    irs = make_ir()

    # Apply reverb to SFX
    wet = [fftconvolve(SFX[c], irs[c])[:N] for c in range(2)]
    sfx = [SFX[c] + 0.50 * wet[c] for c in range(2)]

    # Load & mix music
    mus = load_music(music_path)
    out = np.stack([mus[:, c] + 0.95 * sfx[c] for c in range(2)], 1)

    # Soft clip + normalize
    out = np.tanh(out * 1.1) / 1.1
    out = out / max(1e-6, np.abs(out).max()) * 0.92

    # --- Loudness balance (short-term RMS) -------------------------------
    # Menyeimbangkan segmen lembut (mis. 0-3s) dengan bagian drop tanpa
    # merusak dinamika: hanya boost/cut terbatas, kurva gain dihaluskan.
    win = int(0.5 * SR)          # jendela analisis 500 ms
    hop = int(0.1 * SR)          # hop 100 ms
    mono = out.mean(1)
    n = len(mono)
    n_env = max(1, n // hop + 1)
    TARGET_RMS = 0.225           # ~ -13 dBFS short-term
    # Only lift quiet passages; never squash the drop (that would kill the
    # dynamics / impact of the music).
    MAX_BOOST_DB, MAX_CUT_DB = 5.0, 0.0
    env_db = np.empty(n_env, np.float32)
    for i in range(n_env):
        a = max(0, i * hop - win // 2); b = min(n, a + win)
        seg = mono[a:b]
        r = float(np.sqrt((seg ** 2).mean())) if len(seg) else 0.0
        env_db[i] = 20 * math.log10(max(r, 1e-6))
    gain_db = np.clip(20 * math.log10(TARGET_RMS) - env_db, MAX_CUT_DB, MAX_BOOST_DB)
    # Haluskan kurva gain (~0.6s sigma) supaya tidak "pumping"
    sig = max(1, int(0.6 * SR / hop))
    kk = np.exp(-0.5 * (np.arange(-3 * sig, 3 * sig + 1) / sig) ** 2); kk /= kk.sum()
    gain_db = np.convolve(np.pad(gain_db, (3 * sig, 3 * sig), mode="edge"), kk, mode="same")[3 * sig:3 * sig + n_env]
    gcurve = 10 ** (np.interp(np.arange(n), np.arange(n_env) * hop, gain_db) / 20.0)
    out = out * gcurve[:, None]
    # Glue/limiter: tanh memangkas puncak tanpa menurunkan RMS (bagian pelan
    # hampir linier). 1/1.5 = 0.667 (-3.5 dBFS) -> AAC true peak ~ -1.3 dBTP.
    out = np.tanh(out * 1.5) / 1.5
    # Final normalisasi ke sample peak 0.55 (-5.2 dBFS). AAC 192k menambah
    # ~+3.5 dB intersample overshoot pada konten transient ini, jadi hasil
    # akhir ≈ -1.5 dBTP dan ≈ -14.3 LUFS (setara v10: -1.77 dBTP / -14.2 LUFS).
    pk = float(np.abs(out).max())
    if pk > 1e-9:
        out = out * (0.53 / pk)

    # Write 16-bit WAV
    wavfile.write(out_path, SR, (out * 32767).astype(np.int16))

    # Print RMS per 3s segment
    for s in range(0, int(DUR), 3):
        e = min(s + 3, int(DUR))
        seg = out[s * SR:e * SR]
        if len(seg) > 0:
            print(f"{s:2d}-{e:2d}s rms={np.sqrt((seg**2).mean()):.3f} peak={np.abs(seg).max():.2f}")
    print(f"Total duration: {DUR}s, SR: {SR}Hz")

if __name__ == "__main__":
    out = sys.argv[1]
    music = sys.argv[2]
    sfx_d = sys.argv[3] if len(sys.argv) > 3 else None
    master(out, music, sfx_d)
