import { AbsoluteFill, useVideoConfig } from "remotion";
import { getSafeZone } from "../../theme/safeZones";

const stripe = "repeating-linear-gradient(45deg, rgba(239,68,68,0.28) 0 14px, rgba(239,68,68,0.12) 14px 28px)";

/** Mostra as áreas proibidas para texto essencial (topo 180px, direita 160px, rodapé 340px). */
export const SafeZoneDebugOverlay: React.FC = () => {
  const { width, height } = useVideoConfig();
  const s = getSafeZone(width, height);
  const label: React.CSSProperties = { position: "absolute", color: "#fff", font: "600 22px monospace", padding: 8 };
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <div style={{ position: "absolute", left: 0, top: 0, width, height: s.top, background: stripe }}>
        <span style={label}>TOPO {s.top}px</span>
      </div>
      <div style={{ position: "absolute", right: 0, top: 0, width: s.right, height, background: stripe }}>
        <span style={{ ...label, top: height / 2 }}>DIR {s.right}px</span>
      </div>
      <div style={{ position: "absolute", left: 0, bottom: 0, width, height: s.bottom, background: stripe }}>
        <span style={label}>RODAPÉ {s.bottom}px</span>
      </div>
      <div style={{ position: "absolute", left: 0, top: s.captionCenterY, width, borderTop: "2px dashed #06B6D4" }}>
        <span style={{ ...label, color: "#06B6D4" }}>linha das legendas</span>
      </div>
    </AbsoluteFill>
  );
};
