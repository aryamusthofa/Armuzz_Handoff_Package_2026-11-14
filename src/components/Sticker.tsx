import React from "react";
import { interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { BG } from "../config";
import { clamp } from "../utils";

/* =====================================================================
   STIKER ala sticker chat: pop, miring, dan goyang halus
   ===================================================================== */

export const Sticker: React.FC<{
  text: string;
  at: number;
  rot: number;
  style: React.CSSProperties;
  fontSize?: number;
  bg?: string;
  color?: string;
}> = ({ text, at, rot, style, fontSize = 36, bg = "#fff", color = BG }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const s = spring({
    frame: frame - at,
    fps,
    config: { damping: 8, mass: 0.6 },
  });
  const wobble = Math.sin((frame - at) / 6) * 2.5;
  return (
    <div
      style={{
        position: "absolute",
        padding: "14px 26px",
        borderRadius: 22,
        background: bg,
        color,
        fontSize,
        fontWeight: 900,
        whiteSpace: "nowrap",
        boxShadow: "0 12px 30px rgba(0,0,0,0.45)",
        opacity: interpolate(s, [0, 0.3], [0, 1], clamp),
        transform: `scale(${s}) rotate(${rot + wobble}deg)`,
        ...style,
      }}
    >
      {text}
    </div>
  );
};
