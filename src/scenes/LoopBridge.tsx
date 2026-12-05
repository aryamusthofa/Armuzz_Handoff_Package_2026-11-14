import React from "react";
import { AbsoluteFill, Freeze, useCurrentFrame } from "remotion";
import { FONT, LOOP_CAPTION } from "../config";
import { fade, range } from "../utils";
import { glass } from "../components/Glass";
import { SceneHook } from "./SceneHook";

/* =====================================================================
   JEMBATAN LOOP (frame 930 - 960, lokal 0 - 30)
   Memudar perlahan ke frame 0 persis (hook dibekukan di frame 0), jadi
   saat video berulang tidak ada loncatan. Kalimat penutup nyambung ke
   kalimat pembuka: "wait… what was different?" -> "SAME SHOP."
   ===================================================================== */

export const LoopBridge: React.FC = () => {
  const frame = useCurrentFrame();
  const bg = range(frame, 0, 14, 0, 1);
  const cap = fade(frame, 4, 12, 22, 28);
  return (
    <AbsoluteFill style={{ opacity: bg }}>
      <Freeze frame={0}>
        <SceneHook />
      </Freeze>
      <div
        style={{
          position: "absolute",
          left: 0,
          right: 0,
          top: 1400,
          display: "flex",
          justifyContent: "center",
          opacity: cap,
          fontFamily: FONT,
        }}
      >
        <div
          style={{
            ...glass,
            padding: "26px 44px",
            borderRadius: 40,
            color: "#fff",
            fontSize: 50,
            fontWeight: 900,
          }}
        >
          {LOOP_CAPTION}
        </div>
      </div>
    </AbsoluteFill>
  );
};
