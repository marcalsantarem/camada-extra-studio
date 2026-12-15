import { useLayoutEffect, useMemo, useRef } from "react";
import { Color, InstancedMesh, Object3D } from "three";
import { random } from "remotion";
import { clamp01, easings } from "../../lib/time";

const PRESETS = {
  // fumaça/poeira: puffs pequenos que se separam e desbotam (antes: esferas opacas grandes que viravam "pedra")
  smoke: { color: "#E9E4DA", speed: 2.4, up: 1.8, life: 1200, size: 0.2, grow: 0.9 },
  dust: { color: "#D9BE94", speed: 2.8, up: 0.7, life: 800, size: 0.14, grow: 0.7 },
  impact: { color: "#F59E0B", speed: 4.5, up: 2.2, life: 600, size: 0.18, grow: 0.4 },
  sparkle: { color: "#FFF7D6", speed: 2.8, up: 2.8, life: 800, size: 0.1, grow: 0.2 },
} as const;

/** Explosão de partículas cartoon (fumaça, poeira, impacto, brilho). Determinística por seed. */
export const ParticleBurst: React.FC<{
  kind: keyof typeof PRESETS;
  atMs: number;
  ms: number;
  position: [number, number, number];
  count: number;
  scale: number;
  seed: string;
}> = ({ kind, atMs, ms, position, count, scale, seed }) => {
  const ref = useRef<InstancedMesh>(null);
  const p = PRESETS[kind];
  const dummy = useMemo(() => new Object3D(), []);
  const dirs = useMemo(
    () =>
      Array.from({ length: count }, (_, i) => {
        const a = random(`${seed}-a-${i}`) * Math.PI * 2;
        const e = random(`${seed}-e-${i}`);
        const v = 0.5 + random(`${seed}-v-${i}`) * 0.8;
        return [Math.cos(a) * v, e * p.up, Math.sin(a) * v, 0.6 + random(`${seed}-s-${i}`) * 0.8] as const;
      }),
    [count, seed, p.up],
  );
  const t = (ms - atMs) / p.life;
  const visible = t >= 0 && t <= 1;

  useLayoutEffect(() => {
    const mesh = ref.current;
    if (!mesh) return;
    const k = easings.out(clamp01(t));
    dirs.forEach(([dx, dy, dz, sz], i) => {
      dummy.position.set(dx * p.speed * k * scale, (dy * k - 0.6 * k * k * (kind === "impact" ? 1 : 0)) * scale, dz * p.speed * k * scale);
      const s = p.size * sz * scale * (1 + p.grow * k) * (1 - clamp01((t - 0.6) / 0.4));
      dummy.scale.setScalar(Math.max(0.0001, s));
      dummy.updateMatrix();
      mesh.setMatrixAt(i, dummy.matrix);
    });
    mesh.instanceMatrix.needsUpdate = true;
  });

  if (!visible) return null;
  return (
    <instancedMesh ref={ref} args={[undefined, undefined, count]} position={position}>
      <icosahedronGeometry args={[1, 1]} />
      {kind === "sparkle" || kind === "impact" ? (
        // brilho e faíscas não recebem luz: ficam vivos em qualquer atmosfera
        <meshBasicMaterial color={new Color(p.color)} toneMapped={false} />
      ) : (
        <>
          {/* desbota ao longo da vida; transparente para não esconder o que está atrás */}
          <meshToonMaterial color={new Color(p.color)} transparent opacity={0.85 * (1 - clamp01((t - 0.35) / 0.65))} depthWrite={false} />
        </>
      )}
    </instancedMesh>
  );
};
