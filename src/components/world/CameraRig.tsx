import { useThree } from "@react-three/fiber";
import { useLayoutEffect } from "react";
import type { PerspectiveCamera } from "three";
import type { CameraKey } from "../../schema/storyboard.types";
import { easings, lerp, lerp3, segmentAt } from "../../lib/time";

export interface CameraState {
  position: [number, number, number];
  lookAt: [number, number, number];
  fov: number;
}

/**
 * Câmera em função pura do tempo (ms absolutos): o mesmo frame sempre gera o mesmo plano.
 * Movimentos do guia de estilo: push-in lento durante a fala, "whip"/pull-back rápido
 * (0,25–0,4s) para trocar de enquadramento sem corte seco.
 */
export function cameraAt(keys: CameraKey[], ms: number, shakeAmount = 0): CameraState {
  const { a, b, t } = segmentAt(keys, ms, (k) => easings[k.ease]);
  const position = lerp3(a.position, b.position, t);
  const lookAt = lerp3(a.lookAt, b.lookAt, t);
  if (shakeAmount > 0) {
    position[0] += Math.sin(ms * 0.09) * shakeAmount;
    position[1] += Math.sin(ms * 0.13 + 1.3) * shakeAmount * 0.7;
  }
  return { position, lookAt, fov: lerp(a.fov, b.fov, t) };
}

/** Tremor de câmera após impactos (decai em ~400ms). */
export function shakeAt(impactsMs: number[], ms: number) {
  let amt = 0;
  for (const t0 of impactsMs) {
    const dt = ms - t0;
    if (dt >= 0 && dt < 400) amt = Math.max(amt, 0.12 * (1 - dt / 400));
  }
  return amt;
}

export const CameraRig: React.FC<{ keys: CameraKey[]; ms: number; impactsMs?: number[] }> = ({ keys, ms, impactsMs = [] }) => {
  const camera = useThree((s) => s.camera) as PerspectiveCamera;
  const state = cameraAt(keys, ms, shakeAt(impactsMs, ms));
  useLayoutEffect(() => {
    camera.position.set(...state.position);
    camera.fov = state.fov;
    camera.near = 0.1;
    camera.far = 400;
    camera.lookAt(...state.lookAt);
    camera.updateProjectionMatrix();
  });
  return null;
};
