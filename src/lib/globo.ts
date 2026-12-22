/** Contas puras do globo (câmera, projeção), usadas pelo motor documental e pelo validador. */
import * as THREE from "three";

export type V3 = [number, number, number];
export type Cam = { p: V3; t: V3; fov?: number; up?: V3 };
export type GlobeKey = { atMs: number; lon: number; lat: number; alt: number; tilt: number };

export const clamp01 = (x: number) => Math.min(1, Math.max(0, x));
export const mix = (a: number, b: number, t: number) => a + (b - a) * t;
export const mix3 = (a: V3, b: V3, t: number): V3 => [mix(a[0], b[0], t), mix(a[1], b[1], t), mix(a[2], b[2], t)];
/** progresso linear 0–1 entre dois instantes */
export const prog = (ms: number, a: number, b: number) => (b <= a ? (ms >= b ? 1 : 0) : clamp01((ms - a) / (b - a)));
export const inOut = (t: number) => ((t = clamp01(t)) < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2);
export const outCubic = (t: number) => 1 - Math.pow(1 - clamp01(t), 3);

/** par de chaves vizinhas + progresso entre elas */
export function span<T extends { atMs: number }>(keys: T[], ms: number, ease = inOut): { a: T; b: T; t: number } {
  const last = keys[keys.length - 1];
  if (ms >= last.atMs) return { a: last, b: last, t: 0 };
  for (let i = 1; i < keys.length; i++) if (ms < keys[i].atMs) return { a: keys[i - 1], b: keys[i], t: ms < keys[i - 1].atMs ? 0 : ease(prog(ms, keys[i - 1].atMs, keys[i].atMs)) };
  return { a: keys[0], b: keys[0], t: 0 };
}
export const valueAt = (keys: { atMs: number; value: number }[], ms: number) => {
  const { a, b, t } = span(keys, ms);
  return mix(a.value, b.value, t);
};

const D = Math.PI / 180;
export const lonLat = (lon: number, lat: number, r = 1) => {
  const p = (lon + 180) * D;
  const t = (90 - lat) * D;
  return new THREE.Vector3(-Math.cos(p) * Math.sin(t) * r, Math.cos(t) * r, Math.sin(p) * Math.sin(t) * r);
};

export function globeCamera(keys: GlobeKey[], ms: number, fov = 32): Cam {
  const { a, b, t } = span(keys, ms);
  const lon = mix(a.lon, b.lon, t) + ((ms - keys[0].atMs) / 1000) * 0.04; // deriva: a câmera nunca para
  const lat = mix(a.lat, b.lat, t);
  const alt = Math.exp(mix(Math.log(a.alt), Math.log(b.alt), t));
  const tilt = mix(a.tilt, b.tilt, t);
  const T = lonLat(lon, lat);
  const n = T.clone().normalize();
  const e = new THREE.Vector3(0, 1, 0).cross(n).normalize();
  const no = n.clone().cross(e).normalize();
  const pos = T.clone().add(n.clone().multiplyScalar(alt * Math.cos(tilt))).add(no.clone().multiplyScalar(-alt * Math.sin(tilt)));
  return { p: pos.toArray() as V3, t: T.toArray() as V3, up: no.toArray() as V3, fov };
}

export function project(cam: Cam, v: THREE.Vector3, w: number, h: number) {
  const c = new THREE.PerspectiveCamera(cam.fov ?? 32, w / h, 0.01, 100);
  c.up.set(...(cam.up ?? [0, 1, 0]));
  c.position.set(...cam.p);
  c.lookAt(...cam.t);
  c.updateMatrixWorld();
  c.updateProjectionMatrix();
  const q = v.clone().project(c);
  return { x: ((q.x + 1) / 2) * w, y: ((1 - q.y) / 2) * h, visible: q.z < 1 && v.clone().normalize().dot(new THREE.Vector3(...cam.p).normalize()) > 1 / new THREE.Vector3(...cam.p).length() };
}
