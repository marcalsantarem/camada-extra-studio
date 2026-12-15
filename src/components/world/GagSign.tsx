import { useLayoutEffect, useMemo } from "react";
import { CanvasTexture, SRGBColorSpace } from "three";
import type { PropItem } from "../../schema/storyboard.types";
import { resolveColor } from "../../lib/color";
import { clamp01, easings } from "../../lib/time";
import { fonts } from "../../theme/tokens";

type Sign = Extract<PropItem, { type: "sign" }>;

const W = 768;
const H = 432;

function drawSignFace(canvas: HTMLCanvasElement, text: string, bg: string) {
  const ctx = canvas.getContext("2d")!;
  ctx.clearRect(0, 0, W, H);
  // placa com borda grossa (estilo das referências: "DAYS SINCE LAST CRASH")
  ctx.fillStyle = bg;
  ctx.strokeStyle = "#0D1117";
  ctx.lineWidth = 22;
  const r = 36;
  ctx.beginPath();
  ctx.roundRect(14, 14, W - 28, H - 28, r);
  ctx.fill();
  ctx.stroke();
  ctx.strokeStyle = "rgba(255,255,255,0.75)";
  ctx.lineWidth = 6;
  ctx.beginPath();
  ctx.roundRect(40, 40, W - 80, H - 80, r - 14);
  ctx.stroke();

  // texto com quebra automática
  const lines = text.toUpperCase().split("\n");
  let size = 120;
  const maxW = W - 120;
  ctx.font = `700 ${size}px ${fonts.heading}`;
  while (size > 36 && (lines.some((l) => ctx.measureText(l).width > maxW) || lines.length * size * 1.05 > H - 110)) {
    size -= 4;
    ctx.font = `700 ${size}px ${fonts.heading}`;
  }
  ctx.fillStyle = "#0D1117";
  ctx.textAlign = "center";
  ctx.textBaseline = "middle";
  const total = lines.length * size * 1.05;
  lines.forEach((l, i) => ctx.fillText(l, W / 2, H / 2 - total / 2 + size * 1.05 * (i + 0.5)));
}

/** Placa-gag: entra com "pop", pode virar e mostrar o verso (ex.: "7" → "0"). */
export const GagSign: React.FC<{ spec: Sign; ms: number }> = ({ spec, ms }) => {
  const bg = resolveColor(spec.color);
  const [front, back] = useMemo(() => {
    const mk = () => {
      const c = document.createElement("canvas");
      c.width = W;
      c.height = H;
      return c;
    };
    return [mk(), mk()];
  }, []);
  const [texFront, texBack] = useMemo(
    () =>
      [front, back].map((c) => {
        const t = new CanvasTexture(c);
        t.colorSpace = SRGBColorSpace;
        t.anisotropy = 4;
        return t;
      }),
    [front, back],
  );

  useLayoutEffect(() => {
    drawSignFace(front, spec.text, bg);
    drawSignFace(back, spec.backText ?? spec.text, bg);
    texFront.needsUpdate = true;
    texBack.needsUpdate = true;
  }, [spec.text, spec.backText, bg, front, back, texFront, texBack]);

  // pop-in com overshoot
  let scale = 1;
  if (spec.popInAtMs !== undefined) {
    const t = clamp01((ms - spec.popInAtMs) / 320);
    scale = t <= 0 ? 0.0001 : 1 + Math.sin(t * Math.PI) * 0.25 * (1 - t) + (easings.out(t) - 1);
  }
  // giro de 180° em 450ms
  let flip = 0;
  if (spec.flipAtMs !== undefined) flip = easings.whip(clamp01((ms - spec.flipAtMs) / 450)) * Math.PI;

  const boardW = 2.4;
  const boardH = (boardW * H) / W;
  return (
    <group position={spec.position} rotation={[0, spec.rotationY, 0]} scale={scale}>
      {/* poste */}
      <mesh position={[0, 1.2, -0.08]} castShadow>
        <cylinderGeometry args={[0.07, 0.07, 2.4, 10]} />
        <meshToonMaterial color="#6B4F3A" />
      </mesh>
      <group position={[0, 2.4 + boardH / 2 - 0.3, 0]} rotation={[0, flip, 0]}>
        <mesh>
          <planeGeometry args={[boardW, boardH]} />
          <meshBasicMaterial map={texFront} transparent alphaTest={0.05} toneMapped={false} />
        </mesh>
        <mesh rotation={[0, Math.PI, 0]} position={[0, 0, -0.01]}>
          <planeGeometry args={[boardW, boardH]} />
          <meshBasicMaterial map={texBack} transparent alphaTest={0.05} toneMapped={false} />
        </mesh>
      </group>
    </group>
  );
};
