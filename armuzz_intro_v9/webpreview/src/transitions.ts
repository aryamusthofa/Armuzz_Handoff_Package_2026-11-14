export type TransitionId =
  | "fade"
  | "wipe"
  | "punch"
  | "slideUp"
  | "iris"
  | "glitch"
  | "blur";

export type TransitionDef = {
  id: TransitionId;
  label: string;
  desc: string;
  cls: string;
};

export const TRANSITIONS: TransitionDef[] = [
  { id: "fade",    label: "Fade",        desc: "Cross-dissolve halus. Aman, netral.",                 cls: "t-fade" },
  { id: "wipe",    label: "Diagonal Wipe", desc: "Sapuan diagonal — cocok putih → gelap.",            cls: "t-wipe" },
  { id: "punch",   label: "Punch Zoom",  desc: "Zoom tembus + blur. Buat masuk ke editor.",           cls: "t-punch" },
  { id: "slideUp", label: "Slide Up",    desc: "Naik seperti sheet. Cocok wall → outro.",             cls: "t-slideUp" },
  { id: "iris",    label: "Iris",        desc: "Buka dari tengah. Dramatis untuk reveal.",            cls: "t-iris" },
  { id: "glitch",  label: "Glitch Cut",  desc: "Potongan digital. Pas untuk impact drop.",            cls: "t-glitch" },
  { id: "blur",    label: "Blur Dissolve", desc: "Blur → tajam. Lembut tapi terasa mahal.",           cls: "t-blur" },
];

/** Transisi yang dipilih untuk tiap batas scene (bukan semua fade). */
export type Boundary = {
  at: number;
  from: string;
  to: string;
  transition: TransitionId;
  why: string;
};

export const BOUNDARIES: Boundary[] = [
  { at: 2.6,  from: "Hook",     to: "Editor",   transition: "punch",    why: "Masuk ke dunia editor terasa 'nyemplung', bukan sekadar pudar." },
  { at: 9.3,  from: "Editor",   to: "Identity", transition: "wipe",     why: "Putih → gelap paling enak pakai sapuan diagonal." },
  { at: 15.0, from: "Identity", to: "X Drop",   transition: "glitch",   why: "Impact drop: potongan digital + flash, bukan fade." },
  { at: 16.2, from: "X Drop",   to: "Wall",     transition: "iris",     why: "X membuka jadi 100 foto — reveal dari tengah." },
  { at: 21.0, from: "Wall",     to: "Outro",    transition: "slideUp",  why: "Konten naik seperti sheet, memberi ruang ke teks." },
];

/** Animasi di dalam scene (bukan transisi). */
export const SCENE_MOTION: Record<string, string[]> = {
  Hook:     ["Typewriter per karakter", "Glitch strip saat masuk", "Emoji 😜 pop (scale+blur)"],
  Editor:   ["Camera Ken-Burns (pan+zoom)", "Screen-slide ke layar VS Code", "Cursor & highlight bergerak"],
  Identity: ["Huruf muncul spring", "Pill pop berurutan", "Partikel X mengalir"],
  "X Drop": ["Beat-pulse tiap 8th-note", "Scan highlight menyapu", "Shake halus"],
  Wall:     ["Tile pop bergiliran (stagger)", "Zoom pelan 1.00→1.12", "Kartu hero masuk per beat"],
  Outro:    ["Typewriter", "CTA pulse 1.0↔1.035", "Cutout breath + sway", "Cursor berkedip"],
};

/** Zona yang terukur 'stuck' (dari audit diff piksel). */
export const STUCK = [
  { from: 12.0, to: 16.5, note: "X diam — diff 7.0 → 0.42" },
  { from: 23.25, to: 27.75, note: "Outro diam — diff 4.0 → 0.86" },
];
