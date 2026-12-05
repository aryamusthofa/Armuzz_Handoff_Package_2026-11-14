import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { BG, CYAN, DURATION, GREEN, H, MONO, VIOLET, W } from "../config";
import { rand } from "../utils";

/* =====================================================================
   BACKGROUND PERIODIK
   Semua gerakan memakai sin/cos dengan kelipatan bulat dari siklus
   DURATION, jadi frame terakhir == frame pertama dan loop mulus.
   ===================================================================== */

const GLYPHS = [
  "</>",
  "{ }",
  "#",
  "www",
  "404",
  ";",
  "( )",
  "🌐",
  "</>",
  "=>",
  "%",
  "🔗",
  "{}",
  "//",
];

const PARTICLES = GLYPHS.map((g, i) => ({
  g,
  bx: rand(`gx${i}`, 60, W - 160),
  by: rand(`gy${i}`, 80, H - 160),
  amp: rand(`ga${i}`, 20, 70),
  ph: rand(`gp${i}`, 0, Math.PI * 2),
  kx: 1 + (i % 2),
  ky: 1 + ((i + 1) % 3),
  size: rand(`gs${i}`, 34, 78),
}));

export const Background: React.FC = () => {
  const frame = useCurrentFrame();
  const turn = (frame / DURATION) * Math.PI * 2;
  const drift = Math.sin(turn * 2) * 40;
  const drift2 = Math.cos(turn) * 50;

  return (
    <AbsoluteFill style={{ backgroundColor: BG, overflow: "hidden" }}>
      <div
        style={{
          position: "absolute",
          width: 900,
          height: 900,
          borderRadius: "50%",
          left: -250 + drift,
          top: -150 + drift2,
          background: `radial-gradient(circle, ${CYAN}44 0%, transparent 70%)`,
        }}
      />
      <div
        style={{
          position: "absolute",
          width: 1000,
          height: 1000,
          borderRadius: "50%",
          right: -350 - drift,
          bottom: -250 - drift2,
          background: `radial-gradient(circle, ${GREEN}33 0%, transparent 70%)`,
        }}
      />
      <div
        style={{
          position: "absolute",
          width: 700,
          height: 700,
          borderRadius: "50%",
          left: 300 + drift2 * 0.8,
          top: 700 - drift,
          background: `radial-gradient(circle, ${VIOLET}22 0%, transparent 70%)`,
        }}
      />
      <div
        style={{
          position: "absolute",
          inset: 0,
          backgroundImage:
            "linear-gradient(rgba(255,255,255,0.03) 1px, transparent 1px), linear-gradient(90deg, rgba(255,255,255,0.03) 1px, transparent 1px)",
          backgroundSize: "80px 80px",
        }}
      />
      {PARTICLES.map((pt, i) => (
        <div
          key={i}
          style={{
            position: "absolute",
            left: pt.bx + Math.sin(turn * pt.kx + pt.ph) * pt.amp,
            top: pt.by + Math.cos(turn * pt.ky + pt.ph) * pt.amp,
            fontFamily: MONO,
            fontSize: pt.size,
            fontWeight: 800,
            color: "#fff",
            opacity: 0.06,
            transform: `rotate(${Math.sin(turn + pt.ph) * 14}deg)`,
            whiteSpace: "nowrap",
          }}
        >
          {pt.g}
        </div>
      ))}
      {/* vignette halus */}
      <div
        style={{
          position: "absolute",
          inset: 0,
          background:
            "radial-gradient(ellipse at center, transparent 55%, rgba(0,0,0,0.45) 100%)",
        }}
      />
    </AbsoluteFill>
  );
};
