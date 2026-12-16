import { z } from "zod";
import { LANDMARKS, ShapePart } from "../../schema/storyboard.types";

/**
 * Biblioteca de monumentos/objetos feitos com o kit de formas.
 * Todos com a base em y=0 e centrados em x/z. Alturas aproximadas (scale 1) no catálogo `LANDMARK_INFO`.
 * Para criar um novo: descreva as peças aqui (mesmo formato do prop "shape" no storyboard),
 * gere uma prévia (episodes/shape-kit-demo + qa_contact_sheet) e registre o nome em LANDMARKS (schema).
 */
type Kind = (typeof LANDMARKS)[number];
type Raw = Record<string, unknown>;

const arc = (r0: number, r1: number, a0: number, a1: number, n = 20): [number, number][] => {
  const out: [number, number][] = [];
  for (let i = 0; i <= n; i++) {
    const a = a0 + ((a1 - a0) * i) / n;
    out.push([Math.cos(a) * r1, Math.sin(a) * r1]);
  }
  for (let i = n; i >= 0; i--) {
    const a = a0 + ((a1 - a0) * i) / n;
    out.push([Math.cos(a) * r0, Math.sin(a) * r0]);
  }
  return out;
};

const FERRO = "#7A4E2D";
const RAW: Record<Kind, { color: string; height: number; parts: Raw[] }> = {
  // Torre Eiffel: 3 trechos de treliça com pernas côncavas, 2 plataformas, arcos na base e agulha
  torre_eiffel: {
    color: FERRO,
    height: 6.3,
    parts: [
      { kind: "lattice", bottom: [3.2, 3.2], top: [1.5, 1.5], height: 1.9, levels: 4, bar: 0.07, curve: 1.2 },
      ...[0, Math.PI / 2, Math.PI, -Math.PI / 2].map((ry) => ({
        kind: "extrude",
        outline: arc(0.78, 0.92, 0, Math.PI),
        depth: 0.06,
        bevel: 0,
        offset: [Math.sin(ry) * 1.12, 0.12, Math.cos(ry) * 1.12],
        rotation: [0, ry, 0],
      })),
      { kind: "box", size: [1.85, 0.16, 1.85], offset: [0, 1.95, 0] },
      { kind: "lattice", bottom: [1.45, 1.45], top: [0.72, 0.72], height: 1.8, levels: 5, bar: 0.05, curve: 0.6, offset: [0, 2.03, 0] },
      { kind: "box", size: [1.0, 0.12, 1.0], offset: [0, 3.86, 0] },
      { kind: "lattice", bottom: [0.68, 0.68], top: [0.2, 0.2], height: 1.85, levels: 8, bar: 0.04, curve: 0.5, offset: [0, 3.92, 0] },
      { kind: "box", size: [0.3, 0.22, 0.3], offset: [0, 5.86, 0] },
      { kind: "cylinder", radiusTop: 0.015, radiusBottom: 0.05, height: 0.42, offset: [0, 6.17, 0] },
    ],
  },
  // Pirâmide de Gizé estilizada: seção quadrada com degraus sutis
  piramide: {
    color: "#D9B26F",
    height: 2.9,
    parts: [
      { kind: "lathe", sides: 4, profile: [[0, 0], [2.3, 0], [0, 2.9]] },
      { kind: "lathe", sides: 4, profile: [[0, 2.5], [0.33, 2.5], [0, 2.9]], color: "#F5E1A4" },
    ],
  },
  // Cristo Redentor: pedestal, túnica afunilada, braços abertos e cabeça
  cristo_redentor: {
    color: "#E7E5E4",
    height: 4.1,
    parts: [
      { kind: "box", size: [0.9, 0.9, 0.9], offset: [0, 0.45, 0], color: "#D6D3D1" },
      { kind: "lathe", profile: [[0.42, 0.9], [0.36, 1.6], [0.3, 2.6], [0.34, 3.0], [0.18, 3.25], [0, 3.28]], sides: 16 },
      { kind: "box", size: [2.7, 0.24, 0.24], offset: [0, 2.98, 0] },
      { kind: "cylinder", radiusTop: 0.08, radiusBottom: 0.09, height: 0.16, offset: [0, 3.35, 0] },
      { kind: "sphere", radius: 0.2, scaleY: 1.15, offset: [0, 3.6, 0] },
    ],
  },
  // Big Ben: torre de pedra, relógios nos 4 lados, campanário e agulha
  big_ben: {
    color: "#C9A46A",
    height: 5.4,
    parts: [
      { kind: "box", size: [0.95, 3.2, 0.95], offset: [0, 1.6, 0] },
      { kind: "box", size: [1.15, 0.9, 1.15], offset: [0, 3.55, 0] },
      ...[0, Math.PI / 2, Math.PI, -Math.PI / 2].map((ry) => ({
        kind: "cylinder",
        radiusTop: 0.38,
        radiusBottom: 0.38,
        height: 0.04,
        offset: [Math.sin(ry) * 0.59, 3.55, Math.cos(ry) * 0.59],
        rotation: (Math.abs(Math.sin(ry)) > 0.5 ? [0, 0, Math.PI / 2] : [Math.PI / 2, 0, 0]),
        color: "#F4EFE6",
      })),
      { kind: "box", size: [0.85, 0.5, 0.85], offset: [0, 4.25, 0], color: "#A88752" },
      { kind: "lathe", sides: 4, profile: [[0, 4.5], [0.62, 4.5], [0.12, 5.2], [0, 5.4]], color: "#3F4A3C" },
      { kind: "array", count: 4, step: [0, 0.7, 0], offset: [0, 0.4, 0.48], of: { kind: "box", size: [0.5, 0.06, 0.04], color: "#8C6B3F" } },
    ],
  },
  // Farol listrado com sala da lanterna
  farol: {
    color: "#F4EFE6",
    height: 4.3,
    parts: [
      { kind: "lathe", profile: [[0.75, 0], [0.48, 3.2], [0, 3.2]], sides: 24 },
      { kind: "array", count: 3, step: [0, 1.05, 0], offset: [0, 0.35, 0], of: { kind: "cylinder", radiusTop: 0.66, radiusBottom: 0.73, height: 0.4, color: "#EF4444" } },
      { kind: "cylinder", radiusTop: 0.62, radiusBottom: 0.62, height: 0.08, offset: [0, 3.24, 0], color: "#1F2937" },
      { kind: "cylinder", radiusTop: 0.36, radiusBottom: 0.36, height: 0.55, offset: [0, 3.55, 0], color: "#FDE68A" },
      { kind: "cylinder", radiusTop: 0, radiusBottom: 0.48, height: 0.5, offset: [0, 4.07, 0], color: "#EF4444" },
    ],
  },
  // Foguete clássico: corpo com ogiva, janela, 3 aletas e bocal
  foguete: {
    color: "#F4EFE6",
    height: 3.6,
    parts: [
      { kind: "lathe", profile: [[0, 0.3], [0.42, 0.3], [0.46, 1.6], [0.4, 2.5], [0.22, 3.2], [0, 3.6]], sides: 24 },
      { kind: "lathe", profile: [[0.26, 0.3], [0.33, 0.05], [0, 0.05]], sides: 20, color: "#374151" },
      { kind: "lathe", profile: [[0.401, 2.5], [0.221, 3.2], [0, 3.6]], sides: 24, color: "#EF4444" },
      { kind: "cylinder", radiusTop: 0.15, radiusBottom: 0.15, height: 0.06, offset: [0, 2.0, 0.44], rotation: [Math.PI / 2, 0, 0], color: "#06B6D4" },
      {
        kind: "array",
        count: 3,
        radial: 0.42,
        of: { kind: "extrude", outline: [[0, 0.3], [0, 1.2], [0.55, 0.1], [0.55, 0]], depth: 0.06, bevel: 0.01, rotation: [0, -Math.PI / 2, 0], color: "#EF4444" },
      },
    ],
  },
  // Navio a vapor: casco (silhueta), convés, cabine e 2 chaminés
  navio_vapor: {
    color: "#1F2937",
    height: 2.4,
    parts: [
      { kind: "extrude", outline: [[-2.2, 0.75], [2.5, 0.75], [2.0, 0], [-1.9, 0]], depth: 1.1, bevel: 0.04 },
      { kind: "box", size: [4.3, 0.08, 1.05], offset: [0, 0.78, 0], color: "#8A5A30" },
      { kind: "box", size: [1.6, 0.5, 0.8], offset: [-0.3, 1.07, 0], color: "#F4EFE6" },
      { kind: "array", count: 2, step: [1.0, 0, 0], offset: [-0.6, 1.75, 0], of: { kind: "cylinder", radiusTop: 0.2, radiusBottom: 0.22, height: 1.0, color: "#EF4444" } },
      { kind: "array", count: 2, step: [1.0, 0, 0], offset: [-0.6, 2.22, 0], of: { kind: "cylinder", radiusTop: 0.21, radiusBottom: 0.21, height: 0.14, color: "#0D1117" } },
      { kind: "array", count: 5, step: [0.32, 0, 0], offset: [-0.95, 1.1, 0.41], of: { kind: "cylinder", radiusTop: 0.07, radiusBottom: 0.07, height: 0.03, rotation: [Math.PI / 2, 0, 0], color: "#06B6D4" } },
    ],
  },
  // Ponte pênsil: tabuleiro, 2 torres, cabos principais (curvas) e pendurais
  ponte_suspensa: {
    color: "#C2410C",
    height: 3.2,
    parts: [
      { kind: "box", size: [8, 0.16, 0.9], offset: [0, 0.9, 0], color: "#4B5563" },
      ...[-2, 2].map((x) => ({ kind: "lattice", bottom: [0.35, 1.0], top: [0.25, 0.9], height: 3.2, levels: 6, bar: 0.07, braces: "z", offset: [x, 0, 0] })),
      ...[-0.45, 0.45].map((z) => ({
        kind: "tube",
        radius: 0.03,
        points: [[-4, 1.6, z], [-2, 3.15, z], [-1, 1.6, z], [0, 1.15, z], [1, 1.6, z], [2, 3.15, z], [4, 1.6, z]],
      })),
      ...[-0.45, 0.45].map((z) => ({
        kind: "array",
        count: 7,
        step: [0.5, 0, 0],
        offset: [-1.5, 0, z],
        of: { kind: "box", size: [0.015, 0.7, 0.015], offset: [0, 1.3, 0] },
      })),
    ],
  },
  // Prédio genérico com grade de janelas
  predio: {
    color: "#94A3B8",
    height: 4.0,
    parts: [
      { kind: "box", size: [1.6, 4.0, 1.2], offset: [0, 2.0, 0] },
      { kind: "box", size: [1.7, 0.12, 1.3], offset: [0, 4.04, 0], color: "#475569" },
      ...[0.3, 0.75, 1.2].map((x) => ({
        kind: "array",
        count: 7,
        step: [0, 0.5, 0],
        offset: [x - 0.75, 0.6, 0.61],
        of: { kind: "box", size: [0.28, 0.3, 0.03], color: "#FDE68A" },
      })),
    ],
  },
  // Moinho de vento: torre afunilada, telhado cônico e 4 pás
  moinho: {
    color: "#F4EFE6",
    height: 3.9,
    parts: [
      { kind: "lathe", profile: [[0.75, 0], [0.5, 2.4], [0, 2.4]], sides: 8 },
      { kind: "cylinder", radiusTop: 0, radiusBottom: 0.62, height: 0.65, offset: [0, 2.72, 0], color: "#8A5A30", sides: 8 },
      { kind: "cylinder", radiusTop: 0.08, radiusBottom: 0.08, height: 0.4, offset: [0, 2.35, 0.6], rotation: [Math.PI / 2, 0, 0], color: "#5B4636" },
      {
        kind: "array",
        count: 4,
        radial: 0,
        offset: [0, 2.35, 0.8],
        rotation: [Math.PI / 2, 0, 0],
        of: { kind: "box", size: [0.28, 0.04, 1.5], offset: [0.1, 0, 0.8], color: "#E7D8B9" },
      },
    ],
  },
};

const Parts = z.array(ShapePart);
const CACHE = new Map<Kind, { color: string; height: number; parts: z.infer<typeof Parts> }>();

export function landmarkParts(kind: Kind) {
  let v = CACHE.get(kind);
  if (!v) {
    const r = RAW[kind];
    v = { color: r.color, height: r.height, parts: Parts.parse(r.parts) };
    CACHE.set(kind, v);
  }
  return v;
}

/** Catálogo para as skills/QA: nome → altura aproximada (m, scale 1) e cor principal. */
export const LANDMARK_INFO = Object.fromEntries(Object.entries(RAW).map(([k, v]) => [k, { height: v.height, color: v.color }]));
