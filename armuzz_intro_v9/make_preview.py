#!/usr/bin/env python3
"""make_preview.py — build a storyboard preview from the real renderer.

Renders N stills straight from armuzz_intro_v9.render_frame (same code path as
the final video) plus portrait frames from make_portrait.compose, then writes
them as small JPEGs + a manifest for preview/index.html.

No video is encoded here.
"""
import json
import os
import sys

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import armuzz_intro_v9 as V          # noqa: E402
import make_portrait as P            # noqa: E402

OUT = os.path.join(HERE, "preview")
FR = os.path.join(OUT, "frames")
PT = os.path.join(OUT, "portrait")
os.makedirs(FR, exist_ok=True)
os.makedirs(PT, exist_ok=True)

SCENES = [
    (0.0, 2.6, "HOOK — 100% AURA"),
    (2.6, 9.3, "EDITOR FLY-THROUGH"),
    (9.3, 15.0, "IDENTITY"),
    (15.0, 16.9, "X DROP"),
    (16.9, 21.0, "100-PHOTO WALL"),
    (21.0, 28.5, "OUTRO / CONTACT"),
]


def scene_for(t):
    for a, b, n in SCENES:
        if a <= t < b:
            return n
    return SCENES[-1][2]


def main(step=0.75):
    times = [round(i * step, 2) for i in range(int(28.5 / step) + 1)]
    manifest = []
    for i, t in enumerate(times):
        fr = V.render_frame(V.ot(t), t)
        fr.resize((640, 360), Image.LANCZOS).save(
            os.path.join(FR, f"{i:03d}.jpg"), quality=84, optimize=True)
        manifest.append({"i": i, "t": t, "scene": scene_for(t)})
        print(f"landscape {i+1}/{len(times)} t={t}", flush=True)

    pt_times = [0.8, 1.7, 4.0, 7.0, 11.0, 14.0, 17.8, 20.0, 23.0, 26.6]
    pman = []
    for i, t in enumerate(pt_times):
        fr = V.render_frame(V.ot(t), t)
        P.compose(fr, t).resize((360, 640), Image.LANCZOS).save(
            os.path.join(PT, f"{i:03d}.jpg"), quality=84, optimize=True)
        pman.append({"i": i, "t": t, "scene": scene_for(t)})
        print(f"portrait {i+1}/{len(pt_times)} t={t}", flush=True)

    with open(os.path.join(OUT, "manifest.json"), "w") as f:
        json.dump({"landscape": manifest, "portrait": pman,
                   "scenes": SCENES, "duration": 28.5}, f, indent=1)
    print("done")


if __name__ == "__main__":
    main(float(sys.argv[1]) if len(sys.argv) > 1 else 0.75)
