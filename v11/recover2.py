import sys, math, numpy as np
sys.path.insert(0, "/home/claude/extract/Armuzz_Handoff_Package_2026-11-14/armuzz_intro_v9")
import armuzz_audio_v9 as A
from scipy.io import wavfile
from scipy.signal import fftconvolve, butter, sosfiltfilt, medfilt
exec(open("recover_music.py").read().split("pre = M.copy()")[0].split("A.build_sfx(None)")[0].split("sr, m = wavfile")[0])  # imports only
SR, N = A.SR, A.N
sr, m = wavfile.read("/home/claude/extract/Armuzz_Handoff_Package_2026-11-14/armuzz_intro_v9/scratch/audio_v9.wav"); M = m.astype(np.float64)/32768
M = M[:N]
A.build_sfx(None); irs = A.make_ir()
sfx = np.stack([A.SFX[c] + 0.5*fftconvolve(A.SFX[c], irs[c])[:N] for c in range(2)], 1).astype(np.float64)
src = open("recover_music.py").read(); ns = {}
exec(src[src.index("def gcurve_of"):src.index("pre = M.copy()")], {"math": math, "np": np, "SR": SR}, ns); gcurve_of = ns["gcurve_of"]
pre = M.copy()
for _ in range(6):
    pn = pre/np.abs(pre).max()*0.92; pre = M/gcurve_of(pn)[:, None]
pre = pre/np.abs(pre).max()*0.92
# LS per window (100 ms Hann, hop 25 ms), per channel
Wn, H = int(0.1*SR), int(0.025*SR); win = np.hanning(Wn); nf = (N-Wn)//H
cc = np.zeros((nf, 2)); en = np.zeros(nf)
for i in range(nf):
    a = i*H
    for c in range(2):
        s = sfx[a:a+Wn, c]*win; p = pre[a:a+Wn, c]*win; d = float((s*s).sum())
        cc[i, c] = float((p*s).sum())/d if d > 1e-9 else np.nan
    en[i] = (sfx[a:a+Wn]**2).mean()
mask = en > 1e-8
cmed = np.nanmedian(cc[mask]) if mask.any() else 0.5; print("median c (SFX windows): %.3f" % cmed)
c_t = np.where(mask[:, None], np.nan_to_num(cc, nan=cmed), cmed); c_t = np.clip(c_t, 0.0, 2.0*cmed)
for c in range(2): c_t[:, c] = medfilt(c_t[:, c], 9)
cs = np.stack([np.interp(np.arange(N), (np.arange(nf)*H+Wn//2), c_t[:, c]) for c in range(2)], 1)
mus = pre - cs*sfx
def band(x, lo, hi): return sosfiltfilt(butter(3, [lo, hi], btype="band", fs=SR, output="sos"), x.mean(1))
def env(x): return sosfiltfilt(butter(2, 30, btype="low", fs=SR, output="sos"), np.abs(x))
hb0, hb1 = env(band(pre, 3000, 12000)), env(band(mus, 3000, 12000))
bb0, bb1 = env(band(pre, 30, 120)), env(band(mus, 30, 120))
def pr(t, e): a = int(t*SR); return float(e[a-int(0.04*SR):a+int(0.12*SR)].max()/np.median(e[a-int(0.4*SR):a+int(0.4*SR)]))
print("HF peak/median at old SFX times (mix → music_est):")
for t in (3.32, 3.57, 3.82, 4.08, 4.34, 7.02, 11.46, 17.44, 17.98, 18.52, 19.07, 19.61, 22.9):
    print("  %.2f  HF %.2f → %.2f   BASS %.2f → %.2f" % (t, pr(t, hb0), pr(t, hb1), pr(t, bb0), pr(t, bb1)))
np.save("music_bed2.npy", mus.astype(np.float32))
print("peak", np.abs(mus).max().round(3), "rms", np.sqrt((mus[:int(27*SR)]**2).mean()).round(4), "rms pre", np.sqrt((pre[:int(27*SR)]**2).mean()).round(4))
