import { useLayoutEffect, useRef } from "react";
import type { Action, Expression } from "../../schema/storyboard.types";
import { CANVAS_H, CANVAS_W, drawStickBean, FACES, isBlinking, poseFor } from "./stickBeanDraw";

/** Versão 2D (DOM) do Stick-Bean, mesma arte da versão 3D. Usada no Picture-in-Scene do B-roll. */
export const StickBean2D: React.FC<{
  expression: Expression;
  action: Action;
  actionSinceMs: number;
  ms: number;
  bodyColor: string;
  accessories: string[];
  facing?: -1 | 0 | 1;
  height: number;
  style?: React.CSSProperties;
}> = ({ expression, action, actionSinceMs, ms, bodyColor, accessories, facing = 1, height, style }) => {
  const ref = useRef<HTMLCanvasElement>(null);
  useLayoutEffect(() => {
    const ctx = ref.current!.getContext("2d")!;
    drawStickBean(ctx, {
      face: FACES[expression],
      pose: poseFor(action, ms / 1000, actionSinceMs),
      bodyColor,
      accessories,
      facing,
      blink: isBlinking(ms, 3),
    });
  });
  return (
    <canvas
      ref={ref}
      width={CANVAS_W}
      height={CANVAS_H}
      style={{ height, width: (height * CANVAS_W) / CANVAS_H, filter: "drop-shadow(0 18px 14px rgba(13,17,23,0.55))", ...style }}
    />
  );
};
