import React from "react";
import { AbsoluteFill, interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { CYAN, FONT, GREEN, YELLOW } from "../config";
import { activeThemeAt, paletteAt, THEMES } from "../themes";
import { clamp, ease, pulse, punch, range, sceneOut } from "../utils";
import { centerCol, Pill } from "../components/Glass";
import { CODE_TOTAL, CodeEditor, codeProgress, TermStep } from "../components/CodeEditor";
import { BrowserWindow, PhoneFrame } from "../components/Phone";
import { MiniSite } from "../components/MiniSite";
import { Confetti, Cursor, EmojiBurst } from "../components/Effects";
import { Sticker } from "../components/Sticker";

/* =====================================================================
   SCENE 3: BUILD (frame 270 - 465, lokal 0 - 195)
   Fase A (0 - 100): kode diketik, preview situs "dirakit", terminal
                     build -> push -> LIVE.
   Fase B (96 - 195): HP naik, situs live berganti 4 tema, pesanan
                      masuk lewat satu ketukan, confetti.
   ===================================================================== */

// Keyframe tema (tahan lalu transisi) — fase B
const THEME_FRAMES = [0, 112, 130, 142, 154, 166, 178, 190];
const THEME_ORDER = [0, 0, 1, 1, 2, 2, 3, 3];

const CODE_START = 6;
const CODE_CPS = CODE_TOTAL / 32; // selesai diketik di frame ~38

const TERM_STEPS: TermStep[] = [
  { at: 40, text: "npm run build", prompt: true, type: true, cpf: 1.3 },
  { at: 58, text: "✔ built in 0.9s", color: GREEN },
  { at: 64, text: "git push", prompt: true, type: true, cpf: 1.3 },
  { at: 78, text: "✔ deployed", color: GREEN },
  { at: 84, text: "🌐 LIVE", color: CYAN },
];

const PIPE = [
  { icon: "⚙️", label: "BUILD", at: 58 },
  { icon: "⬆️", label: "PUSH", at: 78 },
  { icon: "🌐", label: "LIVE", at: 84 },
];

export const SceneBuild: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const p = paletteAt(frame, THEME_FRAMES, THEME_ORDER);
  const activeTheme = activeThemeAt(frame, THEME_FRAMES, THEME_ORDER);

  const out = sceneOut(frame, 195, 11);
  const progress = codeProgress(frame, CODE_START, CODE_CPS);

  /* ----- Fase A ----- */
  const exitA = range(frame, 96, 114, 0, 1, ease.in);
  const enterA = spring({ frame, fps, config: { damping: 16, mass: 1 } });
  const editorY = interpolate(enterA, [0, 1], [-700, 0]);
  const browserY = interpolate(enterA, [0, 1], [900, 0]);
  const phaseAOpacity = range(frame, 100, 112, 1, 0);

  /* ----- Fase B ----- */
  const phoneS = spring({ frame: frame - 98, fps, config: { damping: 15, mass: 1.1 } });
  const phoneY = interpolate(phoneS, [0, 1], [1300, 0]);
  const capS = spring({ frame: frame - 102, fps, config: { damping: 10 } });
  const chipsS = spring({ frame: frame - 112, fps, config: { damping: 16 } });
  const liveFlash = interpolate(frame, [96, 98, 108], [0, 0.6, 0], clamp);

  return (
    <AbsoluteFill
      style={{
        fontFamily: FONT,
        opacity: out,
        transform: `scale(${punch(frame)})`,
      }}
    >
      {/* ================= FASE A ================= */}
      <AbsoluteFill style={{ opacity: phaseAOpacity }}>
        <div style={{ ...centerCol, top: 96 }}>
          <Pill text="DEV MODE ON 💻" color={YELLOW} />
        </div>

        <CodeEditor
          start={CODE_START}
          cps={CODE_CPS}
          width={960}
          height={790}
          steps={TERM_STEPS}
          style={{
            left: 60,
            top: 190,
            transform: `translate(${-1200 * exitA}px, ${editorY}px)`,
          }}
        />

        {/* pipeline */}
        <div
          style={{
            position: "absolute",
            left: 60,
            top: 1002,
            width: 960,
            display: "flex",
            justifyContent: "space-between",
            transform: `translateX(${1200 * exitA}px)`,
            opacity: range(frame, 14, 22, 0, 1),
          }}
        >
          {PIPE.map((s) => {
            const on = frame >= s.at;
            const pop = spring({ frame: frame - s.at, fps, config: { damping: 8 } });
            return (
              <div
                key={s.label}
                style={{
                  width: 300,
                  padding: "16px 0",
                  borderRadius: 999,
                  textAlign: "center",
                  fontSize: 30,
                  fontWeight: 900,
                  letterSpacing: 3,
                  color: on ? "#0b0f17" : "rgba(255,255,255,0.55)",
                  background: on ? GREEN : "rgba(255,255,255,0.08)",
                  border: `2px solid ${on ? GREEN : "rgba(255,255,255,0.2)"}`,
                  boxShadow: on ? `0 0 34px ${GREEN}88` : "none",
                  transform: `scale(${on ? interpolate(pop, [0, 1], [0.8, 1.04]) : 1})`,
                }}
              >
                {s.icon} {s.label}
              </div>
            );
          })}
        </div>

        {/* preview situs yang dirakit */}
        <BrowserWindow
          width={960}
          height={700}
          url="localhost:3000"
          style={{
            left: 60,
            top: 1090,
            transform: `translate(${1200 * exitA}px, ${browserY}px)`,
          }}
        >
          <div style={{ position: "absolute", inset: 0, padding: 24, boxSizing: "border-box" }}>
            <MiniSite p={THEMES[0].p} reveal={progress} rows={3} compact />
          </div>
        </BrowserWindow>

        <Sticker text="sat set ⚡" at={20} rot={-7} style={{ right: 50, top: 150 }} />
      </AbsoluteFill>

      {/* ================= FASE B ================= */}
      <div
        style={{
          ...centerCol,
          top: 96,
          opacity: interpolate(capS, [0, 0.3], [0, 1], clamp),
          transform: `scale(${interpolate(capS, [0, 1], [0.4, 1])})`,
        }}
      >
        <div
          style={{
            color: "#fff",
            fontSize: 118,
            fontWeight: 900,
            lineHeight: 1.05,
            letterSpacing: -2,
          }}
        >
          NO CAP. 🧢
        </div>
        <div
          style={{
            color: GREEN,
            fontSize: 96,
            fontWeight: 900,
            letterSpacing: -1,
            textShadow: `0 0 36px ${GREEN}99`,
          }}
        >
          IT'S LIVE 🌐
        </div>
      </div>

      <PhoneFrame
        style={{
          left: 240,
          top: 400,
          transform: `translateY(${phoneY}px)`,
        }}
        screenStyle={{ background: p.page }}
      >
        <MiniSite p={p} rows={3} addedAt={[122, 140, 156]} popIn={104} tapAt={168} />
      </PhoneFrame>

      <Cursor
        keys={[
          { f: 150, x: 930, y: 1700 },
          { f: 162, x: 560, y: 1500 },
          { f: 166, x: 560, y: 1500 },
        ]}
        tapAt={168}
      />
      <Confetti at={170} x={540} y={1450} />
      <EmojiBurst
        items={[
          { e: "🚀", a: -150 },
          { e: "🔥", a: -100 },
          { e: "✨", a: -50 },
          { e: "🌐", a: -10 },
        ]}
        at={98}
        cx={540}
        cy={980}
        dist={330}
      />

      <Sticker text="W 🏆" at={112} rot={-8} style={{ left: 30, top: 640 }} />
      <Sticker text="LET'S GO 🚀" at={140} rot={7} style={{ right: 24, top: 980 }} />
      <Sticker text="clean 🧼" at={160} rot={-6} style={{ left: 30, top: 1330 }} />

      {/* chip nama tema */}
      <div
        style={{
          position: "absolute",
          bottom: 62,
          width: "100%",
          display: "flex",
          justifyContent: "center",
          gap: 12,
          opacity: chipsS * out,
          transform: `translateY(${interpolate(chipsS, [0, 1], [40, 0])}px)`,
        }}
      >
        {THEMES.map((t, i) => {
          const on = i === activeTheme;
          return (
            <div
              key={t.name}
              style={{
                padding: "14px 22px",
                borderRadius: 999,
                fontSize: 26,
                fontWeight: 800,
                color: on ? "#0b0f17" : "rgba(255,255,255,0.7)",
                background: on ? CYAN : "rgba(255,255,255,0.08)",
                border: `1.5px solid ${on ? CYAN : "rgba(255,255,255,0.18)"}`,
                boxShadow: on ? `0 0 30px ${CYAN}88` : "none",
                transform: `scale(${on ? pulse(frame, 14, 0.03) : 1})`,
              }}
            >
              {t.name}
            </div>
          );
        })}
      </div>

      {/* flash saat LIVE */}
      <AbsoluteFill style={{ background: "#fff", opacity: liveFlash, pointerEvents: "none" }} />
    </AbsoluteFill>
  );
};
