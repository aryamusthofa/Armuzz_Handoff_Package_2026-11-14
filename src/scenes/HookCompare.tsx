import React from "react";
import { interpolate, useCurrentFrame } from "remotion";
import { BG, CYAN, PINK } from "../config";
import { THEMES } from "../themes";
import { clamp, pulse, range } from "../utils";
import { memeText } from "../components/Glass";
import { MiniSite } from "../components/MiniSite";

/* =====================================================================
   KARTU PERBANDINGAN (slider before/after)
   Kiri  = NPC          : toko tanpa web, DM berantakan, abu-abu
   Kanan = MAIN CHARACTER: toko yang sama, punya web rapi dan berwarna
   Semua statis penuh di frame 0 (aman untuk thumbnail & loop).
   ===================================================================== */

const CHAOS = [
  { t: "price?", x: 36, y: 190, r: -4 },
  { t: "menu??", x: 330, y: 255, r: 5 },
  { t: "open??", x: 70, y: 330, r: -2 },
  { t: "where??", x: 370, y: 405, r: 4 },
  { t: "link???", x: 36, y: 470, r: -5 },
  { t: "hello?? 🦗", x: 300, y: 540, r: 3 },
  { t: "price?? 😭", x: 60, y: 610, r: -3 },
];

const ChaosView: React.FC = () => {
  const frame = useCurrentFrame();
  const badge = pulse(frame, 20, 0.08);
  return (
    <div
      style={{
        position: "absolute",
        inset: 0,
        overflow: "hidden",
        background: "linear-gradient(160deg, #6b6f73, #4a4d50)",
        filter: "grayscale(0.85) contrast(0.92) brightness(0.9)",
      }}
    >
      {CHAOS.map((c) => (
        <div
          key={c.t}
          style={{
            position: "absolute",
            left: c.x,
            top: c.y,
            padding: "12px 26px",
            borderRadius: 26,
            background: "#e5e7eb",
            color: "#374151",
            fontSize: 36,
            fontWeight: 800,
            whiteSpace: "nowrap",
            transform: `rotate(${c.r}deg)`,
            boxShadow: "0 8px 20px rgba(0,0,0,0.35)",
          }}
        >
          {c.t}
        </div>
      ))}
      <div
        style={{
          position: "absolute",
          right: 30,
          top: 96,
          width: 104,
          height: 104,
          borderRadius: 52,
          background: PINK,
          color: "#fff",
          fontSize: 40,
          fontWeight: 900,
          display: "flex",
          alignItems: "center",
          justifyContent: "center",
          transform: `scale(${badge})`,
          boxShadow: `0 0 36px ${PINK}`,
        }}
      >
        99+
      </div>
      <div style={{ position: "absolute", left: 28, top: 94, fontSize: 84 }}>😵‍💫</div>
      <div style={{ position: "absolute", left: 0, right: 0, top: 104, ...memeText(58) }}>
        SAME SHOP
      </div>
      <div style={{ position: "absolute", left: 16, right: 16, bottom: 26, ...memeText(58) }}>
        NO WEBSITE 💀
      </div>
    </div>
  );
};

const ShopView: React.FC = () => {
  const p = THEMES[2].p;
  return (
    <div
      style={{
        position: "absolute",
        inset: 0,
        overflow: "hidden",
        background: `linear-gradient(160deg, ${p.page}, ${p.surface})`,
      }}
    >
      <div
        style={{
          position: "absolute",
          left: 28,
          right: 28,
          top: 172,
          bottom: 96,
        }}
      >
        <MiniSite p={p} rows={2} compact />
      </div>
      <div style={{ position: "absolute", left: 0, right: 0, top: 104, ...memeText(58) }}>
        SAME SHOP
      </div>
      <div style={{ position: "absolute", left: 16, right: 16, bottom: 26, ...memeText(58) }}>
        HAS WEBSITE 😎
      </div>
    </div>
  );
};

export const CompareCard: React.FC<{ pos: number }> = ({ pos }) => {
  const frame = useCurrentFrame();
  const flash = interpolate(frame, [104, 106, 116], [0, 0.55, 0], clamp);
  const handleOpacity = range(pos, 96, 100, 1, 0);
  const leftActive = pos < 50;

  const labelStyle = (active: boolean): React.CSSProperties => ({
    position: "absolute",
    top: 28,
    padding: "12px 22px",
    borderRadius: 999,
    fontSize: 24,
    fontWeight: 900,
    letterSpacing: 2,
    color: active ? BG : "#fff",
    background: active ? "#fff" : "rgba(0,0,0,0.55)",
  });

  return (
    <div
      style={{
        position: "relative",
        width: 760,
        height: 800,
        borderRadius: 56,
        overflow: "hidden",
        border: "3px solid rgba(255,255,255,0.22)",
        boxShadow: `0 30px 90px rgba(0,0,0,0.6), 0 0 70px ${CYAN}33`,
        boxSizing: "border-box",
      }}
    >
      <ChaosView />
      <div
        style={{
          position: "absolute",
          inset: 0,
          clipPath: `inset(0 ${100 - pos}% 0 0)`,
        }}
      >
        <ShopView />
      </div>
      <div
        style={{
          position: "absolute",
          top: 0,
          bottom: 0,
          left: `${pos}%`,
          width: 6,
          marginLeft: -3,
          background: "#fff",
          opacity: handleOpacity,
          boxShadow: "0 0 24px rgba(255,255,255,0.9)",
        }}
      />
      <div
        style={{
          position: "absolute",
          top: "50%",
          left: `${pos}%`,
          width: 84,
          height: 84,
          marginLeft: -42,
          marginTop: -42,
          borderRadius: "50%",
          background: "#fff",
          color: BG,
          fontSize: 40,
          fontWeight: 900,
          display: "flex",
          alignItems: "center",
          justifyContent: "center",
          opacity: handleOpacity,
          boxShadow: "0 10px 30px rgba(0,0,0,0.45)",
        }}
      >
        ↔
      </div>
      <div style={{ ...labelStyle(leftActive), left: 28 }}>NPC 🗿</div>
      <div style={{ ...labelStyle(!leftActive), right: 28 }}>MAIN CHARACTER ✨</div>
      <div
        style={{
          position: "absolute",
          inset: 0,
          background: "#fff",
          opacity: flash,
        }}
      />
    </div>
  );
};
