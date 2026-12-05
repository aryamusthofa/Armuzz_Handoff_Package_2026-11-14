import React from "react";
import { AbsoluteFill, interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { CYAN, FONT, GREEN, YELLOW } from "../config";
import { clamp, pulse, punch, range, sceneOut } from "../utils";
import { centerCol, glass, Pill } from "../components/Glass";
import { FeatureCard, TILES, TILE_H, TILE_W } from "../components/FeatureTiles";
import { Sticker } from "../components/Sticker";

/* =====================================================================
   SCENE 4: FEATURES (frame 465 - 630, lokal 0 - 165)
   8 kartu fitur (tanpa kalimat panjang), "pick your fighter",
   chip DM, dan easter egg tema.
   ===================================================================== */

const GRID_LEFT = (1080 - (TILE_W * 2 + 24)) / 2;
const GRID_TOP = 250;
const FIGHTERS = ["🌐", "🛒", "🎨", "✨"];

export const SceneFeatures: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const out = sceneOut(frame, 165, 12);
  const headS = range(frame, 0, 12, 0, 1);
  const fightS = spring({ frame: frame - 100, fps, config: { damping: 10 } });
  const dmS = spring({ frame: frame - 118, fps, config: { damping: 11 } });
  const eggS = range(frame, 132, 148, 0, 1);

  return (
    <AbsoluteFill
      style={{
        fontFamily: FONT,
        opacity: out,
        transform: `scale(${punch(frame)})`,
      }}
    >
      <div style={{ ...centerCol, top: 96, opacity: headS }}>
        <Pill text="WHAT YOU GET 🎁" color={CYAN} size={34} spacing={8} />
      </div>

      {/* grid 2 x 4 */}
      {TILES.map((def, i) => {
        const col = i % 2;
        const row = Math.floor(i / 2);
        return (
          <div
            key={def.label}
            style={{
              position: "absolute",
              left: GRID_LEFT + col * (TILE_W + 24),
              top: GRID_TOP + row * (TILE_H + 24),
            }}
          >
            <FeatureCard def={def} index={i} delay={8 + i * 9} />
          </div>
        );
      })}

      {/* pick your fighter */}
      <div
        style={{
          ...centerCol,
          top: 1545,
          opacity: interpolate(fightS, [0, 0.3], [0, 1], clamp),
          transform: `scale(${interpolate(fightS, [0, 1], [0.5, 1])})`,
        }}
      >
        <div style={{ color: "#fff", fontSize: 56, fontWeight: 900 }}>
          Pick your fighter 🎮
        </div>
        <div style={{ display: "flex", gap: 22, marginTop: 14 }}>
          {FIGHTERS.map((f, i) => (
            <div
              key={f}
              style={{
                ...glass,
                width: 104,
                height: 104,
                borderRadius: 30,
                display: "flex",
                alignItems: "center",
                justifyContent: "center",
                fontSize: 58,
                borderColor: i === 3 ? `${YELLOW}aa` : "rgba(255,255,255,0.14)",
                transform: `translateY(${Math.sin(frame / 6 + i) * 6}px)`,
              }}
            >
              {f}
            </div>
          ))}
        </div>
      </div>

      {/* DM chip */}
      <div
        style={{
          position: "absolute",
          left: 0,
          right: 0,
          top: 1745,
          display: "flex",
          justifyContent: "center",
          opacity: interpolate(dmS, [0, 0.3], [0, 1], clamp),
          transform: `scale(${interpolate(dmS, [0, 1], [0.5, 1]) * pulse(frame, 36, 0.03)})`,
        }}
      >
        <Pill text="DM FOR DETAILS 📩" color={GREEN} size={34} spacing={4} />
      </div>

      {/* easter egg */}
      <div
        style={{
          ...centerCol,
          top: 1835,
          color: CYAN,
          fontSize: 28,
          fontWeight: 700,
          opacity: eggS,
        }}
      >
        btw, that phone switched themes 4 times. Did you notice? 👀
      </div>

      <Sticker text="custom? yes ✨" at={90} rot={7} style={{ right: 26, top: 190 }} fontSize={32} />
    </AbsoluteFill>
  );
};
