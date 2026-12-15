import { Easing } from "remotion";

export const msToFrames = (ms: number, fps: number) => Math.round((ms / 1000) * fps);
export const framesToMs = (frames: number, fps: number) => (frames / fps) * 1000;

export const clamp01 = (x: number) => Math.min(1, Math.max(0, x));

export const easings = {
  linear: (t: number) => t,
  inOut: Easing.inOut(Easing.cubic),
  out: Easing.out(Easing.cubic),
  // "whip": quase parado, dispara no meio e freia — movimento rápido das referências
  whip: Easing.bezier(0.85, 0, 0.15, 1),
} as const;
export type EaseName = keyof typeof easings;

export const lerp = (a: number, b: number, t: number) => a + (b - a) * t;
export const lerp3 = (a: readonly number[], b: readonly number[], t: number): [number, number, number] => [
  lerp(a[0], b[0], t),
  lerp(a[1], b[1], t),
  lerp(a[2], b[2], t),
];

/** Encontra o segmento [k0, k1] ativo em keyframes ordenados por atMs e o progresso com easing. */
export function segmentAt<K extends { atMs: number }>(keys: K[], ms: number, ease: (k1: K) => (t: number) => number) {
  if (ms <= keys[0].atMs || keys.length === 1) return { a: keys[0], b: keys[0], t: 0 };
  for (let i = 1; i < keys.length; i++) {
    const k0 = keys[i - 1];
    const k1 = keys[i];
    if (ms < k1.atMs) {
      const raw = clamp01((ms - k0.atMs) / Math.max(1, k1.atMs - k0.atMs));
      return { a: k0, b: k1, t: ease(k1)(raw) };
    }
  }
  const last = keys[keys.length - 1];
  return { a: last, b: last, t: 0 };
}
