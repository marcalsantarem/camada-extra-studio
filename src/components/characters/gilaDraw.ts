/**
 * Monstro-de-gila no estilo Stick-Bean: lagarto baixo e comprido, couro de contas
 * laranja-rosado com manchas pretas, rabo gordo e cabeça grande com o mesmo drawFace.
 * De perfil para a direita. Use `scale` ~0.8–1.2: ele ocupa a metade de baixo do quadro.
 */
import { CANVAS_H, CANVAS_W, drawFace, FEET_Y, type StickBeanDrawOptions } from "./stickBeanDraw";

const U = 240;
const INK = "#0D1117";
const LINE = 13;
const SKIN = "#F28C5B";
const SPOT = "#1F1A17";

function leg(ctx: CanvasRenderingContext2D, x: number, y: number, a: number) {
  const l = 0.2 * U;
  const x1 = x + Math.sin(a) * l * 0.8;
  const y1 = y + l;
  ctx.lineWidth = LINE * 2.2;
  ctx.beginPath();
  ctx.moveTo(x, y - 0.04 * U);
  ctx.lineTo(x1, y1 - 0.02 * U);
  ctx.stroke();
  ctx.lineWidth = LINE * 2.2 - LINE * 1.5;
  ctx.strokeStyle = SPOT;
  ctx.stroke();
  ctx.strokeStyle = INK;
  ctx.lineWidth = LINE * 0.7;
  for (const d of [-0.5, 0, 0.5]) {
    ctx.beginPath();
    ctx.moveTo(x1, y1 - 0.02 * U);
    ctx.lineTo(x1 + Math.cos(d) * 0.07 * U, y1);
    ctx.stroke();
  }
}

export function drawGila(ctx: CanvasRenderingContext2D, o: StickBeanDrawOptions) {
  const { pose } = o;
  ctx.clearRect(0, 0, CANVAS_W, CANVAS_H);
  ctx.save();
  ctx.translate(CANVAS_W / 2, FEET_Y);
  if (o.facing === -1) ctx.scale(-1, 1);
  ctx.rotate(pose.tilt * 0.5);
  ctx.translate(0, -pose.bob * U * 0.5);
  ctx.lineCap = "round";
  ctx.lineJoin = "round";
  ctx.strokeStyle = INK;
  const skin = o.bodyColor || SKIN;

  const bodyY = -0.32 * U;
  // pernas de trás (atrás do corpo)
  leg(ctx, -0.42 * U, bodyY + 0.06 * U, pose.legL[0] * 0.5);
  leg(ctx, 0.3 * U, bodyY + 0.06 * U, pose.legR[0] * 0.5);

  // corpo + rabo gordo numa só silhueta
  const sway = Math.sin(pose.tilt * 6) * 0.03 * U;
  ctx.beginPath();
  ctx.moveTo(0.5 * U, bodyY - 0.14 * U);
  ctx.bezierCurveTo(0.2 * U, bodyY - 0.28 * U, -0.4 * U, bodyY - 0.26 * U, -0.66 * U, bodyY - 0.12 * U);
  ctx.bezierCurveTo(-0.86 * U, bodyY - 0.02 * U, -1.0 * U, bodyY + 0.0 * U + sway, -1.04 * U, bodyY + 0.12 * U + sway);
  ctx.bezierCurveTo(-0.92 * U, bodyY + 0.16 * U, -0.74 * U, bodyY + 0.16 * U, -0.6 * U, bodyY + 0.14 * U);
  ctx.bezierCurveTo(-0.3 * U, bodyY + 0.2 * U, 0.25 * U, bodyY + 0.2 * U, 0.5 * U, bodyY + 0.1 * U);
  ctx.closePath();
  ctx.fillStyle = skin;
  ctx.fill();
  ctx.save();
  ctx.clip();
  // manchas pretas em faixas irregulares + contas claras
  ctx.fillStyle = SPOT;
  for (let i = 0; i < 9; i++) {
    const x = (-0.95 + i * 0.17) * U;
    ctx.beginPath();
    ctx.ellipse(x, bodyY - 0.04 * U + Math.sin(i * 2.1) * 0.06 * U, 0.07 * U, 0.12 * U, 0.5 + Math.sin(i) * 0.4, 0, Math.PI * 2);
    ctx.fill();
  }
  ctx.fillStyle = "rgba(255,240,220,0.35)";
  for (let i = 0; i < 40; i++) {
    const x = (-1.0 + ((i * 37) % 150) / 100) * U;
    const y = bodyY + (((i * 53) % 34) / 100 - 0.2) * U;
    ctx.beginPath();
    ctx.arc(x, y, 0.018 * U, 0, Math.PI * 2);
    ctx.fill();
  }
  const sh = ctx.createLinearGradient(0, bodyY - 0.3 * U, 0, bodyY + 0.2 * U);
  sh.addColorStop(0, "rgba(255,255,255,0.12)");
  sh.addColorStop(1, "rgba(0,0,0,0.25)");
  ctx.fillStyle = sh;
  ctx.fillRect(-1.1 * U, bodyY - 0.4 * U, 1.7 * U, 0.7 * U);
  ctx.restore();
  ctx.lineWidth = LINE;
  ctx.stroke();

  // pernas da frente
  leg(ctx, -0.3 * U, bodyY + 0.1 * U, pose.legR[0] * 0.5);
  leg(ctx, 0.4 * U, bodyY + 0.08 * U, pose.legL[0] * 0.5);

  // cabeça grande (achatada) com boca larga
  const hx = 0.66 * U + pose.lean * 0.2 * U;
  const hy = bodyY - 0.16 * U;
  const hr = 0.3 * U;
  ctx.beginPath();
  ctx.ellipse(hx, hy, hr * 1.05, hr * 0.9, 0, 0, Math.PI * 2);
  ctx.fillStyle = SPOT;
  ctx.fill();
  ctx.lineWidth = LINE;
  ctx.stroke();
  // focinho rosado
  ctx.beginPath();
  ctx.ellipse(hx + hr * 0.55, hy + hr * 0.35, hr * 0.5, hr * 0.32, 0, 0, Math.PI * 2);
  ctx.fillStyle = skin;
  ctx.fill();
  ctx.lineWidth = LINE * 0.6;
  ctx.stroke();
  // rosto num disco claro para ler as expressões
  ctx.beginPath();
  ctx.arc(hx - hr * 0.05, hy - hr * 0.08, hr * 0.66, 0, Math.PI * 2);
  ctx.fillStyle = "#F4EFE6";
  ctx.fill();
  drawFace(ctx, o.face, hx - hr * 0.05, hy - hr * 0.08, hr * 1.25, o.blink, 1);
  ctx.restore();
}
