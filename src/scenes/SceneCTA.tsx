import React from "react";
import { AbsoluteFill, interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { BRAND, CYAN, FONT, GREEN, IDENTITY, MONO, WA_GREEN } from "../config";
import { clamp, pulse, range } from "../utils";
import { glass } from "../components/Glass";
import { Sticker } from "../components/Sticker";
import { ChatBubble } from "../components/Effects";

/* =====================================================================
   SCENE 6: CTA (frame 825 - 960, lokal 0 - 135)
   Ajakan DM + URL demo. Fade-out di lokal 105-120 supaya LoopBridge
   (mulai absolut 930 = lokal 105) bisa menyatu ke frame 0.
   ===================================================================== */

export const SceneCTA: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const s = spring({ frame, fps, config: { damping: 12, mass: 1 } });
  const exit = interpolate(frame, [102, 118], [1, 0], clamp);
  const scale =
    interpolate(s, [0, 1], [0.2, 1]) * interpolate(frame, [102, 118], [1, 0.94], clamp);
  const glow = 60 + Math.sin(frame / 6) * 25;
  const tagS = spring({ frame: frame - 22, fps, config: { damping: 14 } });
  const urlS = spring({ frame: frame - 34, fps, config: { damping: 14 } });
  const dmS = spring({ frame: frame - 56, fps, config: { damping: 10, mass: 0.7 } });

  return (
    <AbsoluteFill
      style={{
        justifyContent: "center",
        alignItems: "center",
        padding: 60,
        fontFamily: FONT,
        opacity: exit,
      }}
    >
      <div
        style={{
          ...glass,
          width: 960,
          borderRadius: 70,
          padding: "90px 56px 80px",
          textAlign: "center",
          transform: `scale(${scale})`,
          opacity: interpolate(frame, [0, 10], [0, 1], clamp),
          borderColor: CYAN,
          borderWidth: 3,
          boxShadow: `0 0 ${glow}px ${CYAN}, 0 0 ${glow * 2}px ${CYAN}55, inset 0 0 60px ${CYAN}22`,
          boxSizing: "border-box",
        }}
      >
        <div
          style={{
            color: GREEN,
            fontSize: 44,
            fontWeight: 800,
            letterSpacing: 6,
            marginBottom: 32,
            textShadow: `0 0 24px ${GREEN}88`,
          }}
        >
          {BRAND.name} {BRAND.tagline}
        </div>
        <div
          style={{
            color: "#fff",
            fontSize: 92,
            fontWeight: 900,
            lineHeight: 1.1,
            letterSpacing: -2,
          }}
        >
          Your brand deserves a main character moment 💅
        </div>
        <div
          style={{
            marginTop: 30,
            color: "rgba(255,255,255,0.75)",
            fontSize: 34,
            fontWeight: 600,
            opacity: tagS,
          }}
        >
          websites for creators, small shops & brands
        </div>

        <div
          style={{
            marginTop: 48,
            opacity: urlS,
            transform: `translateY(${interpolate(urlS, [0, 1], [50, 0])}px)`,
            display: "inline-block",
            maxWidth: "100%",
            boxSizing: "border-box",
            padding: "26px 30px",
            borderRadius: 36,
            background: "rgba(56,189,248,0.12)",
            border: `2px solid ${CYAN}`,
            color: CYAN,
            fontFamily: MONO,
            fontSize: 36,
            fontWeight: 800,
            overflowWrap: "anywhere",
            textShadow: `0 0 20px ${CYAN}99`,
            boxShadow: `0 0 40px ${CYAN}55`,
          }}
        >
          {BRAND.demoUrl}
        </div>

        <div
          style={{
            marginTop: 40,
            display: "flex",
            justifyContent: "center",
            opacity: interpolate(dmS, [0, 0.3], [0, 1], clamp),
            transform: `scale(${interpolate(dmS, [0, 1], [0.4, 1]) * pulse(frame, 34, 0.04)})`,
          }}
        >
          <div
            style={{
              padding: "24px 56px",
              borderRadius: 999,
              background: WA_GREEN,
              color: "#fff",
              fontSize: 48,
              fontWeight: 900,
              boxShadow: `0 0 44px ${WA_GREEN}99`,
            }}
          >
            DM ME 📩
          </div>
        </div>

        <div
          style={{
            marginTop: 36,
            color: "rgba(255,255,255,0.55)",
            fontSize: 28,
            fontWeight: 700,
            letterSpacing: 1,
            opacity: range(frame, 70, 82, 0, 1),
          }}
        >
          by {IDENTITY.fullName.join(" ")} · aka {IDENTITY.aliases[0]}
        </div>
      </div>

      <Sticker text="LET'S GO 🚀" at={40} rot={8} style={{ right: 60, top: 400 }} />
      <div style={{ position: "absolute", left: 50, top: 1500 }}>
        <ChatBubble text="how do I order?" at={64} avatar="🙋" fontSize={30} />
      </div>
      <div style={{ position: "absolute", right: 50, top: 1620 }}>
        <ChatBubble text="just click the link 😎" at={78} side="right" color={WA_GREEN} ink="#fff" fontSize={30} />
      </div>
    </AbsoluteFill>
  );
};
