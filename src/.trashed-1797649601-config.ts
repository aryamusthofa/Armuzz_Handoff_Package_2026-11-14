/* =====================================================================
   KONFIGURASI GLOBAL — ARMUZZ WEB STUDIO PROMO
   Semua angka timeline, warna, audio, dan data identitas ada di sini,
   jadi cukup ubah satu file untuk menyesuaikan seluruh video.
   ===================================================================== */

export const W = 1080;
export const H = 1920;
export const FPS = 30;

// 960 frame / 30 fps = 32 detik (target 27-34 detik)
export const DURATION = 960;

/* ---------- Warna dasar ---------- */
export const BG = "#0b0f17";
export const CYAN = "#38bdf8";
export const GREEN = "#22c55e";
export const PINK = "#ff2d55";
export const YELLOW = "#facc15";
export const VIOLET = "#a78bfa";
export const WA_GREEN = "#25d366";

/* ---------- Font ---------- */
export const FONT =
  "system-ui, -apple-system, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif";
export const MEME =
  "Impact, Haettenschweiler, 'Arial Narrow Bold', 'Arial Black', sans-serif";
export const MONO =
  "'JetBrains Mono', 'Fira Code', Menlo, Consolas, 'Courier New', monospace";

/* ---------- Audio ----------
   File harus ada di folder `public/`. null = tanpa audio. */
export const AUDIO_FILE: string | null = "music.mp3"; // musik latar
export const SFX_FILE: string | null = "pop.mp3"; // efek suara pendek

/* ---------- Timeline (frame absolut) ----------
   hook      0 - 165   : SAME SHOP -> poll -> plot twist
   pain      165 - 270 : DM banjir -> COOKED -> ONE LINK
   build     270 - 465 : kode diketik -> deploy -> HP 4 tema
   features  465 - 630 : 8 fitur + custom
   identity  630 - 825 : kartu karakter ala game (identitas Arya)
   cta       825 - 960 : ajakan DM + URL
   loop      930 - 960 : menyatu ke frame 0 */
export const TL = {
  hook: { from: 0, dur: 165 },
  pain: { from: 165, dur: 105 },
  build: { from: 270, dur: 195 },
  features: { from: 465, dur: 165 },
  identity: { from: 630, dur: 195 },
  cta: { from: 825, dur: 135 },
  loop: { from: 930, dur: 30 },
} as const;

// Frame absolut tempat efek "pop" dibunyikan.
export const POP_FRAMES = [
  // hook
  0, 50, 55, 59, 63, 67, 92, 100, 104,
  // pain
  171, 179, 187, 195, 203, 211, 227, 245,
  // build
  280, 300, 328, 348, 354, 382, 398, 420, 438, 442,
  // features
  473, 483, 493, 503, 513, 523, 533, 543, 585,
  // identity
  630, 648, 664, 676, 688, 700, 730, 760, 790,
  // cta
  825, 847, 859, 881,
];

/* ---------- Brand ---------- */
export const BRAND = {
  name: "ARMUZZ",
  tagline: "WEB STUDIO",
  demoUrl: "aryamusthofa.github.io/armuzzumkm",
};

/* ---------- Identitas (tampil di scene identity & CTA) ---------- */
export const IDENTITY = {
  fullName: ["Arya Musthofa", "Roja"],
  aliases: ["Armuzz", "Arya", "Musthofa"],
  level: "LVL 01 · FRESHMAN",
  rows: [
    { icon: "🎓", text: "Informatics Engineering · Class of 2026" },
    { icon: "📍", text: "Central Java, Indonesia" },
    { icon: "💼", text: "Internship @ PT Dieng Cyber Indonesia" },
  ],
  hobbies: [
    { icon: "🌐", label: "Internet & socials" },
    { icon: "🎮", label: "Gaming" },
    { icon: "🧠", label: "Learning tech" },
  ],
  stats: [
    { label: "RICE 🍚", value: "100", fill: 1 },
    { label: "AMBITION", value: "∞", fill: 1 },
    { label: "CURIOSITY", value: "99", fill: 0.99 },
  ],
  // teks utama Inggris (biar global), teks asli Indonesia di bawahnya
  mottos: [
    {
      icon: "🍚",
      main: "Just a regular human who eats rice. With huge dreams.",
      original: "Hanya manusia biasa makan nasi saja, yang punya ambisi impian besar.",
    },
    {
      icon: "⏳",
      main: "Everything has its right time to show what you can do.",
      original: "Semua pasti ada waktu dan masa yang tepat untuk membuktikan keahlianmu.",
    },
    {
      icon: "🧠",
      main: "Make them understand first. Sharp words come later.",
      original: "Kasih paham dulu sebelum kasih omongan tajam.",
    },
  ],
};

/* ---------- Teks loop ---------- */
export const LOOP_CAPTION = "wait… what was different? 🤨";
