import { useEffect, useState } from "react";
import { AbsoluteFill, continueRender, delayRender, Img, OffthreadVideo, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import type { ArchivalSceneSpec } from "../../schema/storyboard.types";
import { colors, fonts } from "../../theme/tokens";
import { getSafeZone } from "../../theme/safeZones";
import { clamp01, easings, framesToMs, lerp } from "../../lib/time";
import { activeAt } from "../characters/stickBeanDraw";
import { HostOverlay2D } from "../characters/HostSprite";
import { StickBean2D } from "../characters/StickBean2D";
import { resolveColor } from "../../lib/color";
import { sourceLine } from "../../lib/sourceSite";

const useImageSize = (src: string) => {
  const [size, setSize] = useState<{ w: number; h: number } | null>(null);
  const [handle] = useState(() => delayRender(`carregando ${src}`));
  useEffect(() => {
    const img = new Image();
    img.onload = () => {
      setSize({ w: img.naturalWidth, h: img.naturalHeight });
      continueRender(handle);
    };
    img.onerror = () => {
      setSize({ w: 4, h: 3 });
      continueRender(handle);
    };
    img.src = src;
  }, [src, handle]);
  return size;
};

/** Grão de filme animado (SVG turbulence, semente muda por frame). */
const Grain: React.FC<{ amount: number; frame: number }> = ({ amount, frame }) => (
  <AbsoluteFill style={{ opacity: amount * 0.55, mixBlendMode: "overlay", pointerEvents: "none" }}>
    <svg width="100%" height="100%">
      <filter id={`grain-${frame}`}>
        <feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves={2} seed={frame % 97} stitchTiles="stitch" />
        <feColorMatrix type="saturate" values="0" />
      </filter>
      <rect width="100%" height="100%" filter={`url(#grain-${frame})`} />
    </svg>
  </AbsoluteFill>
);

/**
 * B-roll histórico real com tratamento unificado do canal:
 * foto como "cópia de arquivo" com Ken Burns, fundo desfocado, vinheta, grão,
 * destaque animado (#EF4444/#F59E0B) sincronizado (box, marker, spotlight, lens, circle),
 * rótulo técnico e crédito, e explicador oficial no canto (`hostOverlay` ou `hybrid_pip`).
 */
export const ArchivalBRollScene: React.FC<{
  scene: ArchivalSceneSpec;
  /** intervalos em que o explicador sai de cena para dar lugar a um gráfico (resolveLayout) */
  hostHide?: { startMs: number; endMs: number }[];
  /** intervalos em que rótulo + crédito saem para dar lugar a um gráfico no topo */
  labelHide?: { startMs: number; endMs: number }[];
}> = ({ scene, hostHide = [], labelHide = [] }) => {
  const frame = useCurrentFrame();
  const { width, height, fps } = useVideoConfig();
  const ms = scene.startMs + framesToMs(frame, fps);
  // explicador sai deslizando para a esquerda quando um gráfico precisa do canto dele (e volta depois)
  const hideK = hostHide.reduce((k, h) => {
    const inK = clamp01((ms - (h.startMs - 120)) / 260);
    const outK = clamp01((ms - h.endMs) / 260);
    return Math.max(k, easings.inOut(inK) * (1 - easings.inOut(outK)));
  }, 0);
  const labelK = labelHide.reduce((k, h) => Math.max(k, clamp01((ms - (h.startMs - 200)) / 200) * (1 - clamp01((ms - h.endMs) / 250))), 0);
  const src = scene.image.startsWith("http") ? scene.image : staticFile(scene.image);
  const size = useImageSize(src);
  const safe = getSafeZone(width, height);

  const dur = scene.endMs - scene.startMs;
  const p = easings.inOut(clamp01((ms - scene.startMs) / dur));
  const kb = {
    x: lerp(scene.kenBurns.from.x, scene.kenBurns.to.x, p),
    y: lerp(scene.kenBurns.from.y, scene.kenBurns.to.y, p),
    s: lerp(scene.kenBurns.from.scale, scene.kenBurns.to.scale, p),
  };

  // Cartão da foto: cabe na largura útil com borda de papel
  const aspect = size ? size.w / size.h : 4 / 3;
  // paisagem: a foto ocupa mais da altura (a legenda fica no rodapé)
  const cardW = Math.min(width - 80, height * (width > height ? 0.7 : 0.62) * aspect);
  const cardH = cardW / aspect;
  const cx = width / 2;
  const cy = height * 0.45;
  const rot = lerp(-1.2, 0.6, p);
  const transform = `translate(${cx}px, ${cy}px) rotate(${rot}deg) scale(${kb.s}) translate(${-kb.x * cardW}px, ${-kb.y * cardH}px)`;

  // Linha "Fonte: site" logo abaixo da parte visível da foto, discreta, sem invadir a faixa da legenda
  const src_ = sourceLine(scene.credit);
  const border = 18 * kb.s;
  const visRight = Math.min(cx + kb.s * (1 - kb.x) * cardW + border, width - safe.right);
  const visBottom = cy + kb.s * (1 - kb.y) * cardH + border;
  const capTop = safe.captionCenterY - height * 0.042 - 10; // topo da faixa padrão da legenda
  const lineH = 34;
  // com autor/licença a linha pode quebrar em 2 (alinhada à direita, sem chegar no explicador do canto esquerdo)
  const srcMaxW = Math.min(width * 0.5, visRight - safe.left);
  const lines = Math.ceil((src_.length * 14) / srcMaxW);
  const below = visBottom + 10 + lineH * lines <= capTop;
  const srcBottom = below ? visBottom + 10 + lineH * lines : Math.min(visBottom - border, capTop) - 10;

  // Entrada: "flash" de câmera nos 4 primeiros frames
  const flash = 1 - clamp01(frame / 4);
  const hasActiveLens = scene.highlights.some((h) => h.style === "lens" && ms >= h.atMs);

  return (
    <AbsoluteFill style={{ backgroundColor: colors.background, overflow: "hidden" }}>
      {/* fundo: mesma foto, desfocada e escura */}
      <AbsoluteFill style={{ filter: "blur(38px) brightness(0.38) saturate(0.6)", transform: `scale(${1.25 + p * 0.05})` }}>
        <Img src={src} style={{ width: "100%", height: "100%", objectFit: "cover" }} />
      </AbsoluteFill>

      {/* cartão da foto + destaques no mesmo espaço de coordenadas */}
      <div style={{ position: "absolute", left: 0, top: 0, width: cardW, height: cardH, transform, transformOrigin: "0 0" }}>
        <div
          style={{
            position: "absolute",
            inset: -18,
            background: colors.surface,
            borderRadius: 6,
            boxShadow: "0 40px 80px rgba(0,0,0,0.6)",
          }}
        />
        {scene.video ? (
          <OffthreadVideo
            src={scene.video.src.startsWith("http") ? scene.video.src : staticFile(scene.video.src)}
            muted
            trimBefore={Math.round(scene.video.fromSec * fps)}
            playbackRate={scene.video.playbackRate}
            style={{
              position: "absolute",
              inset: 0,
              width: cardW,
              height: cardH,
              objectFit: "cover",
              filter: hasActiveLens ? "sepia(0.18) contrast(1.04) blur(3.5px) brightness(0.75)" : "sepia(0.18) contrast(1.06)",
            }}
          />
        ) : (
          <Img
            src={src}
            style={{
              position: "absolute",
              inset: 0,
              width: cardW,
              height: cardH,
              objectFit: "cover",
              filter: hasActiveLens ? "sepia(0.18) contrast(1.04) blur(3.5px) brightness(0.75)" : "sepia(0.18) contrast(1.06)",
            }}
          />
        )}
        {scene.highlights.map((h, i) => {
          const t = clamp01((ms - h.atMs) / 450);
          if (t <= 0) return null;
          const [x, y, w, hh] = h.rect;
          const c = resolveColor(h.color);
          const e = easings.out(t);
          const common: React.CSSProperties = { position: "absolute", left: x * cardW, top: y * cardH, height: hh * cardH };
          return (
            <div key={i}>
              {h.style === "marker" && (
                <div style={{ ...common, width: w * cardW * e, background: c, opacity: 0.45, mixBlendMode: "multiply", borderRadius: 4 }} />
              )}
              {h.style === "box" && (
                <svg style={{ ...common, width: w * cardW, overflow: "visible" }}>
                  <rect
                    x={0}
                    y={0}
                    width={w * cardW}
                    height={hh * cardH}
                    fill="none"
                    stroke={c}
                    strokeWidth={10 / kb.s}
                    rx={8}
                    pathLength={1}
                    strokeDasharray={1}
                    strokeDashoffset={1 - e}
                  />
                </svg>
              )}
              {h.style === "circle" && (
                <svg style={{ ...common, width: w * cardW, overflow: "visible" }}>
                  <ellipse
                    cx={(w * cardW) / 2}
                    cy={(hh * cardH) / 2}
                    rx={(w * cardW) / 2}
                    ry={(hh * cardH) / 2}
                    fill="none"
                    stroke={c}
                    strokeWidth={11 / kb.s}
                    strokeLinecap="round"
                    pathLength={1}
                    strokeDasharray={1}
                    strokeDashoffset={1 - e}
                  />
                </svg>
              )}
              {h.style === "lens" && (
                <div
                  style={{
                    ...common,
                    width: w * cardW,
                    overflow: "hidden",
                    borderRadius: 12 / kb.s,
                    transform: `scale(${1 + 0.12 * e})`,
                    transformOrigin: "50% 50%",
                    border: `${6 / kb.s}px solid ${c}`,
                    boxShadow: `0 0 0 ${3 / kb.s}px ${colors.ink}, 0 ${14 / kb.s}px ${32 / kb.s}px rgba(0,0,0,0.65), inset 0 ${3 / kb.s}px 0 rgba(255,255,255,0.45)`,
                    opacity: e,
                  }}
                >
                  <Img
                    src={src}
                    style={{
                      position: "absolute",
                      left: -x * cardW,
                      top: -y * cardH,
                      width: cardW,
                      height: cardH,
                      objectFit: "cover",
                      filter: "sepia(0.12) contrast(1.12)",
                    }}
                  />
                </div>
              )}
              {h.style === "spotlight" && (
                <div
                  style={{
                    ...common,
                    width: w * cardW,
                    boxShadow: `0 0 0 4000px rgba(13,17,23,${0.62 * e})`,
                    outline: `${6 / kb.s}px solid ${c}`,
                    borderRadius: 6,
                  }}
                />
              )}
              {h.label && (
                <div
                  style={{
                    position: "absolute",
                    // alinhado à direita do destaque: o PiP fica sempre no canto inferior esquerdo
                    left: (x + w) * cardW,
                    top: (y + hh) * cardH + 10 / kb.s,
                    transform: `scale(${1 / kb.s}) translateX(-100%)`,
                    transformOrigin: "0 0",
                    background: c,
                    color: colors.background,
                    fontFamily: fonts.mono,
                    fontWeight: 600,
                    fontSize: 30,
                    padding: "6px 12px",
                    opacity: e,
                    whiteSpace: "nowrap",
                  }}
                >
                  {h.label}
                </div>
              )}
            </div>
          );
        })}
      </div>

      {/* vinheta + grão */}
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 45%, rgba(0,0,0,0) 45%, rgba(13,17,23,0.78) 100%)" }} />
      <Grain amount={scene.grain} frame={frame} />

      {/* rótulo técnico (dentro da safe zone, abaixo do selo editorial) */}
      <div style={{ position: "absolute", left: safe.left, top: safe.top + 84, display: "flex", flexDirection: "column", gap: 10, maxWidth: safe.rect.width, opacity: 1 - labelK }}>
        <div
          style={{
            alignSelf: "flex-start",
            fontFamily: fonts.mono,
            fontWeight: 600,
            fontSize: 40,
            color: colors.background,
            background: colors.accent,
            padding: "6px 16px",
            letterSpacing: 2,
          }}
        >
          {scene.label}
        </div>
      </div>

      {/* fonte da imagem: só o site principal (com autor/licença quando a licença exige atribuição) */}
      <div
        style={{
          position: "absolute",
          bottom: height - srcBottom,
          right: width - visRight + (below ? 0 : 14),
          maxWidth: srcMaxW,
          textAlign: "right",
          fontFamily: fonts.mono,
          fontSize: 23,
          lineHeight: `${lineH - 8}px`,
          color: "rgba(244,239,230,0.72)",
          background: below ? "transparent" : "rgba(13,17,23,0.55)",
          padding: below ? 0 : "3px 9px",
          borderRadius: 4,
          textShadow: "0 1px 3px rgba(0,0,0,0.85)",
          letterSpacing: 0.3,
        }}
      >
        {src_}
      </div>

      <div style={{ position: "absolute", inset: 0, transform: `translateX(${-hideK * (width * 0.5)}px)`, opacity: 1 - hideK }}>
        {scene.hostOverlay ? (
          <HostOverlay2D spec={scene.hostOverlay} sceneStartMs={scene.startMs} ms={ms} safeLeft={safe.left} height={height} />
        ) : (
          scene.sceneType === "hybrid_pip" && <PipCharacter scene={scene} ms={ms} safeLeft={safe.left} height={height} />
        )}
      </div>

      {flash > 0 && <AbsoluteFill style={{ background: "#FFFFFF", opacity: flash * 0.7 }} />}
    </AbsoluteFill>
  );
};

const PipCharacter: React.FC<{ scene: Extract<ArchivalSceneSpec, { sceneType: "hybrid_pip" }>; ms: number; safeLeft: number; height: number }> = ({
  scene,
  ms,
  safeLeft,
  height,
}) => {
  const expr = activeAt(scene.pip.expressions, ms);
  const act = activeAt(scene.pip.actions, ms);
  // entra pelo canto com "pop"
  const t = clamp01((ms - scene.startMs - 150) / 300);
  const y = lerp(260, 0, easings.out(t));
  const pipH = 430;
  const bottom = scene.pip.corner === "bottom-left" ? height * 0.66 : height * 0.36;
  return (
    <div style={{ position: "absolute", left: safeLeft - 30, top: bottom - pipH, transform: `translateY(${y}px)` }}>
      <StickBean2D
        expression={expr.expression}
        action={act.action}
        actionSinceMs={ms - act.atMs}
        ms={ms}
        bodyColor={resolveColor(scene.pip.bodyColor)}
        accessories={scene.pip.accessories}
        facing={1}
        height={pipH}
      />
    </div>
  );
};
