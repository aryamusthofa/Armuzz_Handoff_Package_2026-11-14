import {
  Easing,
  interpolate,
  random,
  spring,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";

/* =====================================================================
   UTILITAS ANIMASI
   ===================================================================== */

export const clamp = {
  extrapolateLeft: "clamp" as const,
  extrapolateRight: "clamp" as const,
};

type EaseFn = (t: number) => number;

export const ease = {
  out: Easing.out(Easing.cubic),
  in: Easing.in(Easing.cubic),
  inOut: Easing.inOut(Easing.cubic),
  quad: Easing.inOut(Easing.quad),
  back: Easing.out(Easing.back(1.7)),
  expo: Easing.out(Easing.exp),
};

// Interpolasi dua titik dengan clamp.
export const range = (
  frame: number,
  a: number,
  b: number,
  from: number,
  to: number,
  easing?: EaseFn
): number => interpolate(frame, [a, b], [from, to], { ...clamp, easing });

// 0 -> 1 -> tahan -> 0 (masuk lalu keluar).
export const fade = (
  frame: number,
  inA: number,
  inB: number,
  outA: number,
  outB: number
): number => interpolate(frame, [inA, inB, outA, outB], [0, 1, 1, 0], clamp);

// Fade-out akhir scene.
export const sceneOut = (frame: number, dur: number, len = 12): number =>
  interpolate(frame, [dur - len, dur - 1], [1, 0], clamp);

// Getaran layar yang meredup.
export const shake = (frame: number, start: number, dur: number, amp: number) => {
  const t = frame - start;
  if (t < 0 || t > dur) {
    return { x: 0, y: 0 };
  }
  const k = 1 - t / dur;
  return { x: Math.sin(t * 2.7) * amp * k, y: Math.cos(t * 3.3) * amp * k };
};

// Hentakan zoom singkat saat scene baru masuk.
export const punch = (frame: number, start = 0): number =>
  interpolate(frame, [start, start + 8], [1.1, 1], {
    ...clamp,
    easing: Easing.out(Easing.cubic),
  });

// Denyut halus (periodik).
export const pulse = (frame: number, period: number, amp: number): number =>
  1 + Math.sin((frame / period) * Math.PI * 2) * amp;

// Angka acak deterministik (aman untuk render).
export const rand = (seed: string | number, min = 0, max = 1): number =>
  min + random(seed) * (max - min);

// Efek mengetik: potong teks sesuai frame.
export const typed = (text: string, frame: number, start: number, cpf = 1): string => {
  const n = Math.floor((frame - start) * cpf);
  return text.slice(0, Math.max(0, Math.min(text.length, n)));
};

// Hitung naik (integer).
export const countUp = (
  frame: number,
  start: number,
  end: number,
  from: number,
  to: number
): number => Math.round(interpolate(frame, [start, end], [from, to], clamp));

// Kedip kursor (on/off).
export const blink = (frame: number, period = 16): boolean =>
  Math.floor(frame / (period / 2)) % 2 === 0;

// Spring "pop" dengan delay, dipakai hampir di semua elemen.
export const usePop = (delay = 0, damping = 11, mass = 0.7): number => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  return spring({ frame: frame - delay, fps, config: { damping, mass } });
};
