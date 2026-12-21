import type { CSSProperties } from "react";
import { AbsoluteFill, random, useCurrentFrame, useVideoConfig } from "remotion";
import { colors, fonts } from "../../theme/tokens";
import { clamp01, easings } from "../../lib/time";
import { uiScale } from "../../theme/uiScale";

/** Duração (frames) de cada transição, centrada no corte. */
export const transitionFrames = {
  layer_wipe: 12,
  whip: 8,
  rewind: 22,
  zoom: 10,
  flash: 6,
} as const;
export type TransitionKind = keyof typeof transitionFrames;

/**
 * Estilo aplicado ao CONTEÚDO de uma cena nas bordas (entrada/saída), para transições
 * que mexem na própria imagem (zoom, rewind). `fIn` = frames desde o início da cena,
 * `fOut` = frames até o fim da cena.
 */
export function sceneEdgeStyle(
  inKind: string | undefined,
  outKind: string | undefined,
  fIn: number,
  fOut: number,
): CSSProperties | undefined {
  const parts: { scale: number; blur: number; skew: number; x: number; hue: number; sat: number }[] = [];
  const add = (kind: string | undefined, f: number, entering: boolean) => {
    if (!kind) return;
    if (kind === "zoom") {
      const n = transitionFrames.zoom / 2;
      if (f >= n) return;
      const k = 1 - f / n; // 1 no corte → 0
      const e = easings.out(k);
      parts.push({ scale: 1 + (entering ? 0.45 : 0.6) * e, blur: 14 * e, skew: 0, x: 0, hue: 0, sat: 1 });
    } else if (kind === "rewind") {
      const n = transitionFrames.rewind / 2;
      if (f >= n) return;
      const k = 1 - f / n;
      const j = random(`rw-${entering}-${Math.round(f)}`) - 0.5;
      parts.push({ scale: 1 + 0.04 * k, blur: 1.5 * k, skew: 6 * k * j, x: 60 * k * j, hue: -25 * k, sat: 1 - 0.55 * k });
    }
  };
  add(inKind, fIn, true);
  add(outKind, fOut, false);
  if (!parts.length) return undefined;
  const p = parts[0];
  return {
    transform: `translateX(${p.x}px) scale(${p.scale}) skewX(${p.skew}deg)`,
    filter: `blur(${p.blur}px) hue-rotate(${p.hue}deg) saturate(${p.sat})`,
  };
}

/** Wrapper da cena: lê o frame local e aplica sceneEdgeStyle. */
export const SceneEdge: React.FC<{
  inKind?: string;
  outKind?: string;
  durationInFrames: number;
  children: React.ReactNode;
}> = ({ inKind, outKind, durationInFrames, children }) => {
  const frame = useCurrentFrame();
  const style = sceneEdgeStyle(inKind, outKind, frame, durationInFrames - 1 - frame);
  if (!style) return <AbsoluteFill>{children}</AbsoluteFill>;
  return <AbsoluteFill style={{ ...style, transformOrigin: "50% 45%" }}>{children}</AbsoluteFill>;
};

/**
 * Rewind VHS: linhas de varredura, faixa de tracking, ruído, flash branco no corte e OSD "◀◀".
 * Fica por cima das duas cenas (centrado no corte).
 */
export const RewindTransition: React.FC<{ durationInFrames: number; label?: string }> = ({ durationInFrames, label }) => {
  const frame = useCurrentFrame();
  const { width, height } = useVideoConfig();
  const sx = uiScale(width, height);
  const t = clamp01(frame / durationInFrames);
  const peak = Math.sin(t * Math.PI);
  const mid = Math.abs(t - 0.5) < 0.5 / durationInFrames + 0.02;
  const bands = Array.from({ length: 5 }, (_, i) => {
    const r = random(`band-${i}-${frame}`);
    return { y: r * height, h: (20 + 90 * random(`bh-${i}-${frame}`)) * sx, dx: (random(`bx-${i}-${frame}`) - 0.5) * 80 * sx };
  });
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      {/* scanlines */}
      <AbsoluteFill
        style={{
          opacity: 0.55 * peak,
          background: `repeating-linear-gradient(0deg, rgba(0,0,0,0.35) 0px, rgba(0,0,0,0.35) ${2 * sx}px, rgba(0,0,0,0) ${2 * sx}px, rgba(0,0,0,0) ${5 * sx}px)`,
        }}
      />
      {/* faixas de tracking */}
      {bands.map((b, i) => (
        <div
          key={i}
          style={{
            position: "absolute",
            left: b.dx,
            top: b.y,
            width: width,
            height: b.h,
            opacity: 0.6 * peak,
            background:
              i % 2
                ? "linear-gradient(90deg, rgba(255,255,255,0.0), rgba(255,255,255,0.55), rgba(255,255,255,0.1))"
                : "linear-gradient(90deg, rgba(6,182,212,0.25), rgba(239,68,68,0.35), rgba(255,255,255,0.0))",
            mixBlendMode: "screen",
          }}
        />
      ))}
      {/* barra de tracking grande descendo */}
      <div
        style={{
          position: "absolute",
          left: 0,
          top: ((frame * 140) % (height + 300)) - 300 * sx,
          width,
          height: 160 * sx,
          opacity: 0.5 * peak,
          background: "linear-gradient(180deg, rgba(255,255,255,0), rgba(220,220,220,0.6) 45%, rgba(40,40,40,0.5) 55%, rgba(255,255,255,0))",
          filter: `blur(${3 * sx}px)`,
        }}
      />
      {/* flash no corte */}
      <AbsoluteFill style={{ background: colors.surface, opacity: mid ? 0.55 : 0 }} />
      {/* OSD */}
      <div
        style={{
          position: "absolute",
          left: 90 * sx,
          top: 300 * sx,
          fontFamily: fonts.mono,
          fontWeight: 600,
          fontSize: 64 * sx,
          color: "#FFFFFF",
          opacity: peak > 0.15 ? 1 : 0,
          textShadow: `${4 * sx}px 0 rgba(239,68,68,0.9), -${4 * sx}px 0 rgba(6,182,212,0.9), 0 0 ${10 * sx}px rgba(0,0,0,0.6)`,
          letterSpacing: 2 * sx,
        }}
      >
        ◀◀ {label ?? "REW"}
      </div>
    </AbsoluteFill>
  );
};

/** Zoom: raios de velocidade radiais + flash curto, combinado com o zoom do conteúdo (SceneEdge). */
export const ZoomTransition: React.FC<{ durationInFrames: number }> = ({ durationInFrames }) => {
  const frame = useCurrentFrame();
  const t = clamp01(frame / durationInFrames);
  const peak = Math.sin(t * Math.PI);
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <AbsoluteFill
        style={{
          opacity: 0.7 * peak,
          background:
            "repeating-conic-gradient(from 0deg at 50% 45%, rgba(244,239,230,0) 0deg, rgba(244,239,230,0) 5deg, rgba(244,239,230,0.55) 6deg, rgba(244,239,230,0) 8deg)",
          maskImage: "radial-gradient(circle at 50% 45%, transparent 22%, black 60%)",
          WebkitMaskImage: "radial-gradient(circle at 50% 45%, transparent 22%, black 60%)",
        }}
      />
      <AbsoluteFill style={{ background: colors.surface, opacity: 0.35 * Math.pow(peak, 3) }} />
    </AbsoluteFill>
  );
};

/** Flash branco curto (corte seco "fotográfico"). */
export const FlashTransition: React.FC<{ durationInFrames: number }> = ({ durationInFrames }) => {
  const frame = useCurrentFrame();
  const t = clamp01(frame / durationInFrames);
  return <AbsoluteFill style={{ pointerEvents: "none", background: "#FFFFFF", opacity: 0.9 * Math.pow(Math.sin(t * Math.PI), 2) }} />;
};
