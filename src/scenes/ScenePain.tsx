import React from "react";
import { AbsoluteFill, interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { CYAN, FONT, GREEN, MEME, PINK, YELLOW } from "../config";
import { clamp, countUp, pulse, range, sceneOut, shake, typed } from "../utils";
import { centerCol, glass, Pill } from "../components/Glass";
import { ChatBubble } from "../components/Effects";
import { AddressBar, PhoneFrame } from "../components/Phone";
import { Sticker } from "../components/Sticker";

/* =====================================================================
   SCENE 2: PAIN (frame 165 - 270, lokal 0 - 105)
   Pemilik toko dibanjiri DM -> stempel COOKED -> "ONE LINK" jadi solusi.
   Hook psikologi: relatable pain, lalu jawaban instan.
   ===================================================================== */

const QUESTIONS = [
  "price?",
  "menu??",
  "open??",
  "where??",
  "link???",
  "hello?? 🦗",
  "how to order??",
  "price?? 😭",
];
const AVATARS = ["🙋", "🧑", "👩", "🙋‍♂️", "👨", "🧔", "👧", "🙋"];

// Ikon jawaban (tanpa kata): harga, menu, lokasi, jam buka
const ANSWERS = ["💸", "📋", "📍", "🕒"];

export const ScenePain: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const out = sceneOut(frame, 105, 9);
  const dmPhase = interpolate(frame, [76, 84], [1, 0], clamp); // fase DM menghilang
  const linkPhase = interpolate(frame, [80, 90], [0, 1], clamp);

  const count = countUp(frame, 6, 60, 0, 99);
  const amp = range(frame, 0, 60, 0, 9);
  const phoneShake = {
    x: Math.sin(frame * 2.9) * amp,
    y: Math.cos(frame * 3.7) * amp * 0.6,
  };
  const slam = shake(frame, 62, 14, 22);

  // overlay alarm merah
  const alarm = range(frame, 0, 62, 0, 0.28) * (0.7 + 0.3 * Math.sin(frame / 2.5));

  // stempel COOKED
  const stampS = spring({ frame: frame - 62, fps, config: { damping: 8, mass: 0.7 } });
  const stampScale = interpolate(stampS, [0, 1], [3.2, 1]);

  // Fase link
  const linkS = spring({ frame: frame - 82, fps, config: { damping: 9, mass: 0.8 } });
  const urlText = typed("yourbrand.com", frame, 88, 0.9);

  return (
    <AbsoluteFill
      style={{
        fontFamily: FONT,
        opacity: out,
        transform: `translate(${slam.x}px, ${slam.y}px)`,
      }}
    >
      {/* alarm */}
      <AbsoluteFill style={{ background: PINK, opacity: alarm * dmPhase }} />

      {/* ===== FASE 1: banjir DM ===== */}
      <AbsoluteFill style={{ opacity: dmPhase }}>
        <div style={{ ...centerCol, top: 96 }}>
          <Pill text="POV: YOU SELL ONLINE 🛍️" color={PINK} />
        </div>

        <PhoneFrame
          width={640}
          height={1200}
          style={{
            left: 220,
            top: 240,
            transform: `translate(${phoneShake.x}px, ${phoneShake.y}px)`,
          }}
          screenStyle={{ background: "#111827", padding: "74px 24px 24px" }}
        >
          <div
            style={{
              display: "flex",
              alignItems: "center",
              justifyContent: "space-between",
              marginBottom: 22,
              padding: "0 6px",
            }}
          >
            <div style={{ color: "#fff", fontSize: 40, fontWeight: 900 }}>Inbox 📱</div>
            <div
              style={{
                minWidth: 92,
                height: 56,
                padding: "0 18px",
                boxSizing: "border-box",
                borderRadius: 28,
                background: PINK,
                color: "#fff",
                fontSize: 34,
                fontWeight: 900,
                display: "flex",
                alignItems: "center",
                justifyContent: "center",
                transform: `scale(${pulse(frame, 10, 0.08)})`,
                boxShadow: `0 0 28px ${PINK}`,
              }}
            >
              {count >= 99 ? "99+" : count}
            </div>
          </div>
          <div style={{ display: "flex", flexDirection: "column", gap: 14 }}>
            {QUESTIONS.map((q, i) => (
              <ChatBubble
                key={q}
                text={q}
                at={6 + i * 8}
                avatar={AVATARS[i]}
                fontSize={34}
              />
            ))}
          </div>
        </PhoneFrame>

        {/* emoji reaksi pemilik */}
        <div
          style={{
            position: "absolute",
            left: 40,
            top: 760 + Math.sin(frame / 5) * 10,
            fontSize: range(frame, 10, 60, 90, 150),
            opacity: range(frame, 8, 14, 0, 1),
            transform: `rotate(${Math.sin(frame / 4) * 8}deg)`,
          }}
        >
          😵‍💫
        </div>
        <div
          style={{
            position: "absolute",
            right: 40,
            top: 520,
            fontSize: 100,
            opacity: range(frame, 20, 26, 0, 1),
            transform: `translateX(${Math.sin(frame * 3) * 6}px)`,
          }}
        >
          📳
        </div>

        {/* stempel COOKED */}
        <div
          style={{
            position: "absolute",
            left: 0,
            right: 0,
            top: 1500,
            display: "flex",
            justifyContent: "center",
            opacity: interpolate(stampS, [0, 0.2], [0, 1], clamp),
            transform: `scale(${stampScale}) rotate(-7deg)`,
          }}
        >
          <div
            style={{
              fontFamily: MEME,
              fontSize: 128,
              fontWeight: 900,
              color: PINK,
              letterSpacing: 4,
              padding: "6px 44px",
              border: `10px solid ${PINK}`,
              borderRadius: 24,
              background: "rgba(0,0,0,0.55)",
              textShadow: `0 0 30px ${PINK}`,
              boxShadow: `0 0 50px ${PINK}88`,
            }}
          >
            COOKED 💀
          </div>
        </div>

        <Sticker text="bruh 😭" at={36} rot={-8} style={{ left: 30, top: 330 }} />
        <Sticker text="help 🆘" at={50} rot={7} style={{ right: 36, top: 1180 }} />
      </AbsoluteFill>

      {/* ===== FASE 2: ONE LINK ===== */}
      <AbsoluteFill style={{ opacity: linkPhase }}>
        <div style={{ ...centerCol, top: 96 }}>
          <Pill text="BUT WAIT… 👀" color={YELLOW} />
        </div>
        <div style={{ ...centerCol, top: 300 }}>
          <div
            style={{
              color: CYAN,
              fontSize: 150,
              fontWeight: 900,
              lineHeight: 1,
              letterSpacing: -3,
              textShadow: `0 0 50px ${CYAN}99`,
              transform: `scale(${interpolate(linkS, [0, 1], [0.4, 1])})`,
            }}
          >
            ONE
          </div>
          <div
            style={{
              color: "#fff",
              fontSize: 150,
              fontWeight: 900,
              lineHeight: 1,
              letterSpacing: -3,
              transform: `scale(${interpolate(linkS, [0, 1], [0.4, 1])})`,
            }}
          >
            LINK
          </div>
        </div>
        <div
          style={{
            ...centerCol,
            top: 700,
            fontSize: 230,
            lineHeight: 1,
            transform: `scale(${interpolate(linkS, [0, 1], [0.2, 1])}) rotate(${interpolate(linkS, [0, 1], [-40, 0])}deg)`,
            filter: `drop-shadow(0 0 40px ${CYAN})`,
          }}
        >
          🔗
        </div>
        <div style={{ position: "absolute", left: 90, top: 1030, width: 900 }}>
          <AddressBar text={urlText} caret={frame < 100} fontSize={40} width={900} />
        </div>
        <div
          style={{
            position: "absolute",
            left: 0,
            right: 0,
            top: 1230,
            display: "flex",
            justifyContent: "center",
            gap: 26,
          }}
        >
          {ANSWERS.map((a, i) => {
            const s = spring({
              frame: frame - (92 + i * 3),
              fps,
              config: { damping: 10, mass: 0.6 },
            });
            return (
              <div
                key={a}
                style={{
                  ...glass,
                  width: 176,
                  height: 176,
                  borderRadius: 44,
                  display: "flex",
                  alignItems: "center",
                  justifyContent: "center",
                  fontSize: 92,
                  borderColor: `${GREEN}88`,
                  boxShadow: `0 0 36px ${GREEN}44`,
                  opacity: s,
                  transform: `scale(${interpolate(s, [0, 1], [0.3, 1])}) translateY(${interpolate(s, [0, 1], [40, 0])}px)`,
                }}
              >
                {a}
              </div>
            );
          })}
        </div>
        <div
          style={{
            ...centerCol,
            top: 1470,
            color: GREEN,
            fontSize: 70,
            fontWeight: 900,
            opacity: range(frame, 94, 102, 0, 1),
            textShadow: `0 0 30px ${GREEN}88`,
          }}
        >
          all answers. 1 link. ✅
        </div>
        <Sticker text="sheesh 🥶" at={96} rot={-7} style={{ left: 40, top: 1620 }} />
      </AbsoluteFill>
    </AbsoluteFill>
  );
};
