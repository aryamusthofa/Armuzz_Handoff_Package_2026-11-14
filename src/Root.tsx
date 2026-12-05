import React from "react";
import { Composition } from "remotion";
import { ArmuzzWebPromo } from "./ArmuzzWebPromo";
import { DURATION, FPS, H, W } from "./config";

export const RemotionRoot: React.FC = () => (
  <Composition
    id="ArmuzzWebPromo"
    component={ArmuzzWebPromo}
    durationInFrames={DURATION}
    fps={FPS}
    width={W}
    height={H}
  />
);
