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
      case "paper":
        // resma: o corpo é desenhado em folhas (abaixo); rosto na lateral da pilha
        return { el: null, y: 0, face: [0, 0.42, 0.42] as const, faceSize: 0.62 };
      case "ac_unit":
        return { el: null, y: 0, face: [0, 0.02, 0.2] as const, faceSize: 0.42 };
      // caneta injetora em pé (corpo, tampa, visor e dosador); rosto no corpo
      case "pen":
        return { el: null, y: 0, face: [0, 1.3, 0.3] as const, faceSize: 0.5 };
      // órgãos para explicar o corpo humano (rosto na frente)
      case "brain":
        return { el: null, y: 0, face: [0, 0.62, 0.72] as const, faceSize: 0.72 };
      case "stomach":
        return { el: null, y: 0, face: [0.05, 0.5, 0.36] as const, faceSize: 0.5 };
      case "pancreas":
        return { el: null, y: 0, face: [-0.55, 0.5, 0.42] as const, faceSize: 0.55 };
      default:
        return { el: <boxGeometry args={[1.1, 1.1, 1.1]} />, y: 0.55, face: [0, 0.6, 0.56] as const, faceSize: 0.85 };
    }
  })();

  return (
    <group position={pos} rotation={[0, spec.rotationY, wobble]} scale={spec.scale}>
      {body.el && (
        <mesh position={[0, body.y, 0]} castShadow>
          {body.el}
          <meshToonMaterial color={color} />
        </mesh>
      )}
      {spec.kind === "paper" &&
        Array.from({ length: 9 }, (_, i) => (
          <mesh key={i} position={[Math.sin(i * 2.3) * 0.025, 0.045 + i * 0.09, Math.cos(i * 1.7) * 0.02]} rotation={[0, Math.sin(i * 3.1) * 0.05, 0]} castShadow>
            <boxGeometry args={[1.05, 0.085, 0.8]} />
            <meshStandardMaterial color={i % 2 ? color : "#E9E2D3"} roughness={0.9} />
          </mesh>
        ))}
      {spec.kind === "ac_unit" && (
        <group>
          {/* corpo do split, aleta, grade e LED */}
          <mesh castShadow>
            <boxGeometry args={[1.5, 0.5, 0.36]} />
            <meshStandardMaterial color={color} roughness={0.35} />
          </mesh>
          <mesh position={[0, -0.2, 0.17]} rotation={[0.5, 0, 0]}>
            <boxGeometry args={[1.36, 0.05, 0.14]} />
            <meshStandardMaterial color="#C9CED6" roughness={0.4} />
          </mesh>
          {[-0.62, 0.62].map((x) => (
            <mesh key={x} position={[x, 0.02, 0.185]}>
              <planeGeometry args={[0.2, 0.3]} />
              <meshStandardMaterial color="#D9DEE5" roughness={0.5} />
            </mesh>
          ))}
          <mesh position={[0.5, -0.1, 0.19]}>
            <circleGeometry args={[0.025, 12]} />
            <meshBasicMaterial color="#22D3EE" toneMapped={false} />
          </mesh>
        </group>
      )}
      {spec.kind === "pen" && (
        <group>
          <mesh position={[0, 1.15, 0]} castShadow>
            <cylinderGeometry args={[0.28, 0.28, 1.7, 32]} />
            <meshStandardMaterial color={color} roughness={0.35} />
          </mesh>
          <mesh position={[0, 2.25, 0]} castShadow>
            <cylinderGeometry args={[0.3, 0.3, 0.5, 32]} />
            <meshStandardMaterial color="#1F2937" roughness={0.4} />
          </mesh>
          <mesh position={[0, 2.52, 0]}>
            <sphereGeometry args={[0.3, 24, 12, 0, Math.PI * 2, 0, Math.PI / 2]} />
            <meshStandardMaterial color="#1F2937" roughness={0.4} />
          </mesh>
          <mesh position={[0, 0.62, 0.255]}>
            <boxGeometry args={[0.24, 0.42, 0.06]} />
            <meshStandardMaterial color="#67E8F9" roughness={0.1} emissive="#0E7490" emissiveIntensity={0.4} />
          </mesh>
          <mesh position={[0, 0.17, 0]} castShadow>
            <cylinderGeometry args={[0.24, 0.26, 0.34, 24]} />
            <meshStandardMaterial color="#9CA3AF" roughness={0.3} metalness={0.4} />
          </mesh>
          {[0.08, 0.17, 0.26].map((y) => (
            <mesh key={y} position={[0, y, 0]}>
              <torusGeometry args={[0.255, 0.012, 6, 32]} />
              <meshStandardMaterial color="#4B5563" />
            </mesh>
          ))}
        </group>
      )}
      {spec.kind === "brain" && (
        <group position={[0, 0.65, 0]}>
          {[-0.36, 0.36].map((x) => (
            <mesh key={x} position={[x, 0, 0]} scale={[0.62, 0.72, 0.92]} castShadow>
              <icosahedronGeometry args={[0.8, 2]} />
              <meshStandardMaterial color={color} roughness={0.55} flatShading />
            </mesh>
          ))}
          {[-0.3, 0, 0.3].map((y, k) => (
            <mesh key={y} position={[0, y, 0]} rotation={[Math.PI / 2, 0, 0]} scale={[1, 1, 0.7]}>
              <torusGeometry args={[0.74 - Math.abs(y) * 0.5, 0.035, 8, 40]} />
              <meshStandardMaterial color={k === 1 ? "#B85C7A" : "#C9718E"} roughness={0.6} />
            </mesh>
          ))}
        </group>
      )}
      {spec.kind === "stomach" && (
        <group position={[0, 0.82, 0]}>
          <mesh rotation={[0, 0, Math.PI * 0.62]} castShadow>
            <torusGeometry args={[0.46, 0.34, 20, 40, Math.PI * 1.25]} />
            <meshStandardMaterial color={color} roughness={0.5} />
          </mesh>
          <mesh position={[-0.42, 0.62, 0]} rotation={[0, 0, -0.35]} castShadow>
            <cylinderGeometry args={[0.13, 0.17, 0.6, 16]} />
            <meshStandardMaterial color={color} roughness={0.5} />
          </mesh>
        </group>
      )}
      {spec.kind === "pancreas" && (
        <group position={[0, 0.5, 0]}>
          <mesh position={[0.25, 0.02, 0]} rotation={[0, 0, Math.PI / 2 + 0.12]} castShadow>
            <capsuleGeometry args={[0.24, 1.2, 8, 20]} />
            <meshStandardMaterial color={color} roughness={0.7} flatShading />
          </mesh>
          <mesh position={[-0.55, 0, 0]} scale={[1, 0.95, 0.85]} castShadow>
            <icosahedronGeometry args={[0.42, 2]} />
            <meshStandardMaterial color={color} roughness={0.7} flatShading />
          </mesh>
        </group>
      )}
      {spec.kind === "airplane" && (
        <group>
          {/* biplano: asa de cima e de baixo, montantes, rodas e hélice na cauda */}
          {[0.98, 0.3].map((wy) => (
            <mesh key={wy} position={[-0.1, wy, 0]} castShadow>
              <boxGeometry args={[0.55, 0.06, 3.2]} />
              <meshToonMaterial color={color} />
            </mesh>
          ))}
          {[-1.4, -0.5, 0.5, 1.4].map((wz) => (
            <mesh key={wz} position={[-0.1, 0.64, wz]}>
              <boxGeometry args={[0.04, 0.68, 0.04]} />
              <meshToonMaterial color="#5B4636" />
            </mesh>
          ))}
          {[-0.45, 0.45].map((wz) => (
            <mesh key={wz} position={[-0.1, 0.13, wz]} rotation={[Math.PI / 2, 0, 0]}>
              <cylinderGeometry args={[0.13, 0.13, 0.06, 16]} />
              <meshToonMaterial color="#1F2937" />
            </mesh>
          ))}
          <mesh position={[-1.33, 0.6, 0]} rotation={[0, 0, Math.PI / 2]}>
            <boxGeometry args={[0.7, 0.05, 0.1]} />
            <meshToonMaterial color="#5B4636" />
          </mesh>
        </group>
      )}
      <mesh position={body.face as unknown as [number, number, number]} rotation={[0, spec.kind === "airplane" ? Math.PI / 2 : 0, 0]}>
        <planeGeometry args={[body.faceSize, body.faceSize]} />
        <meshBasicMaterial map={texture} transparent alphaTest={0.05} toneMapped={false} />
      </mesh>
    </group>
  );
};
