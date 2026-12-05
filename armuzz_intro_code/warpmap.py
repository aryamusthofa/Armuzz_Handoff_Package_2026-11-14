# Peta waktu: waktu asli animasi (orig) -> waktu video, dikunci ke grid lagu AUD-20261112-WA0942
# Grid: hit 8th-note tiap 0.2716 dtk, hit pertama di 2.23 dtk (k=0); drop lagu = k34 = 11.464 dtk.
import numpy as np
from scipy.interpolate import PchipInterpolator
G0, P = 2.23, 0.2716
def G(k): return G0 + P * k
VDUR = 24.0
ANCHORS = [(0, 0), (2.42, G(0)), (3.01, G(2)), (3.59, G(4)), (4.17, G(6)), (4.75, G(8)), (5.33, G(10)),
           (7.07, G(15)), (10.55, G(24)), (14.61, G(32)), (15.19, G(34)), (15.4, G(35)), (16.4, G(39)),
           (17.3, G(42)), (18.2, G(46)), (18.7, G(48)), (19.6, G(51)), (21.9, G(60)), (22.6, G(63)),
           (24.0, G(68)), (24.7, G(71)), (25.6, G(75)), (27.0, VDUR)]
_o = np.array([a for a, _ in ANCHORS], float); _v = np.array([b for _, b in ANCHORS], float)
_vt = PchipInterpolator(_o, _v); _ot = PchipInterpolator(_v, _o)
def vt(orig): return float(_vt(min(max(orig, 0), 27.0)))      # orig -> waktu video
def ot(video): return float(_ot(min(max(video, 0), VDUR)))    # waktu video -> orig
DROP_V = G(34)
CARD_T = [G(37), G(41), G(44), G(48)]       # 12.28, 13.37, 14.18, 15.27 (hit lagu)
FLASH_T = [G(0), G(30)] + CARD_T
EXIT_V = G(51)
if __name__ == "__main__":
    print("DROP_V %.3f" % DROP_V, "| LAND video:", [round(vt(x), 3) for x in (3.01, 3.59, 4.17, 4.75, 5.33, 7.07, 10.55, 14.61)])
    for a, b in zip(ANCHORS[:-1], ANCHORS[1:]): print("orig %5.2f-%5.2f -> video %6.3f-%6.3f  kecepatan %.2fx" % (a[0], b[0], a[1], b[1], (b[0]-a[0])/(b[1]-a[1])))
