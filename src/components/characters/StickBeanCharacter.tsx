import { useLayoutEffect, useMemo } from "react";
import { CanvasTexture, SRGBColorSpace } from "three";
import type { Character } from "../../schema/storyboard.types";
import { resolveColor } from "../../lib/color";
import { lerp3 } from "../../lib/time";
import { drawEmu } from "./emuDraw";
import { drawPigeon } from "./pigeonDraw";
import { drawGila } from "./gilaDraw";
import { activeAt, CANVAS_H, CANVAS_W, drawStickBean, FACES, FEET_Y, isBlinking, poseFor } from "./stickBeanDraw";

const UNIT_PX = 240;
const PLANE_H = CANVAS_H / UNIT_PX;
const PLANE_W = CANVAS_W / UNIT_PX;
const FEET_OFFSET = (CANVAS_H - FEET_Y) / UNIT_PX;

/**
 * Personagem 2D ("Stick-Bean Rig") renderizado como plano no espaço 3D real.
 * - Billboard só no eixo Y (fica em pé, sempre virado para a câmera)
 * - Sombra de contato elíptica no chão
 * - Expressão, ação e posição dirigidas por keyframes em ms absolutos
 */
export const StickBeanCharacter: React.FC<{
  spec: Character;
  /** ms absolutos do vídeo */
  ms: number;
  sceneStartMs: number;
  sceneEndMs: number;
  cameraPosition: [number, number, number];
}> = ({ spec, ms, sceneStartMs, sceneEndMs, cameraPosition }) => {
  const canvas = useMemo(() => {
    const c = document.createElement("canvas");
    c.width = CANVAS_W;
    c.height = CANVAS_H;
    return c;
  }, []);
  const texture = useMemo(() => {
    const t = new CanvasTexture(canvas);
    t.colorSpace = SRGBColorSpace;
    t.anisotropy = 4;
    return t;
  }, [canvas]);

  const expr = activeAt(spec.expressions, ms);
  const act = activeAt(spec.actions, ms);
  const pose = poseFor(act.action, ms / 1000 + spec.id.length, ms - act.atMs);
  const k = spec.moveTo ? Math.min(1, Math.max(0, (ms - sceneStartMs) / Math.max(1, sceneEndMs - sceneStartMs))) : 0;
  const pos = spec.moveTo ? lerp3(spec.position, spec.moveTo, k) : spec.position;
  const facing = spec.facing === "left" ? -1 : spec.facing === "right" ? 1 : 0;

  useLayoutEffect(() => {
    const ctx = canvas.getContext("2d")!;
    const draw = spec.species === "emu" ? drawEmu : spec.species === "pigeon" ? drawPigeon : spec.species === "gila" ? drawGila : drawStickBean;
    draw(ctx, {
      face: FACES[expr.expression],
      pose,
      bodyColor: resolveColor(spec.bodyColor),
      accessories: spec.accessories,
      outfit: spec.outfit,
      outfitColor: spec.outfitColor,
      facing: facing as -1 | 0 | 1,
      blink: isBlinking(ms, spec.id.length),
    });
    texture.needsUpdate = true;
  });

  const yaw = Math.atan2(cameraPosition[0] - pos[0], cameraPosition[2] - pos[2]);
  const s = spec.scale;
  const shadowScale = 1 - Math.min(0.4, pose.bob * 3);
  const fallen = Math.abs(pose.tilt) > 0.6;

  return (
    <group position={pos}>
      {/* sombra de contato */}
      <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.01, 0]} scale={[shadowScale * s * (fallen ? 1.8 : 1), shadowScale * s, 1]} renderOrder={1}>
        <circleGeometry args={[0.42, 32]} />
        <meshBasicMaterial color="#0D1117" transparent opacity={0.32} depthWrite={false} toneMapped={false} />
      </mesh>
      <mesh rotation={[0, yaw, 0]} position={[0, (PLANE_H / 2 - FEET_OFFSET) * s, 0]} scale={[s, s, s]}>
        <planeGeometry args={[PLANE_W, PLANE_H]} />
        <meshBasicMaterial map={texture} transparent alphaTest={0.02} toneMapped={false} />
      </mesh>
    </group>
  );
};
