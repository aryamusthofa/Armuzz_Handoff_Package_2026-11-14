import React from "react";
import { AbsoluteFill, Audio, Sequence, interpolate, staticFile } from "remotion";
import { AUDIO_FILE, BG, DURATION, POP_FRAMES, SFX_FILE, TL } from "./config";
import { clamp } from "./utils";
import { Background } from "./components/Background";
import { SceneHook } from "./scenes/SceneHook";
import { ScenePain } from "./scenes/ScenePain";
import { SceneBuild } from "./scenes/SceneBuild";
import { SceneFeatures } from "./scenes/SceneFeatures";
import { SceneIdentity } from "./scenes/SceneIdentity";
import { SceneCTA } from "./scenes/SceneCTA";
import { LoopBridge } from "./scenes/LoopBridge";

/* =====================================================================
   KOMPOSISI UTAMA — ARMUZZ WEB STUDIO PROMO (1080x1920, 30fps, 32 detik)
   Hook -> Pain -> Build -> Features -> Identity -> CTA -> loop ke frame 0
   ===================================================================== */

const Pop: React.FC<{ at: number }> = ({ at }) => {
  if (!SFX_FILE) {
    return null;
  }
  return (
    <Sequence from={at} durationInFrames={45}>
      <Audio src={staticFile(SFX_FILE)} volume={0.7} />
    </Sequence>
  );
};

export const ArmuzzWebPromo: React.FC = () => {
  return (
    <AbsoluteFill style={{ backgroundColor: BG }}>
      {AUDIO_FILE ? (
        <Audio
          src={staticFile(AUDIO_FILE)}
          volume={(f) =>
            interpolate(f, [0, 15, DURATION - 15, DURATION], [0, 0.7, 0.7, 0], clamp)
          }
        />
      ) : null}
      {POP_FRAMES.map((f) => (
        <Pop key={f} at={f} />
      ))}

      <Background />

      <Sequence from={TL.hook.from} durationInFrames={TL.hook.dur}>
        <SceneHook />
      </Sequence>
      <Sequence from={TL.pain.from} durationInFrames={TL.pain.dur}>
        <ScenePain />
      </Sequence>
      <Sequence from={TL.build.from} durationInFrames={TL.build.dur}>
        <SceneBuild />
      </Sequence>
      <Sequence from={TL.features.from} durationInFrames={TL.features.dur}>
        <SceneFeatures />
      </Sequence>
      <Sequence from={TL.identity.from} durationInFrames={TL.identity.dur}>
        <SceneIdentity />
      </Sequence>
      <Sequence from={TL.cta.from} durationInFrames={TL.cta.dur}>
        <SceneCTA />
      </Sequence>
      <Sequence from={TL.loop.from} durationInFrames={TL.loop.dur}>
        <LoopBridge />
      </Sequence>
    </AbsoluteFill>
  );
};

export default ArmuzzWebPromo;
