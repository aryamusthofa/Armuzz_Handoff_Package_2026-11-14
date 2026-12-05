#!/usr/bin/env python3
# warpmap.py v9 — Peta waktu animasi (orig) → waktu video, dikunci ke grid lagu.
# Grid: 8th-note tiap 0.2716s, hit pertama di 2.23s (k=0); drop lagu = k34 = 11.464s.
# Durasi video: 28.5s (dari 24.0s di v8).
import numpy as np
from scipy.interpolate import PchipInterpolator

G0, P = 2.23, 0.2716
def G(k): return G0 + P * k

VDUR = 30.0     # durasi video v11 (s) — user minta genap 30 detik

# Anchors: (waktu_orig_animasi, waktu_video)
# Diperluas untuk 28.5s — menambahkan ruang di outro/CTA dan loop bridge
ANCHORS = [
    (0,     0),
    (2.42,  G(0)),       # 2.230
    (3.01,  G(2)),       # 2.773
    (3.59,  G(4)),       # 3.316
    (4.17,  G(6)),       # 3.860
    (4.75,  G(8)),       # 4.403
    (5.33,  G(10)),      # 4.946
    (7.07,  G(15)),      # 6.304
    (10.55, G(24)),      # 8.748
    (14.61, G(32)),      # 10.921
    (15.19, G(34)),      # 11.464 — DROP
    (15.4,  G(35)),      # 11.736
    (16.4,  G(39)),      # 12.822
    (17.3,  G(42)),      # 13.636
    # 5 shutter hits — kartu foto real-life
    (17.44, G(56)),      # 17.440 — card 1 hit
    (17.98, G(58)),      # 17.984 — card 2 hit
    (18.52, G(60)),      # 18.522 — card 3 hit
    (19.07, G(62)),      # 19.069 — card 4 hit
    (19.61, G(64)),      # 19.608 — card 5 hero
    # Outro/CTA region
    (21.9,  G(73)),      # 22.057
    (22.6,  G(76)),      # 22.871
    (24.0,  G(81)),      # 24.228
    (24.7,  G(84)),      # 25.043
    (25.6,  G(88)),      # 26.129
    (27.0,  G(93)),      # 27.487
    (28.0,  28.5),       # 28.500 — akhir master v9/v10
    (30.0,  30.0),       # 30.000 — ekor v11 (QRIS end card)
]

_o = np.array([a for a, _ in ANCHORS], float)
_v = np.array([b for _, b in ANCHORS], float)
_vt = PchipInterpolator(_o, _v)
_ot = PchipInterpolator(_v, _o)

def vt(orig):
    """orig animation time → video time"""
    return float(_vt(min(max(orig, 0), _o[-1])))

def ot(video):
    """video time → orig animation time"""
    return float(_ot(min(max(video, 0), VDUR)))

DROP_V = G(34)        # 11.464 — drop in video time

# 5 kartu foto menghantam tepat di shutter hits lagu
CARD_T  = [G(56), G(58), G(60), G(62), G(64)]   # 17.440, 17.984, 18.522, 19.069, 19.608
FLASH_T = [G(0), G(30)] + CARD_T
EXIT_V  = G(68)       # ~20.694 — kartu mulai keluar

if __name__ == "__main__":
    print(f"DROP_V {DROP_V:.3f}")
    print(f"CARD_T {[round(c, 3) for c in CARD_T]}")
    print(f"EXIT_V {EXIT_V:.3f}")
    print(f"VDUR {VDUR}")
    for a, b in zip(ANCHORS[:-1], ANCHORS[1:]):
        dv = b[1] - a[1]
        if dv > 0:
            speed = (b[0] - a[0]) / dv
        else:
            speed = 0
        print(f"orig {a[0]:5.2f}-{b[0]:5.2f} → video {a[1]:6.3f}-{b[1]:6.3f}  speed {speed:.2f}x")
