import React from "react";
import { AbsoluteFill, interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { BG, CYAN, FONT, GREEN, IDENTITY, MONO, VIOLET, YELLOW } from "../config";
import { clamp, pulse, punch, range, sceneOut } from "../utils";
import { centerCol, glass, Pill } from "../components/Glass";
import { Sticker } from "../components/Sticker";

/* =====================================================================
   SCENE 5: IDENTITY (frame 630 - 825, lokal 0 - 195)
   Kartu karakter ala game: "NEW PLAYER JOINED". Identitas Arya tampil
   lewat ikon + teks pendek (Inggris), motto asli Indonesia di bawahnya.
   ===================================================================== */

const MOTTO_START = 100;
const MOTTO_STEP = 32;

/* ---------- baris info (ikon + teks) ---------- */
const InfoRow: React.FC<{ icon: string; text: string; delay: number }> = ({
  icon,
  text,
  delay,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const s = spring({ frame: frame - delay, fps, config: { damping: 13, mass: 0.8 } });
  return (
    <div
      style={{
        ...glass,
        width: 920,
        height: 96,
        boxSizing: "border-box",
        borderRadius: 30,
        padding: "0 30px",
        display: "flex",
        alignItems: "center",
        gap: 24,
        opacity: interpolate(s, [0, 0.3], [0, 1], clamp),
        transform: `translateX(${interpolate(s, [0, 1], [-160, 0])}px)`,
      }}
    >
      <div style={{ fontSize: 50 }}>{icon}</div>
      <div style={{ color: "#fff", fontSize: 33, fontWeight: 800 }}>{text}</div>
    </div>
  );
};

/* ---------- bar stat ---------- */
const StatBar: React.FC<{
  label: string;
  value: string;
  fill: number;
  delay: number;
  color: string;
}> = ({ label, value, fill, delay, color }) => {
  const frame = useCurrentFrame();
  const w = range(frame, delay, delay + 24, 0, fill);
  const shimmer = (frame * 6) % 400;
  return (
    <div style={{ display: "flex", alignItems: "center", gap: 20, width: 920 }}>
      <div
        style={{
          width: 230,
          color: "#fff",
          fontFamily: MONO,
          fontSize: 28,
          fontWeight: 800,
          letterSpacing: 2,
          opacity: range(frame, delay - 4, delay + 4, 0, 1),
        }}
      >
        {label}
      </div>
      <div
        style={{
          flex: 1,
          height: 34,
          borderRadius: 17,
          background: "rgba(255,255,255,0.1)",
          overflow: "hidden",
          position: "relative",
        }}
      >
        <div
          style={{
            width: `${w * 100}%`,
            height: "100%",
            borderRadius: 17,
            background: `linear-gradient(90deg, ${color}, #ffffff66, ${color})`,
            backgroundSize: "400px 100%",
            backgroundPosition: `${shimmer}px 0`,
            boxShadow: `0 0 20px ${color}99`,
          }}
        />
      </div>
      <div
        style={{
          width: 90,
          textAlign: "right",
          color,
          fontSize: 38,
          fontWeight: 900,
          opacity: range(frame, delay + 10, delay + 20, 0, 1),
        }}
      >
        {value}
      </div>
    </div>
  );
};

export const SceneIdentity: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const out = sceneOut(frame, 195, 11);

  const bannerS = spring({ frame, fps, config: { damping: 11, mass: 0.7 } });
  const avatarS = spring({ frame: frame - 8, fps, config: { damping: 9, mass: 0.8 } });
  const ring = (frame * 3) % 360;

  // motto bergantian
  const idx = Math.min(
    IDENTITY.mottos.length - 1,
    Math.max(0, Math.floor((frame - MOTTO_START) / MOTTO_STEP))
  );
  const local = frame - MOTTO_START - idx * MOTTO_STEP;
  const mottoOpacity =
    interpolate(local, [0, 8], [0, 1], clamp) *
    (idx < IDENTITY.mottos.length - 1 ? interpolate(local, [MOTTO_STEP - 8, MOTTO_STEP], [1, 0], clamp) : 1);
  const mottoIn = frame >= MOTTO_START - 4;
  const motto = IDENTITY.mottos[idx];
  const mottoCard = spring({ frame: frame - (MOTTO_START - 8), fps, config: { damping: 14 } });

  return (
    <AbsoluteFill
      style={{
        fontFamily: FONT,
        opacity: out,
        transform: `scale(${punch(frame)})`,
      }}
    >
      {/* banner */}
      <div
        style={{
          ...centerCol,
          top: 80,
          opacity: interpolate(bannerS, [0, 0.3], [0, 1], clamp),
          transform: `scale(${interpolate(bannerS, [0, 1], [0.5, 1]) * pulse(frame, 40, 0.025)})`,
        }}
      >
        <Pill text="NEW PLAYER JOINED 🎮" color={GREEN} size={34} spacing={6} />
      </div>

      {/* avatar */}
      <div
        style={{
          position: "absolute",
          left: 0,
          right: 0,
          top: 190,
          display: "flex",
          justifyContent: "center",
          transform: `scale(${interpolate(avatarS, [0, 1], [0.2, 1])})`,
          opacity: interpolate(avatarS, [0, 0.3], [0, 1], clamp),
        }}
      >
        <div style={{ position: "relative", width: 230, height: 230 }}>
          <div
            style={{
              position: "absolute",
              inset: 0,
              borderRadius: "50%",
              background: `conic-gradient(from ${ring}deg, ${CYAN}, ${GREEN}, ${VIOLET}, ${CYAN})`,
              boxShadow: `0 0 60px ${CYAN}88`,
            }}
          />
          <div
            style={{
              position: "absolute",
              inset: 10,
              borderRadius: "50%",
              background: BG,
              display: "flex",
              alignItems: "center",
              justifyContent: "center",
              color: "#fff",
              fontSize: 120,
              fontWeight: 900,
              letterSpacing: -4,
            }}
          >
            A
          </div>
          <div
            style={{
              position: "absolute",
              right: -60,
              bottom: 4,
              padding: "8px 20px",
              borderRadius: 999,
              background: YELLOW,
              color: BG,
              fontSize: 22,
              fontWeight: 900,
              letterSpacing: 1,
              whiteSpace: "nowrap",
              transform: "rotate(-6deg)",
            }}
          >
            {IDENTITY.level}
          </div>
        </div>
      </div>

      {/* nama */}
      <div style={{ ...centerCol, top: 450 }}>
        {IDENTITY.fullName.map((line, li) => {
          const s = spring({
            frame: frame - (18 + li * 8),
            fps,
            config: { damping: 10, mass: 0.7 },
          });
          return (
            <div
              key={line}
              style={{
                color: li === 0 ? "#fff" : CYAN,
                fontSize: li === 0 ? 96 : 104,
                fontWeight: 900,
                lineHeight: 1.04,
                letterSpacing: -2,
                opacity: interpolate(s, [0, 0.3], [0, 1], clamp),
                transform: `scale(${interpolate(s, [0, 1], [0.5, 1])})`,
                textShadow: li === 1 ? `0 0 40px ${CYAN}99` : "none",
              }}
            >
              {line}
            </div>
          );
        })}
      </div>

      {/* AKA */}
      <div
        style={{
          position: "absolute",
          left: 0,
          right: 0,
          top: 688,
          display: "flex",
          justifyContent: "center",
          alignItems: "center",
          gap: 16,
        }}
      >
        <div
          style={{
            color: "rgba(255,255,255,0.6)",
            fontFamily: MONO,
            fontSize: 28,
            fontWeight: 800,
            letterSpacing: 3,
            opacity: range(frame, 30, 36, 0, 1),
          }}
        >
          AKA
        </div>
        {IDENTITY.aliases.map((a, i) => {
          const s = spring({
            frame: frame - (34 + i * 6),
            fps,
            config: { damping: 9, mass: 0.6 },
          });
          return (
            <div
              key={a}
              style={{
                padding: "12px 28px",
                borderRadius: 999,
                background: `${CYAN}22`,
                border: `2px solid ${CYAN}`,
                color: CYAN,
                fontSize: 36,
                fontWeight: 900,
                boxShadow: `0 0 24px ${CYAN}55`,
                opacity: interpolate(s, [0, 0.3], [0, 1], clamp),
                transform: `scale(${interpolate(s, [0, 1], [0.3, 1])}) rotate(${(i - 1) * 2}deg)`,
              }}
            >
              {a}
            </div>
          );
        })}
      </div>

      {/* info rows */}
      <div
        style={{
          position: "absolute",
          left: 80,
          top: 790,
          display: "flex",
          flexDirection: "column",
          gap: 14,
        }}
      >
        {IDENTITY.rows.map((r, i) => (
          <InfoRow key={r.text} icon={r.icon} text={r.text} delay={46 + i * 9} />
        ))}
      </div>

      {/* hobi */}
      <div
        style={{
          position: "absolute",
          left: 0,
          right: 0,
          top: 1130,
          display: "flex",
          justifyContent: "center",
          gap: 16,
        }}
      >
        {IDENTITY.hobbies.map((h, i) => {
          const s = spring({
            frame: frame - (72 + i * 6),
            fps,
            config: { damping: 11, mass: 0.7 },
          });
          return (
            <div
              key={h.label}
              style={{
                ...glass,
                padding: "14px 22px",
                borderRadius: 26,
                display: "flex",
                alignItems: "center",
                gap: 12,
                color: "#fff",
                fontSize: 27,
                fontWeight: 800,
                opacity: interpolate(s, [0, 0.3], [0, 1], clamp),
                transform: `translateY(${interpolate(s, [0, 1], [40, 0])}px)`,
              }}
            >
              <span style={{ fontSize: 40 }}>{h.icon}</span>
              {h.label}
            </div>
          );
        })}
      </div>

      {/* stat bars */}
      <div
        style={{
          position: "absolute",
          left: 80,
          top: 1260,
          display: "flex",
          flexDirection: "column",
          gap: 18,
        }}
      >
        {IDENTITY.stats.map((s, i) => (
          <StatBar
            key={s.label}
            label={s.label}
            value={s.value}
            fill={s.fill}
            delay={80 + i * 8}
            color={[GREEN, VIOLET, YELLOW][i]}
          />
        ))}
      </div>

      {/* motto bergantian */}
      <div
        style={{
          position: "absolute",
          left: 80,
          top: 1480,
          width: 920,
          minHeight: 290,
          boxSizing: "border-box",
          ...glass,
          borderRadius: 44,
          padding: "30px 40px",
          borderColor: `${CYAN}77`,
          boxShadow: `0 0 50px ${CYAN}22, 0 20px 60px rgba(0,0,0,0.4)`,
          opacity: mottoIn ? interpolate(mottoCard, [0, 0.3], [0, 1], clamp) : 0,
          transform: `scale(${interpolate(mottoCard, [0, 1], [0.8, 1])})`,
        }}
      >
        <div style={{ opacity: mottoOpacity }}>
          <div style={{ fontSize: 64 }}>{motto.icon}</div>
          <div
            style={{
              color: "#fff",
              fontSize: 42,
              fontWeight: 900,
              lineHeight: 1.18,
              marginTop: 8,
            }}
          >
            {motto.main}
          </div>
          <div
            style={{
              color: "rgba(255,255,255,0.6)",
              fontSize: 26,
              fontStyle: "italic",
              fontWeight: 600,
              lineHeight: 1.3,
              marginTop: 14,
            }}
          >
            “{motto.original}”
          </div>
        </div>
      </div>

      <Sticker text="not an NPC 🗿" at={60} rot={8} style={{ right: 30, top: 300 }} fontSize={32} />
    </AbsoluteFill>
  );
};
