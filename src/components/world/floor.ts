import type { ThreeSceneSpec } from "../../schema/storyboard.types";

/**
 * Altura do piso de cada cenário no ponto (x, z). O palco ("stage") é um disco de 0,5 m
 * de altura e raio ~7,2 m; o resto dos cenários tem o chão em y = 0.
 */
export const STAGE_HEIGHT = 0.5;
export const STAGE_RADIUS = 7.2;

export function floorHeightAt(setting: ThreeSceneSpec["setting"], x: number, z: number): number {
  if (setting === "stage" && Math.hypot(x, z) <= STAGE_RADIUS) return STAGE_HEIGHT;
  return 0;
}

/**
 * Nada fica "enterrado" no piso: se o y estiver abaixo do chão do cenário (ex.: y=0 no palco),
 * o objeto é erguido pela altura do piso (personagem em 0 → 0,5; caixa com centro em 0,2 → 0,7).
 * Quem já usa o +0,5 manual (y ≥ piso) fica como está.
 */
export function snapToFloor(setting: ThreeSceneSpec["setting"], p: [number, number, number]): [number, number, number] {
  const f = floorHeightAt(setting, p[0], p[2]);
  return p[1] < f ? [p[0], p[1] + f, p[2]] : p;
}

/** Aplica snapToFloor em position/moveTo de qualquer item de cena. */
export function liftItem<T extends { position: [number, number, number]; moveTo?: [number, number, number] }>(
  setting: ThreeSceneSpec["setting"],
  item: T,
): T {
  if (setting !== "stage") return item;
  return { ...item, position: snapToFloor(setting, item.position), moveTo: item.moveTo && snapToFloor(setting, item.moveTo) };
}
