import React from "react";
import { CYAN, MEME } from "../config";

/* =====================================================================
   GAYA UMUM: kaca (glassmorphism), pill, teks meme
   ===================================================================== */

export const glass: React.CSSProperties = {
  background: "rgba(255,255,255,0.06)",
  backdropFilter: "blur(24px)",
  WebkitBackdropFilter: "blur(24px)",
  border: "1.5px solid rgba(255,255,255,0.14)",
};

// Teks gaya meme klasik (huruf kapital + outline hitam)
export const memeText = (size: number): React.CSSProperties => ({
  fontFamily: MEME,
  fontSize: size,
  fontWeight: 900,
  color: "#fff",
  textTransform: "uppercase",
  letterSpacing: 1,
  lineHeight: 1,
  textAlign: "center",
  textShadow:
    "-3px -3px 0 #000, 3px -3px 0 #000, -3px 3px 0 #000, 3px 3px 0 #000, 0 6px 14px rgba(0,0,0,0.5)",
});

// Pill neon (label kecil di atas scene)
export const Pill: React.FC<{
  text: string;
  color?: string;
  size?: number;
  spacing?: number;
  style?: React.CSSProperties;
}> = ({ text, color = CYAN, size = 28, spacing = 5, style }) => (
  <div
    style={{
      padding: "14px 36px",
      borderRadius: 999,
      border: `2px solid ${color}`,
      color,
      fontSize: size,
      fontWeight: 800,
      letterSpacing: spacing,
      background: `${color}1a`,
      boxShadow: `0 0 30px ${color}66`,
      whiteSpace: "nowrap",
      ...style,
    }}
  >
    {text}
  </div>
);

// Kolom tengah penuh lebar (dipakai banyak scene)
export const centerCol: React.CSSProperties = {
  position: "absolute",
  left: 0,
  right: 0,
  display: "flex",
  flexDirection: "column",
  alignItems: "center",
  textAlign: "center",
};
