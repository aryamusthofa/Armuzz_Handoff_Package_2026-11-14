import React from "react";
import { interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { CYAN, GREEN, PINK, VIOLET, YELLOW } from "../config";
import { clamp, ease, rand } from "../utils";

/* =====================================================================
   EFEK: bubble chat, titik mengetik, confetti, ledakan emoji, kursor
   ===================================================================== */

/* ---------- Bubble chat ---------- */
export const ChatBubble: React.FC<{
  text: string;
  at: number;
  side?: "left" | "right";
  avatar?: string;
  color?: string;
  ink?: string;
  fontSize?: number;
  style?: React.CSSProperties;
}> = ({
  text,
  at,
  side = "left",
  avatar,
  color = "#ffffff",
  ink = "#1f2937",
  fontSize = 38,
  style,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const s = spring({ frame: frame - at, fps, config: { damping: 11, mass: 0.6 } });
  const left = side === "left";
  return (
    <div
      style={{
        display: "flex",
        flexDirection: left ? "row" : "row-reverse",
        alignItems: "center",
        gap: 14,
        opacity: interpolate(s, [0, 0.4], [0, 1], clamp),
        transform: `translateX(${interpolate(s, [0, 1], [left ? -120 : 120, 0])}px) scale(${interpolate(s, [0, 1], [0.6, 1])})`,
        transformOrigin: left ? "left center" : "right center",
        ...style,
      }}
    >
      {avatar ? (
        <div
          style={{
            width: 64,
            height: 64,
            flexShrink: 0,
            borderRadius: 32,
            background: "rgba(255,255,255,0.16)",
            display: "flex",
            alignItems: "center",
            justifyContent: "center",
            fontSize: 38,
          }}
        >
          {avatar}
        </div>
      ) : null}
      <div
        style={{
          padding: "16px 30px",
          borderRadius: left ? "30px 30px 30px 8px" : "30px 30px 8px 30px",
          background: color,
          color: ink,
          fontSize,
          fontWeight: 800,
          boxShadow: "0 8px 22px rgba(0,0,0,0.3)",
          whiteSpace: "nowrap",
        }}
      >
        {text}
      </div>
    </div>
  );
};

/* ---------- Titik "sedang mengetik" ---------- */
export const TypingDots: React.FC<{ color?: string; size?: number }> = ({
  color = "#9ca3af",
  size = 14,
}) => {
  const frame = useCurrentFrame();
  return (
    <div style={{ display: "flex", gap: size * 0.7, alignItems: "center" }}>
      {[0, 1, 2].map((i) => (
        <div
          key={i}
          style={{
            width: size,
            height: size,
            borderRadius: size / 2,
            background: color,
            transform: `translateY(${Math.sin(frame / 3 - i * 0.9) * size * 0.45}px)`,
            opacity: 0.55 + 0.45 * Math.abs(Math.sin(frame / 3 - i * 0.9)),
          }}
        />
      ))}
    </div>
  );
};

/* ---------- Confetti ---------- */
const CONFETTI_COLORS = [CYAN, GREEN, PINK, YELLOW, VIOLET, "#ffffff"];

export const Confetti: React.FC<{
  at: number;
  x: number;
  y: number;
  count?: number;
  power?: number;
}> = ({ at, x, y, count = 46, power = 1 }) => {
  const frame = useCurrentFrame();
  const t = frame - at;
  if (t < 0 || t > 70) {
    return null;
  }
  const items = Array.from({ length: count }, (_, i) => {
    const ang = rand(`cf-a${i}`, -Math.PI * 0.95, -Math.PI * 0.05);
    const sp = rand(`cf-s${i}`, 12, 30) * power;
    const rot = rand(`cf-r${i}`, 0, 360);
    const spin = rand(`cf-v${i}`, -18, 18);
    const w = rand(`cf-w${i}`, 12, 24);
    const px = x + Math.cos(ang) * sp * t * 0.9;
    const py = y + Math.sin(ang) * sp * t + 0.5 * 1.15 * t * t;
    return {
      key: i,
      px,
      py,
      w,
      rot: rot + spin * t,
      color: CONFETTI_COLORS[i % CONFETTI_COLORS.length],
      round: i % 3 === 0,
    };
  });
  const op = interpolate(t, [44, 70], [1, 0], clamp);
  return (
    <>
      {items.map((c) => (
        <div
          key={c.key}
          style={{
            position: "absolute",
            left: c.px,
            top: c.py,
            width: c.w,
            height: c.round ? c.w : c.w * 0.5,
            borderRadius: c.round ? "50%" : 3,
            background: c.color,
            opacity: op,
            transform: `rotate(${c.rot}deg)`,
          }}
        />
      ))}
    </>
  );
};

/* ---------- Ledakan emoji reaksi ---------- */
export const EmojiBurst: React.FC<{
  items: { e: string; a: number }[];
  at: number;
  cx: number;
  cy: number;
  dist?: number;
  dur?: number;
}> = ({ items, at, cx, cy, dist = 360, dur = 28 }) => {
  const frame = useCurrentFrame();
  const t = interpolate(frame, [at, at + dur], [0, 1], {
    ...clamp,
    easing: ease.out,
  });
  const op = interpolate(frame, [at, at + 6, at + dur - 6, at + dur + 2], [0, 1, 1, 0], clamp);
  if (op <= 0) {
    return null;
  }
  return (
    <>
      {items.map((b, i) => {
        const d = dist + i * 30;
        const rad = (b.a * Math.PI) / 180;
        return (
          <div
            key={`${b.e}${i}`}
            style={{
              position: "absolute",
              left: cx + Math.cos(rad) * d * t - 40,
              top: cy + Math.sin(rad) * d * t - 40,
              width: 80,
              height: 80,
              fontSize: 76,
              lineHeight: "80px",
              textAlign: "center",
              opacity: op,
              transform: `rotate(${t * (i % 2 ? 40 : -40)}deg)`,
            }}
          >
            {b.e}
          </div>
        );
      })}
    </>
  );
};

/* ---------- Kursor + ripple ---------- */
const ARROW =
  "polygon(0 0, 0 100%, 30% 72%, 52% 100%, 66% 90%, 44% 64%, 100% 64%)";

export type CursorKey = { f: number; x: number; y: number };

export const Cursor: React.FC<{
  keys: CursorKey[];
  tapAt?: number;
}> = ({ keys, tapAt }) => {
  const frame = useCurrentFrame();
  const fs = keys.map((k) => k.f);
  const first = fs[0];
  const last = fs[fs.length - 1];
  const x = interpolate(frame, fs, keys.map((k) => k.x), {
    ...clamp,
    easing: ease.quad,
  });
  const y = interpolate(frame, fs, keys.map((k) => k.y), {
    ...clamp,
    easing: ease.quad,
  });
  const opacity = interpolate(frame, [first, first + 6, last + 14, last + 24], [0, 1, 1, 0], clamp);
  const tap =
    tapAt === undefined ? 1 : interpolate(frame, [tapAt - 4, tapAt, tapAt + 4], [1, 0.85, 1], clamp);
  const rippleScale =
    tapAt === undefined ? 0 : interpolate(frame, [tapAt, tapAt + 14], [0.2, 1.6], clamp);
  const rippleOpacity =
    tapAt !== undefined && frame >= tapAt
      ? interpolate(frame, [tapAt, tapAt + 14], [0.9, 0], clamp)
      : 0;
  const tx = tapAt === undefined ? x : keys[keys.length - 1].x;
  const ty = tapAt === undefined ? y : keys[keys.length - 1].y;
  return (
    <>
      <div
        style={{
          position: "absolute",
          left: tx - 45,
          top: ty - 45,
          width: 90,
          height: 90,
          borderRadius: "50%",
          border: `4px solid ${CYAN}`,
          opacity: rippleOpacity,
          transform: `scale(${rippleScale})`,
        }}
      />
      <div
        style={{
          position: "absolute",
          left: x,
          top: y,
          width: 54,
          height: 64,
          opacity,
          transform: `scale(${tap})`,
          transformOrigin: "0 0",
        }}
      >
        <div
          style={{ position: "absolute", inset: -4, background: "#000", clipPath: ARROW }}
        />
        <div style={{ position: "absolute", inset: 0, background: "#fff", clipPath: ARROW }} />
      </div>
    </>
  );
};
