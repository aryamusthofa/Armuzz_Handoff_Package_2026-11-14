import React from "react";
import { useCurrentFrame } from "remotion";
import { CYAN, GREEN, MONO, YELLOW } from "../config";
import { blink, typed } from "../utils";

/* =====================================================================
   EDITOR KODE (diketik otomatis) + PANEL TERMINAL
   ===================================================================== */

type Tok = [string, string];

const C = {
  tag: "#7dd3fc",
  attr: "#fbbf24",
  str: "#86efac",
  text: "#e2e8f0",
  punct: "#94a3b8",
  comment: "#64748b",
  kw: "#f472b6",
  fn: "#a78bfa",
  num: "#fb923c",
  prop: "#67e8f9",
};

export const CODE: Tok[][] = [
  [["<main", C.tag], [" class=", C.attr], ['"shop"', C.str], [">", C.tag]],
  [["  <h1>", C.tag], ["Matcha House 🍵", C.text], ["</h1>", C.tag]],
  [["  <p>", C.tag], ["Fresh. Fast. Online.", C.text], ["</p>", C.tag]],
  [["  <button", C.tag], [" id=", C.attr], ['"order"', C.str], [">", C.tag]],
  [["    Order now ↗", C.text]],
  [["  </button>", C.tag]],
  [["</main>", C.tag]],
  [["", C.text]],
  [["/* theme.css */", C.comment]],
  [[":root", C.fn], [" {", C.punct]],
  [["  --accent", C.prop], [": ", C.punct], ["#28644a", C.num], [";", C.punct]],
  [["  --radius", C.prop], [": ", C.punct], ["28px", C.num], [";", C.punct]],
  [["}", C.punct]],
  [[".shop", C.fn], [" { ", C.punct], ["display", C.prop], [": grid; }", C.punct]],
  [["", C.text]],
  [["// order.js", C.comment]],
  [["order", C.text], [".onclick", C.prop], [" = ", C.punct], ["() ", C.punct], ["=>", C.kw], [" {", C.punct]],
  [["  openWhatsApp", C.fn], ["(cart);", C.punct]],
  [["};", C.punct]],
];

export const CODE_TOTAL = CODE.reduce(
  (n, line) => n + line.reduce((m, [t]) => m + t.length, 0) + 1,
  0
);

// Progres ketikan 0..1 (dipakai untuk "merakit" preview situs).
export const codeProgress = (frame: number, start: number, cps: number): number =>
  Math.max(0, Math.min(1, ((frame - start) * cps) / CODE_TOTAL));

const LINE_H = 40;

/* ---------- Terminal ---------- */
export type TermStep = {
  at: number;
  text: string;
  color?: string;
  type?: boolean;
  cpf?: number;
  prompt?: boolean;
};

export const Terminal: React.FC<{
  steps: TermStep[];
  height: number;
}> = ({ steps, height }) => {
  const frame = useCurrentFrame();
  const shown = steps.filter((s) => frame >= s.at);
  const visible = shown.slice(-4);
  const last = shown[shown.length - 1];
  return (
    <div
      style={{
        height,
        boxSizing: "border-box",
        padding: "16px 26px",
        background: "#020617",
        borderTop: "2px solid rgba(255,255,255,0.1)",
        fontFamily: MONO,
        fontSize: 28,
        fontWeight: 700,
        overflow: "hidden",
      }}
    >
      {visible.map((s) => {
        const txt = s.type ? typed(s.text, frame, s.at, s.cpf ?? 1.2) : s.text;
        const isLast = s === last;
        return (
          <div key={s.at} style={{ color: s.color ?? "#e2e8f0", lineHeight: 1.5, whiteSpace: "pre" }}>
            {s.prompt ? <span style={{ color: GREEN }}>$ </span> : null}
            {txt}
            {isLast && s.type && blink(frame) ? (
              <span style={{ color: CYAN }}>▍</span>
            ) : null}
          </div>
        );
      })}
    </div>
  );
};

/* ---------- Editor ---------- */
export const CodeEditor: React.FC<{
  start: number;
  cps: number;
  width: number;
  height: number;
  termHeight?: number;
  steps: TermStep[];
  style?: React.CSSProperties;
}> = ({ start, cps, width, height, termHeight = 190, steps, style }) => {
  const frame = useCurrentFrame();
  const left = Math.max(0, Math.floor((frame - start) * cps));
  const codeH = height - 84 - termHeight;

  let consumed = 0;
  let caretLine = 0;
  const rows = CODE.map((line, i) => {
    const len = line.reduce((n, [t]) => n + t.length, 0);
    const vis = left - consumed;
    consumed += len + 1;
    if (vis >= 0 && vis <= len) {
      caretLine = i;
    }
    return { line, i, len, vis };
  });
  if (left >= CODE_TOTAL) {
    caretLine = CODE.length - 1;
  }

  const scroll = Math.max(0, (caretLine + 1) * LINE_H - codeH + 30);

  const renderLine = (line: Tok[], count: number) => {
    let rest = count;
    return line.map(([t, color], k) => {
      const part = t.slice(0, Math.max(0, rest));
      rest -= t.length;
      return (
        <span key={k} style={{ color }}>
          {part}
        </span>
      );
    });
  };

  return (
    <div
      style={{
        position: "absolute",
        width,
        height,
        borderRadius: 36,
        overflow: "hidden",
        background: "#0f172a",
        border: "2px solid rgba(255,255,255,0.16)",
        boxShadow: `0 30px 90px rgba(0,0,0,0.6), 0 0 60px ${CYAN}33`,
        boxSizing: "border-box",
        ...style,
      }}
    >
      {/* title bar */}
      <div
        style={{
          height: 84,
          display: "flex",
          alignItems: "center",
          gap: 14,
          padding: "0 26px",
          background: "#1e293b",
        }}
      >
        {["#ff5f57", "#febc2e", "#28c840"].map((c) => (
          <div key={c} style={{ width: 20, height: 20, borderRadius: 10, background: c }} />
        ))}
        <div
          style={{
            marginLeft: 20,
            padding: "8px 22px",
            borderRadius: 14,
            background: "#0f172a",
            color: "#fff",
            fontFamily: MONO,
            fontSize: 26,
            fontWeight: 700,
          }}
        >
          shop.html
        </div>
        <div style={{ flex: 1 }} />
        <div style={{ color: YELLOW, fontSize: 26, fontFamily: MONO, fontWeight: 700 }}>
          ● DEV
        </div>
      </div>

      {/* code area */}
      <div style={{ height: codeH, overflow: "hidden", position: "relative" }}>
        <div style={{ transform: `translateY(${-scroll}px)`, paddingTop: 16 }}>
          {rows.map((r) =>
            r.vis < 0 ? null : (
              <div
                key={r.i}
                style={{
                  height: LINE_H,
                  display: "flex",
                  alignItems: "center",
                  fontFamily: MONO,
                  fontSize: 29,
                  fontWeight: 600,
                  whiteSpace: "pre",
                }}
              >
                <span
                  style={{
                    width: 70,
                    textAlign: "right",
                    paddingRight: 24,
                    color: "#475569",
                    flexShrink: 0,
                  }}
                >
                  {r.i + 1}
                </span>
                {renderLine(r.line, r.vis)}
                {r.i === caretLine && blink(frame, 12) ? (
                  <span style={{ color: CYAN }}>▍</span>
                ) : null}
              </div>
            )
          )}
        </div>
      </div>

      <Terminal steps={steps} height={termHeight} />
    </div>
  );
};
