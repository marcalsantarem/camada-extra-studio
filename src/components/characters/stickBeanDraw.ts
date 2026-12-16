/**
 * Desenho do personagem "Stick-Bean" do Camada Extra em Canvas 2D.
 * A mesma função alimenta:
 *  - StickBeanCharacter (textura de um plano dentro da cena 3D)
 *  - StickBean2D (canvas no DOM, usado no Picture-in-Scene do B-roll)
 *  - PropWithFace (só o rosto, via drawFace)
 *
 * Unidades: o personagem é desenhado num canvas CANVAS_W x CANVAS_H, pés em FEET_Y.
 */
import type { Action, Expression } from "../../schema/storyboard.types";

export const CANVAS_W = 512;
export const CANVAS_H = 640;
const U = 240; // px por "unidade de personagem" (altura total ≈ 2.05u)
export const FEET_Y = CANVAS_H - 28;

const INK = "#0D1117";
const HEAD = "#F4EFE6";
const LINE = 14;

// ---------------------------------------------------------------------------
// Expressões
// ---------------------------------------------------------------------------
type EyeKind = "dot" | "wide" | "closed" | "angry" | "half" | "stare" | "up";
type MouthKind = "line" | "smile" | "o" | "frown" | "grit" | "wavy" | "open" | "smirk";
export interface FaceSpec {
  eyes: EyeKind;
  /** ângulo das sobrancelhas (rad): + = parte de dentro para baixo (bravo) */
  brow: number;
  browLift: number;
  mouth: MouthKind;
  sweat?: boolean;
  redEyes?: boolean;
  blush?: boolean;
}

export const FACES: Record<Expression, FaceSpec> = {
  neutro: { eyes: "dot", brow: 0, browLift: 0, mouth: "line" },
  curioso: { eyes: "dot", brow: -0.2, browLift: 0.08, mouth: "smile" },
  desconfiado: { eyes: "half", brow: 0.25, browLift: -0.02, mouth: "smirk" },
  furioso: { eyes: "angry", brow: 0.55, browLift: -0.05, mouth: "grit", redEyes: true },
  chocado: { eyes: "wide", brow: -0.35, browLift: 0.12, mouth: "o" },
  sorrindo: { eyes: "dot", brow: -0.15, browLift: 0.05, mouth: "smile", blush: true },
  suando_frio: { eyes: "wide", brow: -0.4, browLift: 0.06, mouth: "wavy", sweat: true },
  olhar_fixo: { eyes: "stare", brow: 0.1, browLift: -0.03, mouth: "line" },
  triste: { eyes: "dot", brow: -0.45, browLift: 0.04, mouth: "frown" },
  pensativo: { eyes: "up", brow: -0.1, browLift: 0.06, mouth: "smirk" },
  gritando: { eyes: "angry", brow: 0.45, browLift: 0, mouth: "open" },
};

/** Desenha um rosto centrado em (cx, cy) com raio r (cabeça). */
export function drawFace(ctx: CanvasRenderingContext2D, face: FaceSpec, cx: number, cy: number, r: number, blink = false, lookX = 0) {
  const lw = Math.max(3, r * 0.07);
  ctx.save();
  ctx.lineCap = "round";
  ctx.lineJoin = "round";
  ctx.strokeStyle = INK;
  ctx.fillStyle = INK;
  ctx.lineWidth = lw;

  const ex = r * 0.34;
  const ey = cy - r * 0.08;
  const lx = lookX * r * 0.08;

  // Olhos
  for (const side of [-1, 1]) {
    const x = cx + side * ex + lx;
    const kind: EyeKind = blink && face.eyes !== "closed" ? "closed" : face.eyes;
    ctx.beginPath();
    switch (kind) {
      case "dot":
        ctx.arc(x, ey, r * 0.085, 0, Math.PI * 2);
        ctx.fill();
        break;
      case "up":
        ctx.arc(x, ey - r * 0.05, r * 0.08, 0, Math.PI * 2);
        ctx.fill();
        break;
      case "wide":
      case "stare": {
        ctx.fillStyle = "#FFFFFF";
        ctx.arc(x, ey, r * (kind === "wide" ? 0.2 : 0.16), 0, Math.PI * 2);
        ctx.fill();
        ctx.stroke();
        ctx.beginPath();
        ctx.fillStyle = face.redEyes ? "#EF4444" : INK;
        ctx.arc(x + lx * 0.5, ey, r * (kind === "wide" ? 0.07 : 0.1), 0, Math.PI * 2);
        ctx.fill();
        ctx.fillStyle = INK;
        break;
      }
      case "angry": {
        ctx.fillStyle = face.redEyes ? "#EF4444" : "#FFFFFF";
        ctx.ellipse(x, ey + r * 0.02, r * 0.15, r * 0.11, 0, 0, Math.PI * 2);
        ctx.fill();
        ctx.stroke();
        ctx.beginPath();
        ctx.fillStyle = INK;
        ctx.arc(x, ey + r * 0.04, r * 0.05, 0, Math.PI * 2);
        ctx.fill();
        break;
      }
      case "half":
        ctx.moveTo(x - r * 0.12, ey);
        ctx.lineTo(x + r * 0.12, ey);
        ctx.stroke();
        ctx.beginPath();
        ctx.arc(x, ey + r * 0.01, r * 0.06, 0, Math.PI);
        ctx.fill();
        break;
      case "closed":
        ctx.arc(x, ey + r * 0.03, r * 0.1, Math.PI * 1.1, Math.PI * 1.9);
        ctx.stroke();
        break;
    }
  }

  // Sobrancelhas
  ctx.lineWidth = lw * 1.25;
  for (const side of [-1, 1]) {
    const x = cx + side * ex;
    const y = ey - r * (0.3 + face.browLift);
    const a = face.brow * -side; // lado de dentro desce quando brow > 0
    const len = r * 0.17;
    ctx.beginPath();
    ctx.moveTo(x - Math.cos(a) * len, y - Math.sin(a) * len);
    ctx.lineTo(x + Math.cos(a) * len, y + Math.sin(a) * len);
    ctx.stroke();
  }

  // Boca
  ctx.lineWidth = lw;
  const my = cy + r * 0.38;
  const mw = r * 0.24;
  ctx.beginPath();
  switch (face.mouth) {
    case "line":
      ctx.moveTo(cx - mw * 0.7, my);
      ctx.lineTo(cx + mw * 0.7, my);
      ctx.stroke();
      break;
    case "smile":
      ctx.arc(cx, my - mw * 0.55, mw, Math.PI * 0.2, Math.PI * 0.8);
      ctx.stroke();
      break;
    case "smirk":
      ctx.moveTo(cx - mw * 0.6, my + mw * 0.05);
      ctx.quadraticCurveTo(cx + mw * 0.2, my + mw * 0.1, cx + mw * 0.7, my - mw * 0.2);
      ctx.stroke();
      break;
    case "frown":
      ctx.arc(cx, my + mw * 0.75, mw * 0.8, Math.PI * 1.2, Math.PI * 1.8);
      ctx.stroke();
      break;
    case "o":
      ctx.ellipse(cx, my, mw * 0.4, mw * 0.55, 0, 0, Math.PI * 2);
      ctx.fill();
      break;
    case "open":
      ctx.ellipse(cx, my, mw * 0.75, mw * 0.5, 0, 0, Math.PI * 2);
      ctx.fill();
      ctx.beginPath();
      ctx.fillStyle = "#EF4444";
      ctx.ellipse(cx, my + mw * 0.2, mw * 0.45, mw * 0.22, 0, 0, Math.PI * 2);
      ctx.fill();
      break;
    case "grit": {
      ctx.fillStyle = "#FFFFFF";
      ctx.rect(cx - mw * 0.8, my - mw * 0.25, mw * 1.6, mw * 0.5);
      ctx.fill();
      ctx.stroke();
      ctx.beginPath();
      for (let i = -2; i <= 2; i++) {
        ctx.moveTo(cx + i * mw * 0.3, my - mw * 0.25);
        ctx.lineTo(cx + i * mw * 0.3, my + mw * 0.25);
      }
      ctx.moveTo(cx - mw * 0.8, my);
      ctx.lineTo(cx + mw * 0.8, my);
      ctx.lineWidth = lw * 0.6;
      ctx.stroke();
      break;
    }
    case "wavy":
      ctx.moveTo(cx - mw * 0.8, my);
      for (let i = 1; i <= 4; i++) ctx.lineTo(cx - mw * 0.8 + (i * mw * 1.6) / 4, my + (i % 2 ? -1 : 1) * mw * 0.15);
      ctx.stroke();
      break;
  }

  if (face.blush) {
    ctx.fillStyle = "rgba(239,68,68,0.28)";
    for (const side of [-1, 1]) {
      ctx.beginPath();
      ctx.ellipse(cx + side * r * 0.55, cy + r * 0.2, r * 0.13, r * 0.07, 0, 0, Math.PI * 2);
      ctx.fill();
    }
  }
  if (face.sweat) {
    ctx.fillStyle = "#7DD3FC";
    ctx.strokeStyle = INK;
    ctx.lineWidth = lw * 0.7;
    const sx = cx + r * 0.78;
    const sy = cy - r * 0.35;
    ctx.beginPath();
    ctx.moveTo(sx, sy - r * 0.22);
    ctx.quadraticCurveTo(sx + r * 0.16, sy + r * 0.02, sx, sy + r * 0.08);
    ctx.quadraticCurveTo(sx - r * 0.16, sy + r * 0.02, sx, sy - r * 0.22);
    ctx.fill();
    ctx.stroke();
  }
  ctx.restore();
}

// ---------------------------------------------------------------------------
// Poses procedurais
// ---------------------------------------------------------------------------
export interface Pose {
  /** ângulos em rad; 0 = apontando para baixo; + = para a frente/direita do personagem */
  armL: [number, number];
  armR: [number, number];
  legL: [number, number];
  legR: [number, number];
  bob: number; // deslocamento vertical (unidades)
  lean: number; // inclinação do corpo (rad)
  tilt: number; // rotação total (queda)
  hold: boolean;
}

const s = Math.sin;
export function poseFor(action: Action, t: number, sinceMs = 1e9): Pose {
  const base: Pose = { armL: [-0.18, 0.1], armR: [0.18, -0.1], legL: [-0.06, 0], legR: [0.06, 0], bob: 0, lean: 0, tilt: 0, hold: false };
  switch (action) {
    case "idle": {
      const b = s(t * 2.2);
      return { ...base, armL: [-0.2 - b * 0.04, 0.12], armR: [0.2 + b * 0.04, -0.12], bob: b * 0.012 };
    }
    case "walk": {
      const p = t * 7;
      return {
        ...base,
        armL: [s(p) * 0.5, 0.25],
        armR: [-s(p) * 0.5, 0.25],
        legL: [-s(p) * 0.45, Math.max(0, s(p + 1.2)) * 0.5],
        legR: [s(p) * 0.45, Math.max(0, -s(p + 1.2)) * 0.5],
        bob: Math.abs(s(p)) * 0.035,
        lean: 0.05,
      };
    }
    case "run": {
      const p = t * 12;
      return {
        ...base,
        armL: [s(p) * 1.0, 1.3],
        armR: [-s(p) * 1.0, 1.3],
        legL: [-s(p) * 0.85, Math.max(0, s(p + 1.2)) * 1.2],
        legR: [s(p) * 0.85, Math.max(0, -s(p + 1.2)) * 1.2],
        bob: Math.abs(s(p)) * 0.07,
        lean: 0.18,
      };
    }
    case "point":
      return { ...base, armR: [1.55 + s(t * 3) * 0.04, 0.05], armL: [-0.25, 0.3], lean: 0.04 };
    case "hold":
      return { ...base, armL: [0.9, 0.9], armR: [0.9, 0.9], hold: true };
    case "wave":
      return { ...base, armR: [2.6, -0.5 + s(t * 10) * 0.5] };
    case "cheer":
      return { ...base, armL: [-2.6 + s(t * 8) * 0.15, 0.2], armR: [2.6 - s(t * 8) * 0.15, -0.2], bob: Math.abs(s(t * 8)) * 0.06 };
    case "panic": {
      const p = t * 16;
      return {
        ...base,
        armL: [-2.4 + s(p) * 0.5, -0.4],
        armR: [2.4 - s(p) * 0.5, 0.4],
        legL: [-0.2 + s(p) * 0.3, 0.3],
        legR: [0.2 - s(p) * 0.3, 0.3],
        bob: Math.abs(s(p)) * 0.05,
        lean: s(p * 0.5) * 0.06,
      };
    }
    case "fall": {
      const k = Math.min(1, sinceMs / 450);
      const e = 1 - (1 - k) ** 3;
      return { ...base, armL: [-2.2, 0.3], armR: [2.0, -0.3], legL: [-0.5, 0.4], legR: [0.6, 0.2], tilt: -e * 1.45, bob: -e * 0.05 };
    }
  }
}

// ---------------------------------------------------------------------------
// Corpo completo
// ---------------------------------------------------------------------------
export const OUTFITS = ["liso", "listras", "colete", "gravata", "macacao", "uniforme"] as const;
export type Outfit = (typeof OUTFITS)[number];

/** Sombreado + roupa, desenhados recortados no corpo (path atual do contexto). */
function dressBody(ctx: CanvasRenderingContext2D, o: StickBeanDrawOptions, r: number, top: number, bottom: number) {
  ctx.save();
  ctx.clip();
  const w = r * 2;
  const oc = o.outfitColor ?? "#F4EFE6";
  switch (o.outfit ?? "liso") {
    case "listras":
      ctx.fillStyle = oc;
      for (let y = top + r * 0.9; y < bottom; y += r * 0.42) ctx.fillRect(-r, y, w, r * 0.2);
      break;
    case "colete":
      ctx.fillStyle = oc;
      ctx.beginPath();
      ctx.moveTo(-r, top);
      ctx.lineTo(-r * 0.15, top + r * 1.6);
      ctx.lineTo(-r * 0.15, bottom);
      ctx.lineTo(-r, bottom);
      ctx.closePath();
      ctx.moveTo(r, top);
      ctx.lineTo(r * 0.15, top + r * 1.6);
      ctx.lineTo(r * 0.15, bottom);
      ctx.lineTo(r, bottom);
      ctx.closePath();
      ctx.fill();
      break;
    case "gravata":
      ctx.fillStyle = "#F4EFE6";
      ctx.beginPath();
      ctx.moveTo(-r * 0.5, top + r * 0.35);
      ctx.lineTo(0, top + r * 0.95);
      ctx.lineTo(r * 0.5, top + r * 0.35);
      ctx.closePath();
      ctx.fill();
      ctx.fillStyle = oc;
      ctx.beginPath();
      ctx.moveTo(-r * 0.12, top + r * 0.55);
      ctx.lineTo(r * 0.12, top + r * 0.55);
      ctx.lineTo(r * 0.18, top + r * 2.1);
      ctx.lineTo(0, top + r * 2.4);
      ctx.lineTo(-r * 0.18, top + r * 2.1);
      ctx.closePath();
      ctx.fill();
      break;
    case "macacao":
      ctx.fillStyle = oc;
      ctx.fillRect(-r, top + r * 1.35, w, bottom - top);
      ctx.fillRect(-r * 0.62, top + r * 0.2, r * 0.22, r * 1.3);
      ctx.fillRect(r * 0.4, top + r * 0.2, r * 0.22, r * 1.3);
      break;
    case "uniforme":
      // frentista/operário: faixa refletiva + bolso com crachá
      ctx.fillStyle = oc;
      ctx.fillRect(-r, top + r * 1.55, w, r * 0.22);
      ctx.fillStyle = "rgba(255,255,255,0.85)";
      ctx.fillRect(r * 0.2, top + r * 0.75, r * 0.45, r * 0.32);
      break;
  }
  // sombreado: lado direito e base mais escuros, brilho de borda à esquerda
  const g = ctx.createLinearGradient(-r, 0, r, 0);
  g.addColorStop(0, "rgba(255,255,255,0.10)");
  g.addColorStop(0.45, "rgba(0,0,0,0)");
  g.addColorStop(1, "rgba(13,17,23,0.24)");
  ctx.fillStyle = g;
  ctx.fillRect(-r, top, w, bottom - top);
  const gb = ctx.createLinearGradient(0, bottom - r * 1.2, 0, bottom);
  gb.addColorStop(0, "rgba(0,0,0,0)");
  gb.addColorStop(1, "rgba(13,17,23,0.18)");
  ctx.fillStyle = gb;
  ctx.fillRect(-r, bottom - r * 1.2, w, r * 1.2);
  ctx.restore();
}

export interface StickBeanDrawOptions {
  face: FaceSpec;
  pose: Pose;
  bodyColor: string;
  accessories: string[];
  /** -1 olhando para a esquerda, 1 direita, 0 câmera */
  facing: -1 | 0 | 1;
  /** roupa desenhada sobre o corpo (sombreado sempre aplicado) */
  outfit?: Outfit;
  /** cor secundária da roupa (listras, colete, macacão) */
  outfitColor?: string;
  blink?: boolean;
}

function limb(ctx: CanvasRenderingContext2D, x: number, y: number, a1: number, a2: number, l1: number, l2: number, dir: number) {
  const x1 = x + Math.sin(a1) * l1 * dir;
  const y1 = y + Math.cos(a1) * l1;
  const x2 = x1 + Math.sin(a1 + a2) * l2 * dir;
  const y2 = y1 + Math.cos(a1 + a2) * l2;
  ctx.beginPath();
  ctx.moveTo(x, y);
  ctx.lineTo(x1, y1);
  ctx.lineTo(x2, y2);
  ctx.stroke();
  return [x2, y2] as const;
}

export function drawStickBean(ctx: CanvasRenderingContext2D, o: StickBeanDrawOptions) {
  const { pose } = o;
  ctx.clearRect(0, 0, CANVAS_W, CANVAS_H);
  ctx.save();
  const cx = CANVAS_W / 2;
  // pivot da queda nos pés
  ctx.translate(cx, FEET_Y);
  // Olhando para a esquerda = desenho espelhado (gestos acompanham a direção)
  if (o.facing === -1) ctx.scale(-1, 1);
  ctx.rotate(pose.tilt);
  ctx.translate(0, -pose.bob * U);
  const dir = 1;
  const look = o.facing === 0 ? 0 : 1;

  ctx.lineCap = "round";
  ctx.lineJoin = "round";
  ctx.strokeStyle = INK;

  const hipY = -0.74 * U;
  const shoulderY = -1.22 * U;
  const bodyTop = -1.36 * U;
  const bodyW = 0.5 * U;
  const headR = 0.37 * U;
  const headY = -1.66 * U;

  // Pernas
  ctx.lineWidth = LINE;
  limb(ctx, -0.1 * U, hipY, pose.legL[0], pose.legL[1], 0.38 * U, 0.37 * U, 1);
  limb(ctx, 0.1 * U, hipY, pose.legR[0], pose.legR[1], 0.38 * U, 0.37 * U, 1);

  // Corpo (cápsula) com inclinação
  ctx.save();
  ctx.translate(0, hipY);
  ctx.rotate(pose.lean * dir);
  ctx.translate(0, -hipY);
  ctx.beginPath();
  const top = bodyTop;
  const bottom = hipY + 0.08 * U;
  const r = bodyW / 2;
  ctx.moveTo(-r, top + r);
  ctx.arc(0, top + r, r, Math.PI, 0);
  ctx.lineTo(r, bottom - r * 0.6);
  ctx.quadraticCurveTo(r, bottom, 0, bottom);
  ctx.quadraticCurveTo(-r, bottom, -r, bottom - r * 0.6);
  ctx.closePath();
  ctx.fillStyle = o.bodyColor;
  ctx.fill();
  dressBody(ctx, o, r, top, bottom);
  ctx.lineWidth = LINE;
  ctx.stroke();
  // brilho
  ctx.beginPath();
  ctx.strokeStyle = "rgba(255,255,255,0.35)";
  ctx.lineWidth = 8;
  ctx.moveTo(-r * 0.55, top + r * 0.9);
  ctx.lineTo(-r * 0.55, bottom - r * 0.8);
  ctx.stroke();
  ctx.strokeStyle = INK;

  // Braços
  ctx.lineWidth = LINE;
  const [hlx, hly] = limb(ctx, -r * 0.85, shoulderY, pose.armL[0], pose.armL[1], 0.32 * U, 0.3 * U, 1);
  const [hrx, hry] = limb(ctx, r * 0.85, shoulderY, pose.armR[0], pose.armR[1], 0.32 * U, 0.3 * U, 1);
  for (const [hx, hy] of [
    [hlx, hly],
    [hrx, hry],
  ]) {
    ctx.beginPath();
    ctx.fillStyle = INK;
    ctx.arc(hx, hy, LINE * 0.75, 0, Math.PI * 2);
    ctx.fill();
  }

  // Cabeça
  ctx.beginPath();
  ctx.arc(0, headY, headR, 0, Math.PI * 2);
  ctx.fillStyle = HEAD;
  ctx.fill();
  ctx.lineWidth = LINE * 1.15;
  ctx.stroke();
  drawFace(ctx, o.face, look * headR * 0.12, headY, headR, o.blink, look);
  drawAccessories(ctx, o.accessories, headY, headR, o.bodyColor);
  ctx.restore();
  ctx.restore();
}

function drawAccessories(ctx: CanvasRenderingContext2D, acc: string[], headY: number, r: number, bodyColor: string) {
  ctx.save();
  ctx.lineWidth = LINE * 0.9;
  ctx.strokeStyle = INK;
  for (const a of acc) {
    ctx.beginPath();
    switch (a) {
      case "bone":
        ctx.fillStyle = bodyColor;
        ctx.arc(0, headY - r * 0.15, r * 1.0, Math.PI * 1.08, Math.PI * 1.92);
        ctx.closePath();
        ctx.fill();
        ctx.stroke();
        ctx.beginPath();
        ctx.fillStyle = "#F4EFE6";
        ctx.ellipse(r * 0.65, headY - r * 0.55, r * 0.55, r * 0.12, -0.1, 0, Math.PI * 2);
        ctx.fill();
        ctx.stroke();
        break;
      case "cartola":
        ctx.fillStyle = "#1F2937";
        ctx.rect(-r * 0.55, headY - r * 1.75, r * 1.1, r * 0.95);
        ctx.fill();
        ctx.stroke();
        ctx.beginPath();
        ctx.rect(-r * 0.9, headY - r * 0.86, r * 1.8, r * 0.16);
        ctx.fill();
        ctx.stroke();
        ctx.beginPath();
        ctx.fillStyle = "#EF4444";
        ctx.rect(-r * 0.55, headY - r * 1.05, r * 1.1, r * 0.16);
        ctx.fill();
        break;
      case "chapeu_coco":
        ctx.fillStyle = "#3F2A1D";
        ctx.arc(0, headY - r * 0.72, r * 0.62, Math.PI, 0);
        ctx.fill();
        ctx.stroke();
        ctx.beginPath();
        ctx.ellipse(0, headY - r * 0.72, r * 0.95, r * 0.13, 0, 0, Math.PI * 2);
        ctx.fill();
        ctx.stroke();
        break;
      case "quepe":
        ctx.fillStyle = "#1E3A8A";
        ctx.rect(-r * 0.7, headY - r * 1.15, r * 1.4, r * 0.45);
        ctx.fill();
        ctx.stroke();
        ctx.beginPath();
        ctx.fillStyle = INK;
        ctx.ellipse(r * 0.2, headY - r * 0.7, r * 0.8, r * 0.1, 0, 0, Math.PI * 2);
        ctx.fill();
        break;
      case "boina":
        ctx.fillStyle = "#991B1B";
        ctx.ellipse(-r * 0.1, headY - r * 0.82, r * 0.9, r * 0.35, -0.15, 0, Math.PI * 2);
        ctx.fill();
        ctx.stroke();
        break;
      case "touca_chef":
        ctx.fillStyle = "#FFFFFF";
        ctx.rect(-r * 0.6, headY - r * 1.25, r * 1.2, r * 0.55);
        ctx.fill();
        ctx.stroke();
        for (const dx of [-0.45, 0, 0.45]) {
          ctx.beginPath();
          ctx.arc(dx * r, headY - r * 1.35, r * 0.38, 0, Math.PI * 2);
          ctx.fill();
          ctx.stroke();
        }
        break;
      case "capacete_aviador":
        ctx.fillStyle = "#7C4A2D";
        ctx.arc(0, headY - r * 0.1, r * 1.04, Math.PI * 1.05, Math.PI * 1.95);
        ctx.closePath();
        ctx.fill();
        ctx.stroke();
        ctx.beginPath();
        ctx.fillStyle = "#9CC9E0";
        ctx.strokeStyle = INK;
        for (const dx of [-0.36, 0.36]) {
          ctx.beginPath();
          ctx.arc(dx * r, headY - r * 0.55, r * 0.22, 0, Math.PI * 2);
          ctx.fill();
          ctx.stroke();
        }
        break;
      case "oculos":
        ctx.fillStyle = "rgba(255,255,255,0.15)";
        for (const dx of [-0.34, 0.34]) {
          ctx.beginPath();
          ctx.arc(dx * r, headY - r * 0.08, r * 0.2, 0, Math.PI * 2);
          ctx.fill();
          ctx.stroke();
        }
        ctx.beginPath();
        ctx.moveTo(-r * 0.14, headY - r * 0.1);
        ctx.lineTo(r * 0.14, headY - r * 0.1);
        ctx.stroke();
        break;
      case "bigode":
        ctx.fillStyle = "#3F2A1D";
        ctx.lineWidth = LINE * 0.5;
        for (const side of [-1, 1]) {
          ctx.beginPath();
          ctx.ellipse(side * r * 0.2, headY + r * 0.24, r * 0.24, r * 0.09, side * 0.25, 0, Math.PI * 2);
          ctx.fill();
          ctx.stroke();
        }
        break;
    }
  }
  ctx.restore();
}

/** Escolhe o item ativo numa lista de keyframes {atMs}. */
export function activeAt<T extends { atMs: number }>(list: T[], ms: number): T {
  let cur = list[0];
  for (const k of list) if (k.atMs <= ms) cur = k;
  return cur;
}

/** Piscada determinística a cada ~3,2s. */
export const isBlinking = (ms: number, seed = 0) => ((ms + seed * 977) % 3200) < 110;
