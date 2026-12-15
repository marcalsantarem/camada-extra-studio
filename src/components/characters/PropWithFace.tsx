import { useLayoutEffect, useMemo } from "react";
import { CanvasTexture, SRGBColorSpace } from "three";
import type { PropItem } from "../../schema/storyboard.types";
import { resolveColor } from "../../lib/color";
import { clamp01, easings, lerp3 } from "../../lib/time";
import { activeAt, drawFace, FACES, isBlinking } from "./stickBeanDraw";

type FaceProp = Extract<PropItem, { type: "face_prop" }>;

const FACE_PX = 256;

/** Objeto inanimado com rosto expressivo (gag das referências: saco de pólvora suando, etc.). */
export const PropWithFace: React.FC<{ spec: FaceProp; ms: number }> = ({ spec, ms }) => {
  const canvas = useMemo(() => {
    const c = document.createElement("canvas");
    c.width = FACE_PX;
    c.height = FACE_PX;
    return c;
  }, []);
  const texture = useMemo(() => {
    const t = new CanvasTexture(canvas);
    t.colorSpace = SRGBColorSpace;
    return t;
  }, [canvas]);
  const expr = activeAt(spec.expressions, ms).expression;

  useLayoutEffect(() => {
    const ctx = canvas.getContext("2d")!;
    ctx.clearRect(0, 0, FACE_PX, FACE_PX);
    drawFace(ctx, FACES[expr], FACE_PX / 2, FACE_PX / 2, FACE_PX * 0.42, isBlinking(ms, spec.id.length));
    texture.needsUpdate = true;
  });

  let pos = spec.position;
  if (spec.moveTo && spec.moveFromMs !== undefined && spec.moveToMs !== undefined) {
    const t = easings.inOut(clamp01((ms - spec.moveFromMs) / Math.max(1, spec.moveToMs - spec.moveFromMs)));
    pos = lerp3(spec.position, spec.moveTo, t);
  }
  const color = resolveColor(spec.color);
  const wobble = Math.sin(ms / 180) * 0.03;

  // Dimensões base (antes de scale) e onde o rosto fica
  const body = (() => {
    switch (spec.kind) {
      case "barrel":
        return { el: <cylinderGeometry args={[0.55, 0.55, 1.3, 24]} />, y: 0.65, face: [0, 0.7, 0.56] as const, faceSize: 0.8 };
      case "balloon":
        return { el: <sphereGeometry args={[0.8, 32, 24]} />, y: 0.9, face: [0, 0.95, 0.8] as const, faceSize: 0.9 };
      case "rock":
        return { el: <dodecahedronGeometry args={[0.7, 0]} />, y: 0.5, face: [0, 0.55, 0.62] as const, faceSize: 0.75 };
      case "airplane":
        return { el: <boxGeometry args={[2.6, 0.35, 0.35]} />, y: 0.6, face: [1.31, 0.6, 0] as const, faceSize: 0.45 };
      default:
        return { el: <boxGeometry args={[1.1, 1.1, 1.1]} />, y: 0.55, face: [0, 0.6, 0.56] as const, faceSize: 0.85 };
    }
  })();

  return (
    <group position={pos} rotation={[0, spec.rotationY, wobble]} scale={spec.scale}>
      <mesh position={[0, body.y, 0]} castShadow>
        {body.el}
        <meshToonMaterial color={color} />
      </mesh>
      {spec.kind === "airplane" && (
        <mesh position={[0.2, 0.8, 0]}>
          <boxGeometry args={[0.5, 0.06, 3.2]} />
          <meshToonMaterial color={color} />
        </mesh>
      )}
      <mesh position={body.face as unknown as [number, number, number]} rotation={[0, spec.kind === "airplane" ? Math.PI / 2 : 0, 0]}>
        <planeGeometry args={[body.faceSize, body.faceSize]} />
        <meshBasicMaterial map={texture} transparent alphaTest={0.05} toneMapped={false} />
      </mesh>
    </group>
  );
};
