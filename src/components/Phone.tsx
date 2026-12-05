import React from "react";
import { CYAN, MONO } from "../config";

/* =====================================================================
   MOCKUP: HP dan jendela browser
   ===================================================================== */

export const PhoneFrame: React.FC<{
  width?: number;
  height?: number;
  style?: React.CSSProperties;
  screenStyle?: React.CSSProperties;
  children?: React.ReactNode;
}> = ({ width = 600, height = 1240, style, screenStyle, children }) => (
  <div
    style={{
      position: "absolute",
      width,
      height,
      borderRadius: 90,
      border: "18px solid #1e293b",
      background: "#0f172a",
      boxShadow: `0 40px 120px rgba(0,0,0,0.7), 0 0 80px ${CYAN}44`,
      overflow: "hidden",
      boxSizing: "border-box",
      ...style,
    }}
  >
    <div
      style={{
        position: "absolute",
        top: 14,
        left: "50%",
        marginLeft: -70,
        width: 140,
        height: 34,
        borderRadius: 20,
        background: "#020617",
        zIndex: 5,
      }}
    />
    <div
      style={{
        position: "absolute",
        inset: 0,
        display: "flex",
        flexDirection: "column",
        padding: "70px 28px 28px",
        boxSizing: "border-box",
        ...screenStyle,
      }}
    >
      {children}
    </div>
  </div>
);

// Kotak URL (dipakai di jendela browser & scene "one link")
export const AddressBar: React.FC<{
  text: string;
  width?: number | string;
  fontSize?: number;
  caret?: boolean;
  style?: React.CSSProperties;
}> = ({ text, width = "100%", fontSize = 34, caret = false, style }) => (
  <div
    style={{
      width,
      boxSizing: "border-box",
      display: "flex",
      alignItems: "center",
      gap: 16,
      padding: "18px 28px",
      borderRadius: 999,
      background: "rgba(255,255,255,0.1)",
      border: "1.5px solid rgba(255,255,255,0.2)",
      color: "#fff",
      fontFamily: MONO,
      fontSize,
      fontWeight: 700,
      ...style,
    }}
  >
    <span style={{ fontSize: fontSize * 0.9 }}>🔒</span>
    <span>
      {text}
      {caret ? <span style={{ color: CYAN }}>▍</span> : null}
    </span>
  </div>
);

export const BrowserWindow: React.FC<{
  width: number;
  height: number;
  url: string;
  style?: React.CSSProperties;
  children?: React.ReactNode;
}> = ({ width, height, url, style, children }) => (
  <div
    style={{
      position: "absolute",
      width,
      height,
      borderRadius: 36,
      overflow: "hidden",
      border: "2px solid rgba(255,255,255,0.18)",
      background: "#0f172a",
      boxShadow: `0 30px 90px rgba(0,0,0,0.6), 0 0 60px ${CYAN}33`,
      display: "flex",
      flexDirection: "column",
      boxSizing: "border-box",
      ...style,
    }}
  >
    <div
      style={{
        height: 84,
        flexShrink: 0,
        display: "flex",
        alignItems: "center",
        gap: 14,
        padding: "0 26px",
        background: "#1e293b",
      }}
    >
      {["#ff5f57", "#febc2e", "#28c840"].map((c) => (
        <div
          key={c}
          style={{ width: 20, height: 20, borderRadius: 10, background: c }}
        />
      ))}
      <AddressBar
        text={url}
        fontSize={24}
        style={{ marginLeft: 16, padding: "10px 22px", flex: 1 }}
      />
    </div>
    <div style={{ flex: 1, position: "relative", overflow: "hidden" }}>
      {children}
    </div>
  </div>
);
