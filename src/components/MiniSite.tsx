import React from "react";
import { interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { WA_GREEN } from "../config";
import { Palette } from "../themes";
import { clamp, pulse } from "../utils";

/* =====================================================================
   MINI SITE: mockup situs toko minuman (dipakai di HP, jendela browser,
   dan kartu perbandingan). Warna 100% dari Palette, jadi tema bisa
   berganti halus lewat paletteAt().
   ===================================================================== */

const ITEMS = [
  { emoji: "🍵", name: "Iced Matcha", price: "$2.5" },
  { emoji: "🧋", name: "Boba Latte", price: "$3.0" },
  { emoji: "🍰", name: "Cheesecake", price: "$3.5" },
];

type Props = {
  p: Palette;
  // 0..1 — seberapa jauh situs "dirakit" (untuk preview saat kode diketik)
  reveal?: number;
  rows?: number;
  // frame lokal saat tiap baris berubah jadi centang
  addedAt?: number[];
  // frame mulai animasi pop baris (null = statis)
  popIn?: number | null;
  // frame saat tombol WhatsApp diketuk
  tapAt?: number | null;
  compact?: boolean;
};

const part = (reveal: number, at: number): number =>
  interpolate(reveal, [at, at + 0.12], [0, 1], clamp);

/* ---------- satu baris produk ---------- */
const Row: React.FC<{
  p: Palette;
  emoji: string;
  name: string;
  price: string;
  visible: number;
  s: number;
  added: boolean;
  addPop: number;
  compact: boolean;
}> = ({ p, emoji, name, price, visible, s, added, addPop, compact }) => {
  const box = compact ? 64 : 90;
  const plus = compact ? 42 : 52;
  return (
    <div
      style={{
        display: "flex",
        alignItems: "center",
        gap: compact ? 16 : 20,
        padding: compact ? 14 : 20,
        borderRadius: compact ? 22 : 26,
        background: p.raised,
        border: `1.5px solid ${p.line}`,
        opacity: visible * s,
        transform: `translateX(${interpolate(s, [0, 1], [60, 0])}px)`,
      }}
    >
      <div
        style={{
          width: box,
          height: box,
          flexShrink: 0,
          borderRadius: compact ? 16 : 22,
          background: p.surface,
          display: "flex",
          alignItems: "center",
          justifyContent: "center",
          fontSize: compact ? 34 : 48,
        }}
      >
        {emoji}
      </div>
      <div style={{ flex: 1 }}>
        <div
          style={{
            color: p.ink,
            fontSize: compact ? 24 : 28,
            fontWeight: 800,
            lineHeight: 1.15,
          }}
        >
          {name}
        </div>
        <div
          style={{
            color: p.accent,
            fontSize: compact ? 22 : 25,
            fontWeight: 700,
            marginTop: 4,
          }}
        >
          {price}
        </div>
      </div>
      <div
        style={{
          width: plus,
          height: plus,
          flexShrink: 0,
          borderRadius: 16,
          background: p.accent,
          color: p.accentInk,
          fontSize: added ? 28 : 34,
          fontWeight: 900,
          display: "flex",
          alignItems: "center",
          justifyContent: "center",
          transform: `scale(${added ? interpolate(addPop, [0, 1], [0.6, 1]) : 1})`,
        }}
      >
        {added ? "✓" : "+"}
      </div>
    </div>
  );
};

export const MiniSite: React.FC<Props> = ({
  p,
  reveal = 1,
  rows = 3,
  addedAt = [],
  popIn = null,
  tapAt = null,
  compact = false,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const cart = addedAt.filter((f) => frame >= f).length;
  const glow = 0.5 + (Math.sin(frame / 5) + 1) * 0.25;
  const beat = pulse(frame, 38, 0.04);
  const tapped = tapAt !== null && frame >= tapAt;
  const tapPop =
    tapAt === null ? 0 : spring({ frame: frame - tapAt, fps, config: { damping: 8 } });

  const rowSpring = (i: number): number =>
    popIn === null
      ? 1
      : spring({ frame: frame - (popIn + i * 12), fps, config: { damping: 14 } });

  const gap = compact ? 14 : 20;

  return (
    <div
      style={{
        width: "100%",
        height: "100%",
        boxSizing: "border-box",
        background: p.page,
        display: "flex",
        flexDirection: "column",
        padding: compact ? "0 0 0" : 0,
        gap,
      }}
    >
      {/* navbar */}
      <div
        style={{
          opacity: part(reveal, 0.04),
          background: p.raised,
          border: `1.5px solid ${p.line}`,
          borderRadius: compact ? 22 : 26,
          padding: compact ? "12px 18px" : "18px 22px",
          display: "flex",
          alignItems: "center",
          justifyContent: "space-between",
        }}
      >
        <div style={{ display: "flex", alignItems: "center", gap: 14 }}>
          <div
            style={{
              width: compact ? 44 : 56,
              height: compact ? 44 : 56,
              borderRadius: 16,
              background: `linear-gradient(135deg, ${p.accent}, ${p.accent2})`,
              color: p.accentInk,
              display: "flex",
              alignItems: "center",
              justifyContent: "center",
              fontSize: compact ? 26 : 32,
              fontWeight: 900,
            }}
          >
            M
          </div>
          <div style={{ color: p.ink, fontSize: compact ? 26 : 32, fontWeight: 900 }}>
            Matcha House
          </div>
        </div>
        <div
          style={{
            display: "flex",
            alignItems: "center",
            gap: 10,
            padding: "8px 14px",
            borderRadius: 999,
            background: p.surface,
            color: p.ink,
            fontSize: compact ? 22 : 26,
            fontWeight: 800,
          }}
        >
          <span>🛒</span>
          <span
            style={{
              minWidth: 32,
              height: 32,
              borderRadius: 16,
              background: p.accent,
              color: p.accentInk,
              fontSize: 22,
              display: "flex",
              alignItems: "center",
              justifyContent: "center",
            }}
          >
            {cart}
          </span>
        </div>
      </div>

      {/* hero */}
      <div style={{ padding: "0 8px", opacity: part(reveal, 0.25) }}>
        <div
          style={{
            display: "inline-flex",
            alignItems: "center",
            gap: 10,
            color: p.accent,
            fontSize: compact ? 20 : 22,
            fontWeight: 800,
            letterSpacing: 4,
            marginBottom: compact ? 8 : 14,
          }}
        >
          <span
            style={{
              width: 14,
              height: 14,
              borderRadius: 7,
              background: "#22c55e",
              boxShadow: `0 0 ${12 * glow}px #22c55e`,
            }}
          />
          OPEN NOW
        </div>
        <div
          style={{
            color: p.ink,
            fontSize: compact ? 38 : 50,
            fontWeight: 900,
            lineHeight: 1.08,
            letterSpacing: -1,
          }}
        >
          Matcha, <span style={{ color: p.accent }}>one tap.</span> 🍵
        </div>
        {compact ? null : (
          <div
            style={{
              color: p.muted,
              fontSize: 24,
              fontWeight: 600,
              lineHeight: 1.3,
              marginTop: 14,
            }}
          >
            Fresh drinks. Fast order. Zero DM chaos.
          </div>
        )}
      </div>

      {/* produk */}
      <div style={{ display: "flex", flexDirection: "column", gap }}>
        {ITEMS.slice(0, rows).map((it, i) => (
          <Row
            key={it.name}
            p={p}
            emoji={it.emoji}
            name={it.name}
            price={it.price}
            visible={part(reveal, 0.45 + i * 0.13)}
            s={rowSpring(i)}
            added={addedAt[i] !== undefined && frame >= addedAt[i]}
            addPop={
              addedAt[i] === undefined
                ? 0
                : spring({ frame: frame - addedAt[i], fps, config: { damping: 8 } })
            }
            compact={compact}
          />
        ))}
      </div>

      <div style={{ flex: 1 }} />

      {/* tombol WhatsApp */}
      <div
        style={{
          opacity: part(reveal, 0.85),
          transform: `scale(${tapped ? interpolate(tapPop, [0, 1], [0.9, 1.04]) : beat})`,
          padding: compact ? "20px 16px" : "32px 20px",
          borderRadius: compact ? 24 : 30,
          background: tapped ? "#16a34a" : WA_GREEN,
          color: "#fff",
          fontSize: compact ? 28 : 36,
          fontWeight: 900,
          textAlign: "center",
          boxShadow: `0 0 ${40 * glow}px ${WA_GREEN}, 0 12px 30px rgba(0,0,0,0.3)`,
        }}
      >
        {tapped ? "Sent ✓ 🎉" : "Order on WhatsApp 💬"}
      </div>
    </div>
  );
};
