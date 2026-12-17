import { useMemo } from "react";
import { BackSide, Color } from "three";
import { interpolateColors, random } from "remotion";
import { skyPresets, type SkyPreset } from "../../theme/tokens";
import { clamp01, easings, lerp } from "../../lib/time";

/** Transição de atmosfera: 1,2s de mistura entre presets (dia → pôr do sol → noite/chuva). */
const BLEND_MS = 1200;

export function skyAt(keys: { atMs: number; preset: SkyPreset }[], ms: number) {
  let prev = keys[0];
  let cur = keys[0];
  for (const k of keys) {
    if (k.atMs <= ms) {
      prev = cur;
      cur = k;
    }
  }
  const t = prev === cur ? 1 : easings.inOut(clamp01((ms - cur.atMs) / BLEND_MS));
  const a = skyPresets[prev.preset];
  const b = skyPresets[cur.preset];
  const mix = (x: string, y: string) => interpolateColors(t, [0, 1], [x, y]);
  return {
    top: mix(a.top, b.top),
    bottom: mix(a.bottom, b.bottom),
    sun: mix(a.sun, b.sun),
    fog: mix(a.fog, b.fog),
    sunIntensity: lerp(a.sunIntensity, b.sunIntensity, t),
    ambient: lerp(a.ambient, b.ambient, t),
    night: lerp(prev.preset === "night" ? 1 : 0, cur.preset === "night" ? 1 : 0, t),
    storm: lerp(prev.preset === "storm" ? 1 : 0, cur.preset === "storm" ? 1 : 0, t),
  };
}
export type SkyState = ReturnType<typeof skyAt>;

const vertex = /* glsl */ `
varying vec3 vWorld;
void main() {
  vec4 w = modelMatrix * vec4(position, 1.0);
  vWorld = w.xyz;
  gl_Position = projectionMatrix * viewMatrix * w;
}`;
const fragment = /* glsl */ `
uniform vec3 top;
uniform vec3 bottom;
varying vec3 vWorld;
void main() {
  float h = clamp(normalize(vWorld).y * 1.6 + 0.15, 0.0, 1.0);
  gl_FragColor = vec4(mix(bottom, top, pow(h, 0.8)), 1.0);
  #include <colorspace_fragment>
}`;

const Cloud: React.FC<{ seed: number; color: string; ms: number }> = ({ seed, color, ms }) => {
  const puffs = useMemo(
    () =>
      Array.from({ length: 5 }, (_, i) => ({
        x: (i - 2) * 1.6 + random(`c${seed}x${i}`) * 0.8,
        y: random(`c${seed}y${i}`) * 0.9,
        r: 1.2 + random(`c${seed}r${i}`) * 1.1,
      })),
    [seed],
  );
  const angle = random(`c${seed}a`) * Math.PI * 1.6 - Math.PI * 0.8 + ms * 0.0000025;
  const dist = 70 + random(`c${seed}d`) * 40;
  const height = 22 + random(`c${seed}h`) * 22;
  return (
    <group position={[Math.sin(angle) * dist, height, -Math.cos(angle) * dist]} scale={2.2 + random(`c${seed}s`) * 1.4}>
      {puffs.map((p, i) => (
        <mesh key={i} position={[p.x, p.y, 0]}>
          <sphereGeometry args={[p.r, 16, 12]} />
          <meshToonMaterial color={color} />
        </mesh>
      ))}
    </group>
  );
};

/** Céu em gradiente + nuvens volumosas toon + sol/lua + luzes coerentes com a atmosfera. */
export const StylizedSky: React.FC<{
  state: SkyState;
  ms: number;
  clouds?: number;
  lightsOnly?: boolean;
  /** tom do bioma: puxa a base do céu e a névoa para esta cor */
  tint?: { color: string; amount: number };
  /** cor da luz refletida pelo chão (hemisfério) */
  bounce?: string;
  /** céu substituído pelo ambiente (espaço, fundo do mar, noite estrelada, caverna) */
  override?: { top: string; bottom: string; fog: string; fogNear?: number; fogFar?: number; night?: boolean };
}> = ({ state: raw, ms, clouds = 9, lightsOnly = false, tint, bounce = "#6B8F4E", override }) => {
  const mixC = (a: string, b: string, k: number) => interpolateColors(k, [0, 1], [a, b]);
  const state = override
    ? { ...raw, top: override.top, bottom: override.bottom, fog: override.fog, night: override.night ? 1 : raw.night }
    : tint
      ? { ...raw, bottom: mixC(raw.bottom, tint.color, tint.amount), fog: mixC(raw.fog, tint.color, tint.amount) }
      : raw;
  if (override) clouds = 0;
  const uniforms = useMemo(() => ({ top: { value: new Color() }, bottom: { value: new Color() } }), []);
  uniforms.top.value.set(state.top);
  uniforms.bottom.value.set(state.bottom);
  const cloudColor = interpolateColors(state.night + state.storm * 0.7, [0, 1], ["#FFFFFF", "#5B6478"]);

  if (lightsOnly)
    return (
      <>
        <hemisphereLight args={[state.top, bounce, state.ambient]} />
        <ambientLight intensity={state.ambient * 0.35} />
        <directionalLight position={[-18, 30, 14]} color={state.sun} intensity={state.sunIntensity} />
      </>
    );
  return (
    <>
      <mesh scale={300}>
        <sphereGeometry args={[1, 32, 16]} />
        <shaderMaterial uniforms={uniforms} vertexShader={vertex} fragmentShader={fragment} side={BackSide} depthWrite={false} />
      </mesh>
      {Array.from({ length: clouds }, (_, i) => (
        <Cloud key={i} seed={i} color={cloudColor} ms={ms} />
      ))}
      {/* sol / lua */}
      {!override && <mesh position={[-60, 55 - state.night * 15, -140]}>
        <circleGeometry args={[state.night > 0.5 ? 5 : 8, 32]} />
        <meshBasicMaterial color={state.sun} toneMapped={false} />
      </mesh>}
      <fog attach="fog" args={[state.fog, override?.fogNear ?? 45, override?.fogFar ?? 210]} />
      <hemisphereLight args={[state.top, bounce, state.ambient]} />
      <ambientLight intensity={state.ambient * 0.35} />
      <directionalLight
        position={[-18, 30, 14]}
        color={state.sun}
        intensity={state.sunIntensity}
        castShadow
        shadow-mapSize={[2048, 2048]}
        shadow-camera-left={-30}
        shadow-camera-right={30}
        shadow-camera-top={30}
        shadow-camera-bottom={-30}
        shadow-bias={-0.0005}
      />
    </>
  );
};
