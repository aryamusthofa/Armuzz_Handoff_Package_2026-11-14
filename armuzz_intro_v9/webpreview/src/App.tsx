import { useEffect, useMemo, useRef, useState } from "react";
import {
  BOUNDARIES,
  SCENE_MOTION,
  STUCK,
  TRANSITIONS,
  type TransitionId,
} from "./transitions";

type Frame = { i: number; t: number; scene: string };
type Manifest = {
  landscape: Frame[];
  portrait: Frame[];
  scenes: [number, number, string][];
  duration: number;
};

const COLORS = ["#ff4a63", "#ff8a5c", "#c46bff", "#4aa8ff", "#3ddc97", "#ffd166"];

function fmt(t: number) {
  const m = Math.floor(t / 60);
  const s = t % 60;
  return `${m}:${s.toFixed(2).padStart(5, "0")}`;
}

export default function App() {
  const [m, setM] = useState<Manifest | null>(null);
  const [mode, setMode] = useState<"landscape" | "portrait">("landscape");
  const [t, setT] = useState(0);
  const [playing, setPlaying] = useState(false);
  const [speed, setSpeed] = useState(1);
  const [idx, setIdx] = useState(0);
  const [prevIdx, setPrevIdx] = useState(0);
  const [anim, setAnim] = useState<string>("");
  const [lab, setLab] = useState<TransitionId>("wipe");
  const raf = useRef<number | null>(null);
  const last = useRef<number>(0);

  useEffect(() => {
    fetch("/manifest.json")
      .then((r) => r.json())
      .then((d: Manifest) => setM(d))
      .catch(() => setM(null));
  }, []);

  const list = useMemo<Frame[]>(
    () => (m ? (mode === "landscape" ? m.landscape : m.portrait) : []),
    [m, mode]
  );

  const nearest = (time: number) => {
    if (!list.length) return 0;
    let best = 0;
    let bd = Infinity;
    for (const f of list) {
      const d = Math.abs(f.t - time);
      if (d < bd) {
        bd = d;
        best = f.i;
      }
    }
    return best;
  };

  const frameFor = (i: number) =>
    list.find((f) => f.i === i) ?? list[0];

  useEffect(() => {
    if (!list.length) return;
    setIdx(nearest(t));
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [list]);

  // playback
  useEffect(() => {
    if (!playing || !m) return;
    last.current = performance.now();
    const tick = (now: number) => {
      const dt = ((now - last.current) / 1000) * speed;
      last.current = now;
      setT((prev) => {
        const nt = prev + dt;
        if (nt >= m.duration) {
          setPlaying(false);
          return m.duration;
        }
        return nt;
      });
      raf.current = requestAnimationFrame(tick);
    };
    raf.current = requestAnimationFrame(tick);
    return () => {
      if (raf.current) cancelAnimationFrame(raf.current);
    };
  }, [playing, speed, m]);

  // frame + transition on change
  useEffect(() => {
    if (!list.length) return;
    const ni = nearest(t);
    if (ni !== idx) {
      const prevT = frameFor(idx)?.t ?? 0;
      const curT = frameFor(ni)?.t ?? 0;
      const b = BOUNDARIES.find((x) => prevT < x.at && curT >= x.at);
      setPrevIdx(idx);
      setIdx(ni);
      if (b) {
        const cls = TRANSITIONS.find((x) => x.id === b.transition)?.cls ?? "t-fade";
        setAnim("");
        // restart animation on next tick
        requestAnimationFrame(() => setAnim(cls));
      } else {
        setAnim("");
      }
    }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [t, list]);

  if (!m) {
    return (
      <div className="wrap">
        <div className="empty">
          <h2>Manifest belum ada</h2>
          <p>
            Jalankan <code>python3 make_preview.py 0.75</code> dulu, lalu copy
            folder <code>preview/</code> ke <code>webpreview/public/</code>.
          </p>
        </div>
      </div>
    );
  }

  const cur = frameFor(idx);
  const prev = frameFor(prevIdx);
  const src = (i: number) =>
    (mode === "landscape" ? "/frames/" : "/portrait/") +
    String(i).padStart(3, "0") +
    ".jpg";

  const sceneColor = (name: string) => {
    const i = m.scenes.findIndex((s) => s[2] === name);
    return COLORS[(i < 0 ? 0 : i) % COLORS.length];
  };

  return (
    <div className="wrap">
      <header>
        <div className="brand">
          <b>ARMUZZ</b>
          <span>v10 · TSX preview</span>
        </div>
        <div className="seg">
          <button
            className={mode === "landscape" ? "on" : ""}
            onClick={() => setMode("landscape")}
          >
            16:9
          </button>
          <button
            className={mode === "portrait" ? "on" : ""}
            onClick={() => setMode("portrait")}
          >
            9:16
          </button>
        </div>
      </header>

      <main>
        <section className={`stage ${mode}`}>
          <img className="layer base" src={src(prev.i)} alt="" />
          <img
            key={`${cur.i}-${anim}`}
            className={`layer top ${anim}`}
            src={src(cur.i)}
            alt=""
          />
          <div className="badge" style={{ borderColor: sceneColor(cur.scene) }}>
            {cur.scene}
          </div>
          <div className="tc">{fmt(cur.t)}</div>
        </section>

        <section className="controls">
          <div className="track">
            {m.scenes.map((s, i) => (
              <div
                key={i}
                title={s[2]}
                style={{
                  width: `${((s[1] - s[0]) / m.duration) * 100}%`,
                  background: COLORS[i % COLORS.length],
                }}
              />
            ))}
            <i style={{ left: `${(t / m.duration) * 100}%` }} />
          </div>
          <input
            type="range"
            min={0}
            max={m.duration}
            step={0.01}
            value={t}
            onChange={(e) => {
              setPlaying(false);
              setT(parseFloat(e.target.value));
            }}
          />
          <div className="row">
            <button className="btn" onClick={() => setPlaying((p) => !p)}>
              {playing ? "❚❚ Pause" : "▶ Play"}
            </button>
            <button className="btn ghost" onClick={() => setT(0)}>
              ⏮
            </button>
            <button
              className="btn ghost"
              onClick={() => setSpeed((s) => (s === 1 ? 0.5 : s === 0.5 ? 2 : 1))}
            >
              {speed}×
            </button>
            <span className="spacer" />
            <small>
              {idx + 1}/{list.length} frame · {fmt(cur.t)}
            </small>
          </div>
          <div className="legend">
            {m.scenes.map((s, i) => (
              <span key={i}>
                <i className="dot" style={{ background: COLORS[i % COLORS.length] }} />
                {s[2]}
              </span>
            ))}
          </div>
        </section>

        <section className="grid2">
          <div className="card">
            <h3>Transisi per batas scene</h3>
            <table>
              <thead>
                <tr>
                  <th>Detik</th>
                  <th>Dari → Ke</th>
                  <th>Transisi</th>
                </tr>
              </thead>
              <tbody>
                {BOUNDARIES.map((b) => (
                  <tr key={b.at}>
                    <td className="mono">{b.at.toFixed(1)}s</td>
                    <td>
                      {b.from} → {b.to}
                    </td>
                    <td>
                      <span className="pill">
                        {TRANSITIONS.find((x) => x.id === b.transition)?.label}
                      </span>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
            <p className="hint">
              Semua transisi <b>tidak</b> disamakan fade — dipilih per bagian.
            </p>
          </div>

          <div className="card">
            <h3>Animasi di dalam scene</h3>
            <ul className="motion">
              {Object.entries(SCENE_MOTION).map(([k, v]) => (
                <li key={k}>
                  <b style={{ color: sceneColor(k) }}>{k}</b>
                  <div>{v.join(" · ")}</div>
                </li>
              ))}
            </ul>
          </div>
        </section>

        <section className="card">
          <h3>Transition Lab — klik untuk lihat</h3>
          <div className="labs">
            {TRANSITIONS.map((tr) => (
              <button
                key={tr.id}
                className={`labbtn ${lab === tr.id ? "on" : ""}`}
                onClick={() => setLab(tr.id)}
              >
                {tr.label}
              </button>
            ))}
          </div>
          <div className="labstage">
            <div className="labinner">
              <img src={src(16)} alt="" />
              <img
                key={lab}
                className={`labtop ${TRANSITIONS.find((x) => x.id === lab)?.cls}`}
                src={src(24)}
                alt=""
              />
              <span className="labtag">
                {TRANSITIONS.find((x) => x.id === lab)?.desc}
              </span>
            </div>
          </div>
        </section>

        <section className="grid2">
          <div className="card warn">
            <h3>Zona “stuck” hasil audit</h3>
            <ul className="motion">
              {STUCK.map((s) => (
                <li key={s.from}>
                  <b>{s.from}s – {s.to}s</b>
                  <div>{s.note}</div>
                </li>
              ))}
            </ul>
            <p className="hint">
              Target perbaikan: tidak ada frame diam &gt; 1.2s.
            </p>
          </div>
          <div className="card">
            <h3>Rencana perbaikan (belum di-encode)</h3>
            <ol className="plan">
              <li>Kamera push-in + partikel mengalir di X (12–16.5s)</li>
              <li>Outro: CTA pulse, cutout breath/sway, glow berputar</li>
              <li>Layar monitor pakai <code>Frame7-11ReferenceBackground.jpg</code></li>
              <li>Gerak kamera diperlambat: yaw ±18°, pitch ≤34°, roll ±5°</li>
              <li>100 foto disebar ke hook / editor / identity</li>
            </ol>
          </div>
        </section>
      </main>
    </div>
  );
}
