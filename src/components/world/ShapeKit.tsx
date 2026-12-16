import { useMemo } from "react";
import {
  BufferGeometry,
  CatmullRomCurve3,
  CylinderGeometry,
  DoubleSide,
  ExtrudeGeometry,
  LatheGeometry,
  Path,
  Quaternion,
  Shape,
  TubeGeometry,
  Vector2,
  Vector3,
} from "three";
import { mergeGeometries } from "three/examples/jsm/utils/BufferGeometryUtils.js";
import type { PrimitivePart, ShapePart } from "../../schema/storyboard.types";
import { resolveColor } from "../../lib/color";
import { clamp01, easings } from "../../lib/time";
import { landmarkParts } from "./landmarks";

/**
 * Kit de formas: monta objetos a partir de peças paramétricas (box, cylinder, sphere, lathe,
 * extrude, lattice, tube, array). Tudo em meshToonMaterial, no mesmo traço do resto do cenário.
 * Determinístico: a geometria depende só do spec (useMemo), a animação só de `ms`.
 */

type V3 = [number, number, number];

/** Barra cilíndrica entre dois pontos (para treliças). */
function bar(a: Vector3, b: Vector3, r: number): BufferGeometry {
  const dir = new Vector3().subVectors(b, a);
  const len = dir.length();
  const g = new CylinderGeometry(r, r, len, 6, 1);
  const q = new Quaternion().setFromUnitVectors(new Vector3(0, 1, 0), dir.clone().normalize());
  g.applyQuaternion(q);
  const mid = new Vector3().addVectors(a, b).multiplyScalar(0.5);
  g.translate(mid.x, mid.y, mid.z);
  return g;
}

/** Treliça em tronco de pirâmide: 4 pernas, anéis por nível e contraventamento em X ou Z. */
function latticeGeometry(p: Extract<PrimitivePart, { kind: "lattice" }>): BufferGeometry {
  const halfAt = (t: number) => {
    const k = Math.pow(1 - t, 1 + p.curve); // curve>0: estreita rápido embaixo e devagar em cima
    return [(p.top[0] + (p.bottom[0] - p.top[0]) * k) / 2, (p.top[1] + (p.bottom[1] - p.top[1]) * k) / 2];
  };
  const corners = (lvl: number) => {
    const t = lvl / p.levels;
    const [hx, hz] = halfAt(t);
    const y = t * p.height;
    return [new Vector3(-hx, y, -hz), new Vector3(hx, y, -hz), new Vector3(hx, y, hz), new Vector3(-hx, y, hz)];
  };
  const r = p.bar / 2;
  const geos: BufferGeometry[] = [];
  for (let l = 0; l < p.levels; l++) {
    const lo = corners(l);
    const hi = corners(l + 1);
    for (let c = 0; c < 4; c++) {
      const n = (c + 1) % 4;
      geos.push(bar(lo[c], hi[c], r * 1.6)); // perna (mais grossa)
      geos.push(bar(hi[c], hi[n], r)); // anel
      if (p.braces === "x") {
        geos.push(bar(lo[c], hi[n], r * 0.8));
        geos.push(bar(lo[n], hi[c], r * 0.8));
      } else if (p.braces === "z") {
        geos.push(bar(l % 2 ? lo[c] : lo[n], l % 2 ? hi[n] : hi[c], r * 0.8));
      }
    }
  }
  const base = corners(0);
  for (let c = 0; c < 4; c++) geos.push(bar(base[c], base[(c + 1) % 4], r));
  const merged = mergeGeometries(geos, false);
  geos.forEach((g) => g.dispose());
  return merged ?? new BufferGeometry();
}

function geometryFor(p: PrimitivePart): BufferGeometry | null {
  switch (p.kind) {
    case "box":
    case "sphere":
    case "cylinder":
      return null; // geometria declarativa (JSX)
    case "lathe": {
      const g = new LatheGeometry(p.profile.map(([r, y]) => new Vector2(Math.max(0, r), y)), p.sides);
      if (p.sides === 4) g.rotateY(Math.PI / 4); // faces alinhadas aos eixos
      return g;
    }
    case "extrude": {
      const shape = new Shape(p.outline.map(([x, y]) => new Vector2(x, y)));
      p.holes.forEach((h) => shape.holes.push(new Path(h.map(([x, y]) => new Vector2(x, y)))));
      const g = new ExtrudeGeometry(shape, {
        depth: p.depth,
        bevelEnabled: p.bevel > 0,
        bevelSize: p.bevel,
        bevelThickness: p.bevel,
        bevelSegments: 2,
        curveSegments: 16,
      });
      g.translate(0, 0, -p.depth / 2);
      return g;
    }
    case "lattice":
      return latticeGeometry(p);
    case "tube": {
      const curve = new CatmullRomCurve3(p.points.map(([x, y, z]) => new Vector3(x, y, z)), p.closed);
      return new TubeGeometry(curve, Math.max(24, p.points.length * 12), p.radius, 10, p.closed);
    }
  }
}

const Primitive: React.FC<{ part: PrimitivePart; color: string; offset?: V3; rotation?: V3 }> = ({ part, color, offset, rotation }) => {
  const geo = useMemo(() => geometryFor(part), [part]);
  const col = part.color ? resolveColor(part.color) : color;
  return (
    <mesh position={offset ?? part.offset} rotation={rotation ?? part.rotation} castShadow receiveShadow>
      {geo ? <primitive object={geo} attach="geometry" /> : null}
      {part.kind === "box" && <boxGeometry args={part.size} />}
      {part.kind === "cylinder" && <cylinderGeometry args={[part.radiusTop, part.radiusBottom, part.height, part.sides]} />}
      {part.kind === "sphere" && <sphereGeometry args={[part.radius, 24, 16]} />}
      <meshToonMaterial color={col} side={part.kind === "lathe" || part.kind === "tube" ? DoubleSide : undefined} />
    </mesh>
  );
};

const Part: React.FC<{ part: ShapePart; color: string }> = ({ part, color }) => {
  if (part.kind !== "array") {
    if (part.kind === "sphere" && part.scaleY !== 1)
      return (
        <group position={part.offset} rotation={part.rotation} scale={[1, part.scaleY, 1]}>
          <Primitive part={part} color={color} offset={[0, 0, 0]} rotation={[0, 0, 0]} />
        </group>
      );
    return <Primitive part={part} color={color} />;
  }
  const col = part.color ? resolveColor(part.color) : color;
  return (
    <group position={part.offset} rotation={part.rotation}>
      {Array.from({ length: part.count }, (_, i) => {
        if (part.radial !== undefined) {
          const a = (i / part.count) * Math.PI * 2;
          return (
            <group key={i} rotation={[0, a, 0]}>
              <group position={[0, 0, part.radial]}>
                <Part part={part.of} color={col} />
              </group>
            </group>
          );
        }
        const st = part.step ?? [1, 0, 0];
        return (
          <group key={i} position={[st[0] * i, st[1] * i, st[2] * i]}>
            <Part part={part.of} color={col} />
          </group>
        );
      })}
    </group>
  );
};

export type ShapeObjectSpec = {
  id: string;
  position: V3;
  rotationY: number;
  scale: number;
  color: string;
  parts: ShapePart[];
  popInAtMs?: number;
  moveTo?: V3;
  moveFromMs?: number;
  moveToMs?: number;
  spin: number;
};

/** Objeto do kit com animação (pop-in, deslocamento e giro). */
export const ShapeObject: React.FC<{ spec: ShapeObjectSpec; ms: number }> = ({ spec, ms }) => {
  let pos: V3 = spec.position;
  if (spec.moveTo) {
    const a = spec.moveFromMs ?? 0;
    const b = spec.moveToMs ?? a + 1000;
    const t = easings.inOut(clamp01((ms - a) / Math.max(1, b - a)));
    pos = [0, 1, 2].map((k) => spec.position[k] + (spec.moveTo![k] - spec.position[k]) * t) as V3;
  }
  let s = spec.scale;
  if (spec.popInAtMs !== undefined) {
    const t = clamp01((ms - spec.popInAtMs) / 320);
    s *= easings.out(t) * (t < 1 ? 1 + Math.sin(t * Math.PI) * 0.14 : 1);
  }
  if (s <= 0.0001) return null;
  const rotY = spec.rotationY + spec.spin * Math.PI * 2 * (ms / 1000);
  const color = resolveColor(spec.color);
  return (
    <group position={pos} rotation={[0, rotY, 0]} scale={s}>
      {spec.parts.map((p, i) => (
        <Part key={i} part={p} color={color} />
      ))}
    </group>
  );
};

/** Monumento da biblioteca: expande o preset em peças do kit (+ addParts). */
export const LandmarkObject: React.FC<{
  spec: Omit<ShapeObjectSpec, "parts" | "color"> & { kind: Parameters<typeof landmarkParts>[0]; color?: string; addParts: ShapePart[] };
  ms: number;
}> = ({ spec, ms }) => {
  const lm = useMemo(() => landmarkParts(spec.kind), [spec.kind]);
  return <ShapeObject spec={{ ...spec, color: spec.color ?? lm.color, parts: [...lm.parts, ...spec.addParts] }} ms={ms} />;
};
