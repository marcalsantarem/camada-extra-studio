import { useEffect, useMemo, useState } from "react";
import { continueRender, delayRender, Img, staticFile } from "remotion";
import { CanvasTexture, SRGBColorSpace } from "three";
import type { Action, Character, Expression, HostExpression, HostMovement, HostOverlaySpec, HostVariant } from "../../schema/storyboard.types";
import { clamp01, easings, lerp, lerp3 } from "../../lib/time";
import { activeAt } from "./stickBeanDraw";

const ACTION_TO_MOVEMENT: Record<Action, HostMovement> = {
  idle: "parado",
  walk: "andando",
  run: "correndo",
  point: "apontando",
  hold: "segurando",
  panic: "em_panico",
  fall: "caindo",
  wave: "apontando",
  cheer: "pulando",
};

const EXPR_TO_HOST_EXPR: Record<Expression, HostExpression> = {
  neutro: "neutro",
  curioso: "curioso",
  sorrindo: "curioso",
  pensativo: "curioso",
  chocado: "chocado",
  gritando: "chocado",
  furioso: "furioso",
  desconfiado: "desconfiado",
  olhar_fixo: "desconfiado",
  suando_frio: "suando_frio",
  triste: "suando_frio",
};

export const hostMovementSpritePath = (variant: HostVariant, movement: HostMovement) =>
  `assets/characters/sprites/${variant}/${movement}.png`;

export const hostExpressionSpritePath = (variant: HostVariant, expression: HostExpression) =>
  `assets/characters/sprites/${variant}/expr_${expression}.png`;

// Cache de imagens carregadas para reutilização entre frames sem flicker
const imgCache = new Map<string, HTMLImageElement>();

function useLoadedImage(relPath: string): HTMLImageElement | null {
  const src = staticFile(relPath);
  const [img, setImg] = useState<HTMLImageElement | null>(() => imgCache.get(src) ?? null);
  useEffect(() => {
    const cached = imgCache.get(src);
    if (cached && cached.complete && cached.naturalWidth > 0) {
      setImg(cached);
      return;
    }
    const handle = delayRender(`sprite ${relPath}`);
    const el = new Image();
    el.crossOrigin = "anonymous";
    el.onload = () => {
      imgCache.set(src, el);
      setImg(el);
      continueRender(handle);
    };
    el.onerror = () => {
      continueRender(handle);
    };
    el.src = src;
  }, [src, relPath]);
  return img;
}

/**
 * Explicador oficial do Camada Extra no espaço 3D (sprites PNG transparentes de assets/characters/sprites/).
 * Mantém pés assentados em y=0, billboard no eixo Y, sombra de contato e micro-movimento sutil.
 */
export const HostCharacter3D: React.FC<{
  spec: Character;
  defaultVariant: HostVariant;
  ms: number;
  sceneStartMs: number;
  sceneEndMs: number;
  cameraPosition: [number, number, number];
}> = ({ spec, defaultVariant, ms, sceneStartMs, sceneEndMs, cameraPosition }) => {
  const variant: HostVariant = spec.hostVariant ?? defaultVariant;
  const expr = activeAt(spec.expressions, ms);
  const hostExpr: HostExpression = EXPR_TO_HOST_EXPR[expr.expression];

  let movement: HostMovement;
  if (spec.movements && spec.movements.length > 0) {
    movement = activeAt(spec.movements, ms).movement;
  } else {
    const act = activeAt(spec.actions, ms);
    movement = ACTION_TO_MOVEMENT[act.action];
  }

  const relPath = spec.closeUpExpression
    ? hostExpressionSpritePath(variant, hostExpr)
    : hostMovementSpritePath(variant, movement);

  const img = useLoadedImage(relPath);

  const texture = useMemo(() => {
    if (!img) return null;
    const c = document.createElement("canvas");
    c.width = img.naturalWidth || 512;
    c.height = img.naturalHeight || 640;
    const ctx = c.getContext("2d")!;
    ctx.clearRect(0, 0, c.width, c.height);
    ctx.drawImage(img, 0, 0);
    const t = new CanvasTexture(c);
    t.colorSpace = SRGBColorSpace;
    t.anisotropy = 4;
    t.needsUpdate = true;
    return t;
  }, [img]);

  const k = spec.moveTo ? clamp01((ms - sceneStartMs) / Math.max(1, sceneEndMs - sceneStartMs)) : 0;
  const pos = spec.moveTo ? lerp3(spec.position, spec.moveTo, k) : spec.position;
  const yaw = Math.atan2(cameraPosition[0] - pos[0], cameraPosition[2] - pos[2]);

  // Micro-bobbing sutil conforme o movimento (mantém vida no hold sem exagerar)
  const tSec = ms / 1000;
  const bob =
    movement === "correndo"
      ? Math.abs(Math.sin(tSec * 14)) * 0.08
      : movement === "andando"
        ? Math.abs(Math.sin(tSec * 8)) * 0.045
        : movement === "pulando"
          ? Math.abs(Math.sin(tSec * 6)) * 0.14
          : movement === "em_panico"
            ? Math.sin(tSec * 24) * 0.025
            : Math.sin(tSec * 3.2) * 0.015;

  const s = spec.scale;
  const planeH = spec.closeUpExpression ? 1.75 : 2.15;
  const planeW = spec.closeUpExpression ? 1.75 : (2.15 * 512) / 640;
  // Nos PNGs 512x640, os pés ficam em y=616 (24px acima da borda inferior = 3.75% da altura)
  const feetOffset = spec.closeUpExpression ? 0 : planeH * (24 / 640);
  const flipX = spec.facing === "left" ? -1 : 1;
  const shadowScale = 1 - Math.min(0.42, bob * 2.2);

  return (
    <group position={pos}>
      {/* sombra de contato no chão */}
      {!spec.closeUpExpression && (
        <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.012, 0]} scale={[shadowScale * s, shadowScale * s, 1]} renderOrder={1}>
          <circleGeometry args={[0.46, 32]} />
          <meshBasicMaterial color="#0D1117" transparent opacity={0.34} depthWrite={false} toneMapped={false} />
        </mesh>
      )}
      {texture && (
        <mesh
          rotation={[0, yaw, 0]}
          position={[0, (planeH / 2 - feetOffset + bob) * s, 0]}
          scale={[flipX * s, s, s]}
        >
          <planeGeometry args={[planeW, planeH]} />
          <meshBasicMaterial map={texture} transparent alphaTest={0.04} toneMapped={false} />
        </mesh>
      )}
    </group>
  );
};

/**
 * Explicador oficial em modo Picture-in-Scene (overlay 2D no canto seguro de B-rolls históricos).
 */
export const HostOverlay2D: React.FC<{
  spec: HostOverlaySpec;
  sceneStartMs: number;
  ms: number;
  safeLeft: number;
  height: number;
}> = ({ spec, sceneStartMs, ms, safeLeft, height }) => {
  const movement: HostMovement =
    spec.movements && spec.movements.length > 0 ? activeAt(spec.movements, ms).movement : spec.movement;
  const expression: HostExpression =
    spec.expressions && spec.expressions.length > 0
      ? activeAt(spec.expressions, ms).expression
      : (spec.expression ?? "curioso");

  const relPath =
    spec.display === "expression"
      ? hostExpressionSpritePath(spec.hostVariant, expression)
      : hostMovementSpritePath(spec.hostVariant, movement);

  // Entrada pop-slide suave
  const tIn = clamp01((ms - sceneStartMs - 140) / 280);
  const slideY = lerp(220, 0, easings.out(tIn));
  const breathe = Math.sin((ms / 1000) * 3.4) * 5;
  const hPx = Math.round((spec.display === "expression" ? 320 : 440) * spec.scale);
  const wPx = Math.round(spec.display === "expression" ? hPx : (hPx * 512) / 640);
  const bottom = spec.corner === "bottom-left" ? height * 0.67 : height * 0.37;

  return (
    <div
      style={{
        position: "absolute",
        left: safeLeft - 24,
        top: bottom - hPx,
        width: wPx,
        height: hPx,
        transform: `translateY(${slideY + breathe}px)`,
        opacity: Math.min(1, tIn * 2),
        filter: "drop-shadow(0 14px 18px rgba(13,17,23,0.55))",
        pointerEvents: "none",
      }}
    >
      <Img src={staticFile(relPath)} style={{ width: "100%", height: "100%", objectFit: "contain" }} />
    </div>
  );
};
