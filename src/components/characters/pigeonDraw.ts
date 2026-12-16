/**
 * Pombo no estilo Stick-Bean: corpo gordinho, pescoço furta-cor, cabeça grande com o
 * mesmo drawFace (expressões e ações do storyboard funcionam igual). De perfil para a direita.
 * Use `scale` ~0.4–0.6 no storyboard: pombo é pequeno perto das pessoas.
 */
import { CANVAS_H, CANVAS_W, drawFace, FEET_Y, type StickBeanDrawOptions } from "./stickBeanDraw";

const U = 240;
const INK = "#0D1117";
const LINE = 14;
const HEAD = "#6B7280";
const NECK_A = "#2F855A";
const NECK_B = "#7C3AED";
const FOOT = "#E2584B";

function leg(ctx: CanvasRenderingContext2D, x: number, y: number, a: number) {
  const l = 0.3 * U;
  const x1 = x + Math.sin(a) * l;
  const y1 = y + Math.cos(a) * l;
  ctx.strokeStyle = FOOT;
  ctx.lineWidth = LINE * 0.9;
  ctx.beginPath();
  ctx.moveTo(x, y);
  ctx.lineTo(x1, y1);
  ctx.stroke();
  for (const d of [-0.8, 0, 0.8]) {
    ctx.beginPath();
    ctx.moveTo(x1, y1);
    ctx.lineTo(x1 + Math.cos(d) * 0.1 * U, y1 + Math.abs(Math.sin(d)) * 0.015 * U);
    ctx.stroke();
  }
  ctx.strokeStyle = INK;
}

export function drawPigeon(ctx: CanvasRenderingContext2D, o: StickBeanDrawOptions) {
  const { pose } = o;
  ctx.clearRect(0, 0, CANVAS_W, CANVAS_H);
  ctx.save();
  ctx.translate(CANVAS_W / 2, FEET_Y);
  if (o.facing === -1) ctx.scale(-1, 1);
  ctx.rotate(pose.tilt);
  ctx.translate(0, -pose.bob * U);
  ctx.lineCap = "round";
  ctx.lineJoin = "round";
  ctx.strokeStyle = INK;

  const hipY = -0.3 * U;
  leg(ctx, -0.06 * U, hipY, pose.legL[0] * 0.6);
  leg(ctx, 0.08 * U, hipY, pose.legR[0] * 0.6);

  // corpo: gota deitada (peito estufado na frente), cauda atrás
  ctx.save();
  ctx.translate(-0.02 * U, -0.62 * U);
  ctx.rotate(-0.18 + pose.lean * 0.7);
  ctx.beginPath();
  ctx.moveTo(-0.78 * U, -0.02 * U);
  ctx.lineTo(-0.42 * U, -0.2 * U);
  ctx.bezierCurveTo(-0.1 * U, -0.42 * U, 0.42 * U, -0.38 * U, 0.46 * U, 0.02 * U);
  ctx.bezierCurveTo(0.48 * U, 0.34 * U, -0.05 * U, 0.42 * U, -0.36 * U, 0.2 * U);
  ctx.lineTo(-0.8 * U, 0.12 * U);
  ctx.closePath();
  ctx.fillStyle = o.bodyColor;
  ctx.fill();
  ctx.lineWidth = LINE;
  ctx.stroke();
  // asa com duas faixas escuras
  ctx.beginPath();
  ctx.moveTo(-0.42 * U, -0.1 * U);
  ctx.bezierCurveTo(-0.1 * U, -0.3 * U, 0.26 * U, -0.18 * U, 0.2 * U, 0.06 * U);
  ctx.bezierCurveTo(0.0, 0.14 * U, -0.3 * U, 0.08 * U, -0.42 * U, -0.1 * U);
  ctx.fillStyle = "rgba(255,255,255,0.18)";
  ctx.fill();
  ctx.lineWidth = LINE * 0.7;
  ctx.stroke();
  ctx.lineWidth = 9;
  for (const x of [-0.18, -0.04]) {
    ctx.beginPath();
    ctx.moveTo(x * U, -0.14 * U);
    ctx.lineTo((x - 0.06) * U, 0.06 * U);
    ctx.stroke();
  }
  ctx.restore();

  // pescoço curto furta-cor
  const hx = 0.36 * U + pose.lean * 0.3 * U;
  const hy = -1.08 * U;
  ctx.beginPath();
  ctx.moveTo(0.2 * U, -0.72 * U);
  ctx.quadraticCurveTo(0.42 * U, -0.86 * U, hx, hy);
  ctx.lineWidth = LINE * 4.4;
  ctx.stroke();
  ctx.lineWidth = LINE * 4.4 - LINE * 1.6;
  const g = ctx.createLinearGradient(0.2 * U, -0.72 * U, hx, hy);
  g.addColorStop(0, NECK_B);
  g.addColorStop(1, NECK_A);
  ctx.strokeStyle = g;
  ctx.stroke();
  ctx.strokeStyle = INK;

  // cabeça + bico com cera branca
  const hr = 0.27 * U;
  ctx.beginPath();
  ctx.moveTo(hx + hr * 0.82, hy - hr * 0.05);
  ctx.lineTo(hx + hr * 1.5, hy + hr * 0.18);
  ctx.lineTo(hx + hr * 0.82, hy + hr * 0.34);
  ctx.closePath();
  ctx.fillStyle = "#374151";
  ctx.fill();
  ctx.lineWidth = LINE * 0.7;
  ctx.stroke();
  ctx.beginPath();
  ctx.ellipse(hx + hr * 0.95, hy + hr * 0.02, hr * 0.2, hr * 0.12, 0.3, 0, Math.PI * 2);
  ctx.fillStyle = "#F4EFE6";
  ctx.fill();
  ctx.lineWidth = 6;
  ctx.stroke();
  ctx.beginPath();
  ctx.arc(hx, hy, hr, 0, Math.PI * 2);
  ctx.fillStyle = HEAD;
  ctx.fill();
  ctx.lineWidth = LINE;
  ctx.stroke();
  drawFace(ctx, o.face, hx + hr * 0.1, hy + hr * 0.02, hr * 1.2, o.blink, 1);
  ctx.restore();
}
