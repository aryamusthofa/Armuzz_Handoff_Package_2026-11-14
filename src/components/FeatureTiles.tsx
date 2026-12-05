import React from "react";
import { interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { CYAN, GREEN, MONO, PINK, WA_GREEN, YELLOW } from "../config";
import { THEMES } from "../themes";
import { clamp, countUp, ease, pulse, rand } from "../utils";
import { glass } from "./Glass";
import { TypingDots } from "./Effects";

/* =====================================================================
   KARTU FITUR + 8 VISUAL MINI (semua animasi loop, tanpa teks panjang)
   ===================================================================== */

/* ---------- Speed gauge (ala skor Lighthouse) ---------- */
export const SpeedGauge: React.FC<{ size?: number; start?: number }> = ({
  size = 190,
  start = 0,
}) => {
  const frame = useCurrentFrame();
  const score = countUp(frame, start, start + 40, 0, 100);
  const r = size / 2 - 14;
  const circ = 2 * Math.PI * r;
  const color =
    score < 50 ? PINK : score < 90 ? YELLOW : GREEN;
  return (
    <div style={{ position: "relative", width: size, height: size }}>
      <svg width={size} height={size} style={{ transform: "rotate(-90deg)" }}>
        <circle
          cx={size / 2}
          cy={size / 2}
          r={r}
          fill="none"
          stroke="rgba(255,255,255,0.12)"
          strokeWidth={14}
        />
        <circle
          cx={size / 2}
          cy={size / 2}
          r={r}
          fill="none"
          stroke={color}
          strokeWidth={14}
          strokeLinecap="round"
          strokeDasharray={circ}
          strokeDashoffset={circ * (1 - score / 100)}
          style={{ filter: `drop-shadow(0 0 10px ${color})` }}
        />
      </svg>
      <div
        style={{
          position: "absolute",
          inset: 0,
          display: "flex",
          alignItems: "center",
          justifyContent: "center",
          color,
          fontSize: size * 0.34,
          fontWeight: 900,
          textShadow: `0 0 20px ${color}88`,
        }}
      >
        {score}
      </div>
    </div>
  );
};

/* ---------- 1. Landing: wireframe halaman ---------- */
const LandingVisual: React.FC = () => {
  const frame = useCurrentFrame();
  const w1 = 60 + Math.sin(frame / 9) * 8;
  return (
    <div
      style={{
        width: 300,
        height: 170,
        borderRadius: 20,
        background: "rgba(255,255,255,0.08)",
        border: "2px solid rgba(255,255,255,0.22)",
        padding: 18,
        boxSizing: "border-box",
        display: "flex",
        flexDirection: "column",
        gap: 12,
      }}
    >
      <div style={{ display: "flex", gap: 8, alignItems: "center" }}>
        <div style={{ width: 22, height: 22, borderRadius: 7, background: CYAN }} />
        <div style={{ flex: 1 }} />
        {[0, 1, 2].map((i) => (
          <div
            key={i}
            style={{ width: 28, height: 8, borderRadius: 4, background: "rgba(255,255,255,0.35)" }}
          />
        ))}
      </div>
      <div style={{ height: 16, width: `${w1}%`, borderRadius: 8, background: "#fff" }} />
      <div style={{ height: 16, width: "46%", borderRadius: 8, background: CYAN }} />
      <div style={{ flex: 1 }} />
      <div
        style={{
          height: 28,
          width: 96,
          borderRadius: 14,
          background: GREEN,
          transform: `scale(${pulse(frame, 30, 0.06)})`,
          transformOrigin: "left center",
        }}
      />
    </div>
  );
};

/* ---------- 2. Order: keranjang bertambah ---------- */
const OrderVisual: React.FC = () => {
  const frame = useCurrentFrame();
  const n = 1 + (Math.floor(frame / 16) % 4);
  const bump = 1 + Math.max(0, 1 - (frame % 16) / 6) * 0.25;
  return (
    <div style={{ display: "flex", alignItems: "center", gap: 18 }}>
      <div style={{ position: "relative", fontSize: 120, lineHeight: 1 }}>
        🛒
        <div
          style={{
            position: "absolute",
            right: -22,
            top: -12,
            minWidth: 56,
            height: 56,
            borderRadius: 28,
            background: PINK,
            color: "#fff",
            fontSize: 34,
            fontWeight: 900,
            display: "flex",
            alignItems: "center",
            justifyContent: "center",
            transform: `scale(${bump})`,
            boxShadow: `0 0 24px ${PINK}99`,
          }}
        >
          {n}
        </div>
      </div>
      <div style={{ fontSize: 64 }}>➜</div>
      <div style={{ fontSize: 90 }}>💸</div>
    </div>
  );
};

/* ---------- 3. Themes: 4 swatch bergantian ---------- */
const ThemesVisual: React.FC = () => {
  const frame = useCurrentFrame();
  const active = Math.floor(frame / 18) % 4;
  return (
    <div style={{ display: "flex", gap: 18 }}>
      {THEMES.map((t, i) => {
        const on = i === active;
        return (
          <div
            key={t.name}
            style={{
              width: 70,
              height: 100,
              borderRadius: 22,
              background: `linear-gradient(160deg, ${t.p.page} 50%, ${t.p.accent} 50%)`,
              border: `4px solid ${on ? "#fff" : "rgba(255,255,255,0.25)"}`,
              transform: `translateY(${on ? -14 : 0}px) scale(${on ? 1.12 : 1})`,
              boxShadow: on ? `0 0 30px ${t.p.accent}` : "none",
            }}
          />
        );
      })}
    </div>
  );
};

/* ---------- 4. Speed ---------- */
const SpeedVisual: React.FC = () => <SpeedGauge size={190} start={4} />;

/* ---------- 5. Chat: bubble WhatsApp ---------- */
const ChatVisual: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const typing = (frame % 60) < 30;
  const s = spring({ frame: (frame % 60) - 30, fps, config: { damping: 10 } });
  return (
    <div style={{ display: "flex", flexDirection: "column", gap: 14, width: 320 }}>
      <div
        style={{
          alignSelf: "flex-start",
          padding: "14px 22px",
          borderRadius: "24px 24px 24px 6px",
          background: "#fff",
          height: 28,
          display: "flex",
          alignItems: "center",
        }}
      >
        {typing ? <TypingDots size={12} /> : <span style={{ fontSize: 26, color: "#111", fontWeight: 800 }}>1 tap 👌</span>}
      </div>
      <div
        style={{
          alignSelf: "flex-end",
          padding: "14px 24px",
          borderRadius: "24px 24px 6px 24px",
          background: WA_GREEN,
          color: "#fff",
          fontSize: 28,
          fontWeight: 900,
          opacity: typing ? 0.25 : interpolate(s, [0, 1], [0, 1], clamp),
          transform: `scale(${typing ? 0.9 : interpolate(s, [0, 1], [0.7, 1])})`,
        }}
      >
        ✓✓ 💬
      </div>
    </div>
  );
};

/* ---------- 6. QR: grid pseudo-acak + garis scan ---------- */
const QR_N = 9;
const QRVisual: React.FC = () => {
  const frame = useCurrentFrame();
  const cell = 22;
  const scanY = interpolate(frame % 50, [0, 25, 50], [0, QR_N * cell, 0], {
    easing: ease.quad,
  });
  const finder = (x: number, y: number) =>
    (x < 3 && y < 3) || (x > QR_N - 4 && y < 3) || (x < 3 && y > QR_N - 4);
  return (
    <div
      style={{
        position: "relative",
        width: QR_N * cell,
        height: QR_N * cell,
        background: "#fff",
        padding: 12,
        borderRadius: 14,
        boxSizing: "content-box",
      }}
    >
      {Array.from({ length: QR_N * QR_N }, (_, i) => {
        const x = i % QR_N;
        const y = Math.floor(i / QR_N);
        const on = finder(x, y) || rand(`qr${i}`) > 0.5;
        return on ? (
          <div
            key={i}
            style={{
              position: "absolute",
              left: 12 + x * cell,
              top: 12 + y * cell,
              width: cell - 2,
              height: cell - 2,
              borderRadius: 3,
              background: "#0b0f17",
            }}
          />
        ) : null;
      })}
      <div
        style={{
          position: "absolute",
          left: 4,
          right: 4,
          top: 12 + scanY,
          height: 6,
          borderRadius: 3,
          background: CYAN,
          boxShadow: `0 0 18px ${CYAN}`,
        }}
      />
    </div>
  );
};

/* ---------- 7. Map: pin memantul ---------- */
const MapVisual: React.FC = () => {
  const frame = useCurrentFrame();
  const bounce = Math.abs(Math.sin(frame / 7)) * 26;
  const ring = interpolate(frame % 40, [0, 40], [0.3, 1.6], clamp);
  const ringOp = interpolate(frame % 40, [0, 40], [0.8, 0], clamp);
  return (
    <div
      style={{
        position: "relative",
        width: 300,
        height: 170,
        borderRadius: 20,
        overflow: "hidden",
        background: "rgba(255,255,255,0.07)",
        border: "2px solid rgba(255,255,255,0.2)",
      }}
    >
      {[40, 90, 135].map((y) => (
        <div
          key={`h${y}`}
          style={{ position: "absolute", left: 0, right: 0, top: y, height: 3, background: "rgba(255,255,255,0.14)" }}
        />
      ))}
      {[60, 150, 240].map((x) => (
        <div
          key={`v${x}`}
          style={{ position: "absolute", top: 0, bottom: 0, left: x, width: 3, background: "rgba(255,255,255,0.14)" }}
        />
      ))}
      <div
        style={{
          position: "absolute",
          left: 150 - 40,
          top: 118 - 40,
          width: 80,
          height: 80,
          borderRadius: "50%",
          border: `4px solid ${PINK}`,
          opacity: ringOp,
          transform: `scale(${ring})`,
        }}
      />
      <div
        style={{
          position: "absolute",
          left: 150 - 36,
          top: 36 - bounce,
          fontSize: 72,
        }}
      >
        📍
      </div>
    </div>
  );
};

/* ---------- 8. Custom: "ide kamu di sini" ---------- */
const CustomVisual: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <div
      style={{
        position: "relative",
        width: 260,
        height: 160,
        borderRadius: 28,
        border: `4px dashed ${YELLOW}`,
        display: "flex",
        alignItems: "center",
        justifyContent: "center",
        boxShadow: `0 0 ${24 + Math.sin(frame / 6) * 12}px ${YELLOW}66`,
        transform: `rotate(${Math.sin(frame / 14) * 2}deg)`,
      }}
    >
      <div
        style={{
          fontSize: 96,
          fontWeight: 900,
          color: YELLOW,
          transform: `scale(${pulse(frame, 24, 0.1)}) rotate(${Math.sin(frame / 10) * 8}deg)`,
          textShadow: `0 0 24px ${YELLOW}`,
        }}
      >
        ?
      </div>
      <div style={{ position: "absolute", right: -18, top: -26, fontSize: 56 }}>✨</div>
      <div style={{ position: "absolute", left: -16, bottom: -22, fontSize: 48 }}>➕</div>
    </div>
  );
};

/* ---------- Daftar tile ---------- */
export type TileDef = {
  label: string;
  accent: string;
  Visual: React.FC;
};

export const TILES: TileDef[] = [
  { label: "LANDING", accent: CYAN, Visual: LandingVisual },
  { label: "ORDER", accent: GREEN, Visual: OrderVisual },
  { label: "4 THEMES", accent: "#d89acb", Visual: ThemesVisual },
  { label: "FAST", accent: YELLOW, Visual: SpeedVisual },
  { label: "CHAT", accent: WA_GREEN, Visual: ChatVisual },
  { label: "QR", accent: CYAN, Visual: QRVisual },
  { label: "MAP", accent: PINK, Visual: MapVisual },
  { label: "YOUR IDEA", accent: YELLOW, Visual: CustomVisual },
];

export const TILE_W = 450;
export const TILE_H = 290;

/* ---------- Kartu pembungkus (masuk dari kiri/kanan, miring) ---------- */
export const FeatureCard: React.FC<{
  def: TileDef;
  index: number;
  delay: number;
}> = ({ def, index, delay }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const s = spring({ frame: frame - delay, fps, config: { damping: 12, mass: 0.9 } });
  const dir = index % 2 === 0 ? -1 : 1;
  const x = interpolate(s, [0, 1], [dir * 900, 0]);
  const tilt = interpolate(s, [0, 1], [dir * 8, 0]);
  const { Visual } = def;
  return (
    <div
      style={{
        ...glass,
        width: TILE_W,
        height: TILE_H,
        borderRadius: 40,
        boxSizing: "border-box",
        position: "relative",
        display: "flex",
        alignItems: "center",
        justifyContent: "center",
        borderColor: `${def.accent}77`,
        boxShadow: `0 0 40px ${def.accent}33, 0 16px 44px rgba(0,0,0,0.4)`,
        transform: `translateX(${x}px) rotate(${tilt}deg)`,
        opacity: interpolate(s, [0, 0.2], [0, 1], clamp),
      }}
    >
      <div
        style={{
          position: "absolute",
          left: 22,
          top: 18,
          padding: "6px 16px",
          borderRadius: 999,
          background: `${def.accent}26`,
          border: `1.5px solid ${def.accent}99`,
          color: def.accent,
          fontFamily: MONO,
          fontSize: 22,
          fontWeight: 800,
          letterSpacing: 2,
        }}
      >
        {def.label}
      </div>
      <div style={{ marginTop: 28 }}>
        <Visual />
      </div>
    </div>
  );
};
