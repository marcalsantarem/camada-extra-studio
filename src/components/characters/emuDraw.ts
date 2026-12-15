/**
 * Emu no estilo Stick-Bean (contorno grosso, cores chapadas, rosto expressivo).
 * Usa o mesmo canvas, as mesmas poses (pernas, bob, lean, tilt) e o mesmo drawFace
 * do Stick-Bean, então expressões e ações do storyboard funcionam igual.
 * Desenhado sempre de perfil: facing 0 (câmera) vira perfil para a direita.
 */
import { CANVAS_H, CANVAS_W, drawFace, FEET_Y, type StickBeanDrawOptions } from "./stickBeanDraw";

const U = 240;
const INK = "#0D1117";
const LINE = 14;
const NECK = "#7C93A6";
const BEAK = "#3B3026";

function leg(ctx: CanvasRenderingContext2D, x: number, y: number, a1: number, a2: number) {
  const l1 = 0.36 * U;
  const l2 = 0.34 * U;
  // joelho de ave: dobra para trás
  const x1 = x + Math.sin(a1) * l1;
  const y1 = y + Math.cos(a1) * l1;
  const x2 = x1 + Math.sin(a1 - 0.25 - a2 * 0.6) * l2;
  const y2 = y1 + Math.cos(a1 - 0.25 - a2 * 0.6) * l2;
  ctx.beginPath();
  ctx.moveTo(x, y);
  ctx.lineTo(x1, y1);
  ctx.lineTo(x2, y2);
  ctx.stroke();
  // três dedos
  ctx.save();
  ctx.lineWidth = LINE * 0.7;
  for (const a of [-0.9, 0, 0.9]) {
    ctx.beginPath();
    ctx.moveTo(x2, y2);
    ctx.lineTo(x2 + Math.cos(a) * 0.12 * U, y2 + Math.abs(Math.sin(a)) * 0.02 * U);
    ctx.stroke();
  }
  ctx.restore();
}

export function drawEmu(ctx: CanvasRenderingContext2D, o: StickBeanDrawOptions) {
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

  const hipY = -0.7 * U;

  // Pernas (cinza-azuladas, como o pescoço)
  ctx.lineWidth = LINE;
  leg(ctx, -0.08 * U, hipY, pose.legL[0], pose.legL[1]);
  leg(ctx, 0.06 * U, hipY, pose.legR[0], pose.legR[1]);

  // Corpo: oval felpudo, inclinado com a pose
  ctx.save();
  ctx.translate(-0.05 * U, -0.98 * U);
  ctx.rotate(-0.12 + pose.lean * 0.8);
  const rx = 0.56 * U;
  const ry = 0.36 * U;
  ctx.beginPath();
  const n = 26;
  for (let i = 0; i <= n; i++) {
    const a = (i / n) * Math.PI * 2;
    const fluff = 1 + (i % 2 === 0 ? 0.06 : -0.02) * (Math.sin(a) > -0.2 ? 1 : 0.4);
    const x = Math.cos(a) * rx * fluff;
    const y = Math.sin(a) * ry * fluff;
    if (i === 0) ctx.moveTo(x, y);
    else ctx.lineTo(x, y);
  }
  ctx.closePath();
  ctx.fillStyle = o.bodyColor;
  ctx.fill();
  ctx.lineWidth = LINE;
  ctx.stroke();
  // penas (riscos) e cauda
  ctx.strokeStyle = "rgba(13,17,23,0.45)";
  ctx.lineWidth = 6;
  for (const [x, y] of [
    [-0.25, -0.05],
    [0.05, 0.08],
    [0.25, -0.08],
    [-0.05, -0.18],
  ]) {
    ctx.beginPath();
    ctx.moveTo(x * U, y * U);
    ctx.quadraticCurveTo((x - 0.06) * U, (y + 0.08) * U, (x - 0.14) * U, (y + 0.1) * U);
    ctx.stroke();
  }
  ctx.strokeStyle = INK;
  ctx.lineWidth = LINE;
  ctx.beginPath();
  ctx.moveTo(-rx * 0.92, -ry * 0.2);
  ctx.quadraticCurveTo(-rx * 1.22, -ry * 0.05, -rx * 1.12, ry * 0.45);
  ctx.stroke();
  ctx.restore();

  // Pescoço longo (curva em S)
  const nx0 = 0.34 * U;
  const ny0 = -1.12 * U;
  const hx = 0.42 * U + pose.lean * 0.4 * U;
  const hy = -1.72 * U;
  ctx.beginPath();
  ctx.moveTo(nx0, ny0);
  ctx.bezierCurveTo(0.52 * U, -1.32 * U, 0.3 * U, -1.5 * U, hx, hy);
  ctx.lineWidth = LINE * 3.2;
  ctx.stroke();
  ctx.lineWidth = LINE * 3.2 - LINE * 1.6;
  ctx.strokeStyle = NECK;
  ctx.stroke();
  ctx.strokeStyle = INK;

  // Cabeça + bico
  const hr = 0.24 * U;
  ctx.beginPath();
  ctx.moveTo(hx + hr * 0.7, hy - hr * 0.15);
  ctx.lineTo(hx + hr * 1.55, hy + hr * 0.12);
  ctx.lineTo(hx + hr * 0.75, hy + hr * 0.42);
  ctx.closePath();
  ctx.fillStyle = BEAK;
  ctx.fill();
  ctx.lineWidth = LINE * 0.8;
  ctx.stroke();
  ctx.beginPath();
  ctx.arc(hx, hy, hr, 0, Math.PI * 2);
  ctx.fillStyle = NECK;
  ctx.fill();
  ctx.lineWidth = LINE;
  ctx.stroke();
  // topete
  ctx.lineWidth = 6;
  for (const dx of [-0.25, 0, 0.25]) {
    ctx.beginPath();
    ctx.moveTo(hx + dx * hr, hy - hr * 0.95);
    ctx.lineTo(hx + dx * hr * 1.6 - hr * 0.15, hy - hr * 1.35);
    ctx.stroke();
  }
  drawFace(ctx, o.face, hx + hr * 0.12, hy + hr * 0.05, hr * 1.15, o.blink, 1);
  ctx.restore();
}
