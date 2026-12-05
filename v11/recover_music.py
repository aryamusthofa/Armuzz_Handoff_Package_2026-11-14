"""Pulihkan musik (tanpa SFX v9) dari mix v9: SFX v9 sintetis & deterministik → direproduksi persis lalu dikurangi
setelah membalik rantai master (tanh, normalisasi, kurva gain RMS, limiter)."""
import sys, math, numpy as np
sys.path.insert(0, "/home/claude/extract/Armuzz_Handoff_Package_2026-11-14/armuzz_intro_v9")
import armuzz_audio_v9 as A
from scipy.io import wavfile
from scipy.signal import fftconvolve
SR, N = A.SR, A.N
sr, m = wavfile.read("/home/claude/extract/Armuzz_Handoff_Package_2026-11-14/armuzz_intro_v9/scratch/audio_v9.wav")
M = m.astype(np.float64) / 32768; assert sr == SR; M = M[:N] if len(M) >= N else np.vstack([M, np.zeros((N - len(M), 2))])
print("mix peak", np.abs(M).max().round(4), "len", len(M) / SR)
A.build_sfx(None); irs = A.make_ir()
sfx = np.stack([A.SFX[c] + 0.5 * fftconvolve(A.SFX[c], irs[c])[:N] for c in range(2)], 1).astype(np.float64)
def gcurve_of(out):
    win, hop = int(0.5 * SR), int(0.1 * SR); mono = out.mean(1); n = len(mono); n_env = n // hop + 1
    env = np.empty(n_env)
    for i in range(n_env):
        a = max(0, i * hop - win // 2); seg = mono[a:min(n, a + win)]
        env[i] = 20 * math.log10(max(float(np.sqrt((seg ** 2).mean())) if len(seg) else 0, 1e-6))
    gdb = np.clip(20 * math.log10(0.225) - env, 0.0, 5.0)
    sig = max(1, int(0.6 * SR / hop)); kk = np.exp(-0.5 * (np.arange(-3 * sig, 3 * sig + 1) / sig) ** 2); kk /= kk.sum()
    gdb = np.convolve(np.pad(gdb, (3 * sig, 3 * sig), mode="edge"), kk, mode="same")[3 * sig:3 * sig + n_env]
    return 10 ** (np.interp(np.arange(n), np.arange(n_env) * hop, gdb) / 20.0)
pre = M.copy()
for _ in range(6):                      # balik kurva gain (iteratif); kurva dihitung dari sinyal pra-gain yang puncaknya 0.92
    pre_n = pre / max(1e-9, np.abs(pre).max()) * 0.92
    g = gcurve_of(pre_n); pre = M / g[:, None]
pre = pre / np.abs(pre).max() * 0.92
tt = np.arange(N) / SR; fade = np.minimum(1, tt / 0.05) * np.minimum(1, (A.DUR - tt) / 1.2)
target = 0.22 * math.sqrt((fade ** 2).mean())
best = None
for S in np.linspace(1.02, 3.0, 400):
    u = np.clip(1.1 * pre / S, -0.999, 0.999); z = np.arctanh(u) / 1.1
    mus = z - 0.95 * sfx; r = math.sqrt((mus ** 2).mean()); e = abs(r - target)
    if best is None or e < best[0]: best = (e, S, mus)
e, S, mus = best; print("S=%.3f rms err %.4f (target %.4f)" % (S, e, target))
# diagnostik: energi 20-90 Hz di sekitar drop (11.46-11.9) sebelum/sesudah, dan puncak
from scipy.signal import butter, sosfiltfilt
def bass(x, a, b): s = sosfiltfilt(butter(3, [20, 90], btype="band", fs=SR, output="sos"), x.mean(1)); return float(np.sqrt((s[int(a * SR):int(b * SR)] ** 2).mean()))
for a, b in ((11.46, 11.9), (11.9, 12.4), (3.0, 3.4), (17.4, 17.8), (24.0, 24.4)):
    print("bass %.2f-%.2f  mix %.4f  music_est %.4f" % (a, b, bass(M, a, b), bass(mus, a, b)))
# musik penuh-fade: bagi fade di ujung (aman sampai g>=0.5 → t<=27.9)
mus_f = mus / np.maximum(fade, 0.5)[:, None]
np.save("music_bed.npy", mus_f.astype(np.float32)); print("saved; peak", np.abs(mus_f).max().round(3), "rms", np.sqrt((mus_f[:int(27.9*SR)]**2).mean()).round(4))
