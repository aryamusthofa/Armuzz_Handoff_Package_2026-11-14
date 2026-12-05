import React from "react";
import { AbsoluteFill, interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { CYAN, FONT, GREEN } from "../config";
import { clamp, ease, shake } from "../utils";
import { centerCol, glass, Pill } from "../components/Glass";
import { Cursor, EmojiBurst } from "../components/Effects";
import { CompareCard } from "./HookCompare";

/* =====================================================================
   SCENE 1: HOOK (frame 0 - 165)
   Kontras NPC vs main character -> pertanyaan terbuka -> polling
   -> plot twist. Frame 0 sudah penuh (aman untuk thumbnail & loop).
   ===================================================================== */

const POLL_OPTIONS = ["Pricey ads 💸", "Lucky vibes 🍀", "A website 🌐"];

const BURST = [
  { e: "🤯", a: -160 },
  { e: "🔥", a: -115 },
  { e: "✨", a: -65 },
  { e: "💀", a: -20 },
  { e: "😭", a: 200 },
];

export const SceneHook: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  // posisi slider before/after
  const pos = interpolate(
    frame,
    [0, 12, 42, 58, 100, 116],
    [50, 12, 92, 28, 28, 100],
    { ...clamp, easing: ease.inOut }
  );

  const pop = (delay: number, damping = 11) =>
    spring({ frame: frame - delay, fps, config: { damping, mass: 0.7 } });

  const sceneOut = interpolate(frame, [152, 164], [1, 0], clamp);
  const sceneScale = interpolate(frame, [152, 164], [1, 1.04], clamp);
  const s1 = shake(frame, 96, 10, 6);
  const s2 = shake(frame, 104, 16, 18);

  const cardS = pop(0, 14);
  const cardPunch = interpolate(frame, [104, 108, 118], [0, 1, 0], clamp);

  // Beat 1: SAME SHOP.
  const b1S = pop(0);
  const b1Out = interpolate(frame, [44, 50], [1, 0], clamp);
  const b1Y = interpolate(frame, [44, 50], [0, -60], clamp);

  // Beat 2: Only 1 difference 🤨
  const b2Out = interpolate(frame, [98, 104], [1, 0], clamp);
  const b2Words = [
    { t: "Only", d: 50, color: "#fff" },
    { t: "1", d: 55, color: CYAN },
    { t: "difference", d: 59, color: "#fff" },
    { t: "🤨", d: 67, color: "#fff" },
  ];

  // Beat 3: plot twist
  const b3S = pop(108, 10);
  const glitch = interpolate(frame, [108, 118], [10, 0], clamp);

  // polling + kursor
  const picked = frame >= 92;
  const pickPop = spring({ frame: frame - 92, fps, config: { damping: 9 } });

  const centerStyle: React.CSSProperties = { ...centerCol };

  return (
    <AbsoluteFill
      style={{
        fontFamily: FONT,
        opacity: sceneOut,
        transform: `translate(${s1.x + s2.x}px, ${s1.y + s2.y}px) scale(${sceneScale})`,
      }}
    >
      <div style={{ ...centerStyle, top: 96 }}>
        <Pill text="FOR CREATORS & SHOPS 👀" />
      </div>

      {/* Beat 1 */}
      <div
        style={{
          ...centerStyle,
          top: 190,
          opacity: b1Out,
          transform: `translateY(${b1Y}px) scale(${interpolate(b1S, [0, 1], [0.86, 1])})`,
        }}
      >
        <div
          style={{
            color: "#fff",
            fontSize: 124,
            fontWeight: 900,
            lineHeight: 1.02,
            letterSpacing: -2,
          }}
        >
          SAME
        </div>
        <div
          style={{
            color: CYAN,
            fontSize: 124,
            fontWeight: 900,
            lineHeight: 1.02,
            letterSpacing: -2,
            textShadow: `0 0 40px ${CYAN}99`,
          }}
        >
          SHOP.
        </div>
      </div>

      {/* Beat 2 */}
      <div style={{ ...centerStyle, top: 205, opacity: b2Out }}>
        {[b2Words.slice(0, 2), b2Words.slice(2)].map((row, ri) => (
          <div key={ri} style={{ display: "flex", justifyContent: "center", columnGap: 28 }}>
            {row.map((w) => {
              const s = pop(w.d, 9);
              return (
                <div
                  key={w.t}
                  style={{
                    color: w.color,
                    fontSize: 118,
                    fontWeight: 900,
                    lineHeight: 1.05,
                    letterSpacing: -2,
                    opacity: s,
                    transform: `scale(${interpolate(s, [0, 1], [0.4, 1])})`,
                    textShadow: w.color === CYAN ? `0 0 40px ${CYAN}99` : "none",
                  }}
                >
                  {w.t}
                </div>
              );
            })}
          </div>
        ))}
      </div>

      {/* Beat 3: plot twist */}
      <div
        style={{
          ...centerStyle,
          top: 205,
          opacity: b3S,
          transform: `scale(${interpolate(b3S, [0, 1], [0.7, 1])})`,
        }}
      >
        <div
          style={{
            color: "rgba(255,255,255,0.88)",
            fontSize: 60,
            fontWeight: 800,
            marginBottom: 8,
          }}
        >
          Plot twist:
        </div>
        <div
          style={{
            color: GREEN,
            fontSize: 124,
            fontWeight: 900,
            lineHeight: 1.05,
            letterSpacing: -2,
            textShadow: `${glitch}px 0 #ff2d55, ${-glitch}px 0 ${CYAN}, 0 0 40px ${GREEN}99`,
          }}
        >
          a WEBSITE 🤯
        </div>
      </div>

      {/* Kartu NPC vs main character */}
      <div
        style={{
          position: "absolute",
          left: 160,
          top: 470,
          transform: `translateY(${interpolate(cardS, [0, 1], [50, 0])}px) scale(${1 + 0.035 * cardPunch})`,
        }}
      >
        <CompareCard pos={pos} />
      </div>

      {/* Polling */}
      <div
        style={{
          position: "absolute",
          left: 160,
          top: 1318,
          width: 760,
          display: "flex",
          flexDirection: "column",
          gap: 16,
        }}
      >
        {POLL_OPTIONS.map((label, i) => {
          const s = pop(60 + i * 5, 13);
          const on = picked && i === 2;
          const dim = picked && i !== 2 ? 0.35 : 1;
          return (
            <div
              key={label}
              style={{
                ...glass,
                height: 100,
                borderRadius: 30,
                boxSizing: "border-box",
                padding: "0 34px",
                display: "flex",
                alignItems: "center",
                gap: 24,
                opacity: s * dim,
                transform: `translateY(${interpolate(s, [0, 1], [60, 0])}px) scale(${on ? interpolate(pickPop, [0, 1], [1, 1.04]) : 1})`,
                background: on ? `${GREEN}33` : glass.background,
                borderColor: on ? GREEN : "rgba(255,255,255,0.14)",
                boxShadow: on ? `0 0 40px ${GREEN}88` : "none",
              }}
            >
              <div
                style={{
                  width: 44,
                  height: 44,
                  borderRadius: "50%",
                  border: `3px solid ${on ? GREEN : "rgba(255,255,255,0.45)"}`,
                  background: on ? GREEN : "transparent",
                  color: "#0b0f17",
                  fontSize: 28,
                  fontWeight: 900,
                  display: "flex",
                  alignItems: "center",
                  justifyContent: "center",
                }}
              >
                {on ? "✓" : ""}
              </div>
              <div style={{ color: "#fff", fontSize: 40, fontWeight: 800 }}>{label}</div>
            </div>
          );
        })}
      </div>

      <Cursor
        keys={[
          { f: 62, x: 960, y: 1250 },
          { f: 74, x: 780, y: 1372 },
          { f: 80, x: 780, y: 1372 },
          { f: 90, x: 780, y: 1604 },
        ]}
        tapAt={92}
      />

      <EmojiBurst items={BURST} at={100} cx={540} cy={870} />

      <div style={{ ...centerStyle, bottom: 62 }}>
        <div
          style={{
            color: CYAN,
            fontSize: 30,
            fontWeight: 800,
            letterSpacing: 10,
            opacity: 0.9,
          }}
        >
          ARMUZZ · WEB STUDIO
        </div>
      </div>
    </AbsoluteFill>
  );
};
