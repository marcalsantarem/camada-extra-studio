import { useMemo } from "react";
import { CanvasTexture, SRGBColorSpace } from "three";
import { fonts } from "../../theme/tokens";

export interface TextPanelProps {
  text: string;
  position: [number, number, number];
  rotationY?: number;
  /** largura x altura em metros */
  size: [number, number];
  bg?: string;
  fg?: string;
  border?: string;
  /** luz própria (letreiro iluminado) */
  glow?: boolean;
  font?: "heading" | "mono";
  /** inclinação (rad): -π/2 deita o texto no chão/mesa */
  rotationX?: number;
}

/** Texto dentro do mundo: letreiro de posto, cartaz, faixa, etiqueta de bomba. Canvas → textura. */
export const TextPanel: React.FC<TextPanelProps> = ({ text, position, rotationY = 0, size, bg = "#F4EFE6", fg = "#0D1117", border, glow = false, font = "heading", rotationX = 0 }) => {
  const clear = bg === "transparent";
  const tex = useMemo(() => {
    const pxPerM = 256;
    const w = Math.round(size[0] * pxPerM);
    const h = Math.round(size[1] * pxPerM);
    const c = document.createElement("canvas");
    c.width = w;
    c.height = h;
    const ctx = c.getContext("2d")!;
    if (!clear) {
      ctx.fillStyle = bg;
      ctx.fillRect(0, 0, w, h);
    }
    if (border) {
      ctx.strokeStyle = border;
      ctx.lineWidth = Math.max(6, h * 0.06);
      ctx.strokeRect(ctx.lineWidth / 2, ctx.lineWidth / 2, w - ctx.lineWidth, h - ctx.lineWidth);
    }
    const lines = text.split("\n");
    let fs = (h / lines.length) * 0.62;
    const family = font === "mono" ? fonts.mono : fonts.heading;
    ctx.font = `700 ${fs}px ${family}`;
    const widest = Math.max(...lines.map((l) => ctx.measureText(l).width));
    if (widest > w * 0.88) fs *= (w * 0.88) / widest;
    ctx.font = `700 ${fs}px ${family}`;
    ctx.fillStyle = fg;
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    lines.forEach((l, i) => ctx.fillText(l, w / 2, h / 2 + (i - (lines.length - 1) / 2) * fs * 1.08));
    const t = new CanvasTexture(c);
    t.colorSpace = SRGBColorSpace;
    t.anisotropy = 8;
    return t;
  }, [text, size, bg, fg, border, font]);
  return (
    <mesh position={position} rotation={[rotationX, rotationY, 0, "YXZ"]} castShadow={!clear}>
      <planeGeometry args={size} />
      {glow ? (
        <meshBasicMaterial map={tex} toneMapped={false} transparent={clear} depthWrite={!clear} />
      ) : (
        <meshStandardMaterial map={tex} roughness={0.7} transparent={clear} depthWrite={!clear} />
      )}
    </mesh>
  );
};
