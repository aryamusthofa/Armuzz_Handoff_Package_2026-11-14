import { interpolateColors } from "remotion";

/* =====================================================================
   EMPAT TEMA SITUS (token dari assets/css/style.css di repo)
   ===================================================================== */

export type Palette = {
  page: string;
  raised: string;
  surface: string;
  ink: string;
  muted: string;
  line: string;
  accent: string;
  accent2: string;
  accentInk: string;
};

export const THEMES: { name: string; p: Palette }[] = [
  {
    name: "Warm Paper",
    p: {
      page: "#f6efe8",
      raised: "#fffaf4",
      surface: "#f0e2d2",
      ink: "#2d201a",
      muted: "#6c564a",
      line: "rgba(73,45,29,0.14)",
      accent: "#85492c",
      accent2: "#a66a41",
      accentInk: "#fffdf9",
    },
  },
  {
    name: "Deep Dark",
    p: {
      page: "#151716",
      raised: "#1e211f",
      surface: "#272a27",
      ink: "#f3f0e8",
      muted: "#b9b8ae",
      line: "rgba(237,236,228,0.14)",
      accent: "#e5b58b",
      accent2: "#f1c89f",
      accentInk: "#241a13",
    },
  },
  {
    name: "Clean Light",
    p: {
      page: "#f5f7f6",
      raised: "#ffffff",
      surface: "#edf2ee",
      ink: "#1d2924",
      muted: "#53665b",
      line: "rgba(31,52,41,0.13)",
      accent: "#28644a",
      accent2: "#3f8f6a",
      accentInk: "#ffffff",
    },
  },
  {
    name: "RGB Pulse",
    p: {
      page: "#11141d",
      raised: "#191d28",
      surface: "#202533",
      ink: "#eff2ff",
      muted: "#b7c0d8",
      line: "rgba(218,226,255,0.16)",
      accent: "#aab8ff",
      accent2: "#d89acb",
      accentInk: "#151827",
    },
  },
];

const KEYS: (keyof Palette)[] = [
  "page",
  "raised",
  "surface",
  "ink",
  "muted",
  "line",
  "accent",
  "accent2",
  "accentInk",
];

// Palet pada frame tertentu. `frames` harus naik terus,
// `order` = indeks tema untuk tiap keyframe (tahan lalu transisi).
export const paletteAt = (
  frame: number,
  frames: number[],
  order: number[]
): Palette => {
  const out = {} as Palette;
  for (const k of KEYS) {
    out[k] = interpolateColors(
      frame,
      frames,
      order.map((i) => THEMES[i].p[k])
    );
  }
  return out;
};

// Tema yang sedang "aktif" (untuk chip nama tema).
export const activeThemeAt = (
  frame: number,
  frames: number[],
  order: number[]
): number => {
  for (let k = 0; k < frames.length - 1; k++) {
    if (frame < (frames[k] + frames[k + 1]) / 2) {
      return order[k];
    }
  }
  return order[order.length - 1];
};

// Palet statis (tanpa animasi).
export const staticPalette = (i: number): Palette => THEMES[i].p;
