/**
 * Ocupação da tela e resolução de sobreposições.
 *
 * Calcula, em coordenadas normalizadas (0–1), onde estão os personagens em cada cena
 * (projeção 3D da câmera ou posição fixa do explicador 2D nos B-rolls), a faixa da
 * legenda, o topo reservado (selo editorial + rótulo/crédito do B-roll) e a caixa
 * estimada de cada gráfico/carimbo. `resolveLayout` move gráficos, carimbos e legenda
 * para não ficarem na frente do personagem nem uns sobre os outros. O mesmo resultado
 * é usado no render (CamadaExtraShort) e no validador (avisos do que não teve solução).
 */
import { PerspectiveCamera, Vector3 } from "three";
import type { GraphicSpec, Scene, StampSpec, StoryboardSpec } from "../schema/storyboard.types";
import { cameraAt } from "../components/world/CameraRig";
import { floorHeightAt } from "../components/world/floor";
import { sourceLine } from "../lib/sourceSite";
import { uiScale } from "../theme/uiScale";

export interface Rect {
  x0: number;
  y0: number;
  x1: number;
  y1: number;
}

export interface CaptionSlot {
  startMs: number;
  endMs: number;
  /** centro horizontal e vertical normalizados + largura máxima normalizada */
  cx: number;
  cy: number;
  maxW: number;
}

export interface ResolvedLayout {
  graphics: GraphicSpec[];
  stamps: StampSpec[];
  captionSlots: CaptionSlot[];
  /** intervalos em que o explicador 2D do B-roll sai de cena para dar lugar a um gráfico grande */
  hostHide: { sceneId: string; startMs: number; endMs: number }[];
  /** selo editorial / rótulo da foto que saem enquanto um gráfico ocupa o lugar deles */
  topHide: { what: "badge" | "label"; sceneId: string; startMs: number; endMs: number }[];
  /** o que foi movido automaticamente */
  moves: string[];
  /** conflitos que não tiveram solução automática */
  conflicts: string[];
  /** caixas usadas (para o overlay de depuração) */
  debug: { kind: string; rect: Rect; startMs: number; endMs: number }[];
}

const dims = (sb: StoryboardSpec) => (sb.format === "vertical" ? { W: 1080, H: 1920 } : { W: 1920, H: 1080 });

export const intersects = (a: Rect, b: Rect, pad = 0) =>
  a.x0 < b.x1 + pad && a.x1 > b.x0 - pad && a.y0 < b.y1 + pad && a.y1 > b.y0 - pad;

const union = (rs: Rect[]): Rect | null =>
  rs.length === 0
    ? null
    : rs.reduce((u, r) => ({ x0: Math.min(u.x0, r.x0), y0: Math.min(u.y0, r.y0), x1: Math.max(u.x1, r.x1), y1: Math.max(u.y1, r.y1) }));

const fmt = (ms: number) => `${(ms / 1000).toFixed(1)}s`;

// ── Zonas fixas ────────────────────────────────────────────────────────────────

/** Selo editorial "[ + HISTÓRIA ]" no canto superior esquerdo (fica o vídeo todo). */
export function badgeRect(sb: StoryboardSpec): Rect {
  const { W, H } = dims(sb);
  const top = sb.format === "vertical" ? 180 : 80;
  const left = sb.format === "vertical" ? 60 : 120;
  return { x0: left / W, y0: top / H, x1: (left + 380) / W, y1: (top + 70) / H };
}

/** Rótulo técnico da foto, logo abaixo do selo (só nas cenas de B-roll). */
export function brollLabelRect(sb: StoryboardSpec, scene: Scene): Rect | null {
  if (scene.sceneType === "three_3d") return null;
  const { W, H } = dims(sb);
  const top = (sb.format === "vertical" ? 180 : 80) + 84;
  const left = sb.format === "vertical" ? 60 : 120;
  const wPx = Math.min(W - left - 40, scene.label.length * 25 + 40);
  return { x0: left / W, y0: top / H, x1: (left + wPx) / W, y1: (top + 62) / H };
}

/** Linha discreta "Fonte: site" embaixo da foto (à direita, logo acima da faixa da legenda). */
export function brollSourceRect(sb: StoryboardSpec, scene: Scene): Rect | null {
  if (scene.sceneType === "three_3d") return null;
  const { W, H } = dims(sb);
  const right = W - (sb.format === "vertical" ? 160 : 120);
  const capTop = defaultCaptionY(sb) - CAPTION_HALF;
  const wPx = Math.min(right - 60, sourceLine(scene.credit).length * 14 + 24);
  return { x0: (right - wPx) / W, y0: capTop - 110 / H, x1: right / W, y1: capTop };
}

/** Faixa padrão da legenda (centro ~70% da altura no vertical; rodapé na paisagem). */
export function defaultCaptionY(sb: StoryboardSpec) {
  const { H } = dims(sb);
  if (sb.format === "horizontal") return (H - 140 - 10) / H; // paisagem: rodapé (igual a safeZones.captionCenterY)
  return Math.min(Math.round(H * 0.7), H - 340 - 90) / H;
}
const CAPTION_HALF = 0.042; // meia altura de uma linha de legenda (fonte 8,2% da largura)
const captionRect = (cx: number, cy: number, maxW: number): Rect => ({ x0: cx - maxW / 2, y0: cy - CAPTION_HALF, x1: cx + maxW / 2, y1: cy + CAPTION_HALF });

// ── Personagens ────────────────────────────────────────────────────────────────

/** Caixa (união ao longo da cena) de cada personagem visível na cena. */
export function characterRects(sb: StoryboardSpec, scene: Scene): Rect[] {
  const { W, H } = dims(sb);
  if (scene.sceneType !== "three_3d") {
    const left = sb.format === "vertical" ? 60 : 120;
    if (scene.hostOverlay) {
      const o = scene.hostOverlay;
      const hPx = Math.round((o.display === "expression" ? 320 : 440) * o.scale);
      const wPx = o.display === "expression" ? hPx : (hPx * 512) / 640;
      const bottom = o.corner === "bottom-left" ? 0.67 : 0.37;
      return [{ x0: (left - 24) / W, y0: bottom - hPx / H, x1: (left - 24 + wPx) / W, y1: bottom }];
    }
    if (scene.sceneType === "hybrid_pip") {
      const bottom = scene.pip.corner === "bottom-left" ? 0.66 : 0.36;
      return [{ x0: (left - 30) / W, y0: bottom - 430 / H, x1: (left - 30 + 280) / W, y1: bottom }];
    }
    return [];
  }

  const cam = new PerspectiveCamera(45, W / H, 0.1, 400);
  const out: Rect[] = [];
  for (const c of scene.characters) {
    const isHost = c.species === "host" || c.hostVariant !== undefined;
    const close = isHost && c.closeUpExpression;
    const planeH = (close ? 1.75 : isHost ? 2.15 : 1.7) * c.scale;
    const ratio = close ? 0.9 : isHost ? 0.72 : 0.62; // largura útil do desenho / altura
    const rs: Rect[] = [];
    for (const f of [0, 0.25, 0.5, 0.75, 1]) {
      const ms = Math.round(scene.startMs + (scene.endMs - scene.startMs) * f);
      const st = cameraAt(scene.camera, ms);
      cam.fov = st.fov;
      cam.position.set(...st.position);
      cam.lookAt(new Vector3(...st.lookAt));
      cam.updateProjectionMatrix();
      cam.updateMatrixWorld();
      const p = c.moveTo ? c.position.map((v, i) => v + (c.moveTo![i] - v) * f) : [...c.position];
      p[1] = Math.max(p[1], floorHeightAt(scene.setting, p[0], p[2]));
      const feet = new Vector3(p[0], p[1], p[2]).project(cam);
      const head = new Vector3(p[0], p[1] + planeH * (isHost && !close ? 0.96 : 1), p[2]).project(cam);
      if (feet.z > 1 || head.z > 1) continue;
      const fy = (1 - feet.y) / 2;
      const hy = (1 - head.y) / 2;
      const cx = (feet.x + 1) / 2;
      const hPx = (fy - hy) * H;
      const halfW = (hPx * ratio) / 2 / W;
      const r = { x0: cx - halfW, y0: hy, x1: cx + halfW, y1: fy };
      if (r.x1 < 0 || r.x0 > 1 || r.y1 < 0 || r.y0 > 1) continue;
      rs.push({ x0: Math.max(0, r.x0), y0: Math.max(0, r.y0), x1: Math.min(1, r.x1), y1: Math.min(1, r.y1) });
    }
    const u = union(rs);
    if (u && (u.x1 - u.x0) * (u.y1 - u.y0) > 0.002) out.push(u);
  }
  return out;
}

// ── Gráficos e carimbos ────────────────────────────────────────────────────────

const lines = (text: string, charPx: number, maxPx: number) => Math.max(1, Math.ceil((text.length * charPx) / maxPx));

/** Largura/altura estimadas (px no 1080x1920) de cada gráfico, a partir do desenho em MotionGraphics. */
export function graphicSize(g: GraphicSpec): { w: number; h: number } {
  switch (g.kind) {
    case "year_counter": {
      const d = Math.max(String(g.from).length, String(g.to).length);
      const w = d * 160 + 20;
      return { w, h: 210 + (g.label ? lines(g.label, 30, Math.max(w, 560)) * 62 : 0) };
    }
    case "title_card":
      return { w: Math.min(960, g.title.length * 62 + 100), h: 190 + (g.subtitle ? 70 : 0) };
    case "line_draw": {
      const w = g.width * 1080;
      return { w, h: (w * g.viewBox[1]) / g.viewBox[0] + (g.title ? 56 : 0) + 50 };
    }
    case "volume":
      return { w: 900, h: 150 };
    case "mix_bar":
      return { w: 900, h: 260 + (g.title ? 60 : 0) };
    case "stat":
      return { w: 720, h: 250 };
    case "bars":
      return { w: 900, h: 70 + (g.title ? 70 : 0) + g.items.length * 82 };
    case "callout":
      return { w: g.text.length * 28 + 70, h: 96 };
    case "flow_nodes":
      return { w: 830, h: 130 + (g.title ? 52 : 0) };
    case "before_after":
      return { w: 900, h: 300 };
    case "chart_morph":
      return { w: 900, h: 640 };
    case "pattern_grid":
      return { w: 720, h: 740 };
    case "layer_stack":
      return { w: 700, h: 120 + g.layers.length * 112 };
    default:
      return { w: 900, h: 300 };
  }
}

export function graphicRect(sb: StoryboardSpec, g: GraphicSpec, y = g.y, cx = g.kind === "callout" ? 0.5 : (g.cx ?? 0.5)): Rect {
  const { W, H } = dims(sb);
  const sx = uiScale(W, H);
  const { w, h } = graphicSize(g);
  if (g.kind === "callout") {
    // caixa do rótulo começa 120px ao lado do alvo
    const lx = g.x * W + (g.side === "right" ? 120 : -120) * sx;
    const x0 = g.side === "right" ? lx : lx - w * sx;
    return { x0: x0 / W, y0: y - (h * sx) / 2 / H, x1: (x0 + w * sx) / W, y1: y + (h * sx) / 2 / H };
  }
  return { x0: cx - (w * sx) / 2 / W, y0: y - (h * sx) / 2 / H, x1: cx + (w * sx) / 2 / W, y1: y + (h * sx) / 2 / H };
}

export function stampRect(sb: StoryboardSpec, s: StampSpec, y = s.y, x = s.x): Rect {
  const { W, H } = dims(sb);
  const w = (s.text.length * s.size * 0.62 + 60) / W;
  const h = (s.size * 1.45 + Math.abs(s.rotation) * 3) / H;
  return { x0: x - w / 2, y0: y - h / 2, x1: x + w / 2, y1: y + h / 2 };
}

// ── Resolução ──────────────────────────────────────────────────────────────────

const overlapsTime = (a0: number, a1: number, b0: number, b1: number) => a0 < b1 && b0 < a1;

/**
 * Procura a posição livre (x, y) mais próxima da pedida: primeiro só na vertical, depois
 * também deslizando para os lados (sem sair da área segura). null = não há lugar.
 */
function searchXY(
  ox: number,
  oy: number,
  lo: number,
  hi: number,
  rectAt: (x: number, y: number) => Rect,
  blocked: Rect[],
  pad: number,
  xRange: [number, number] | null,
): { x: number; y: number } | null {
  const free = (x: number, y: number) => {
    const r = rectAt(x, y);
    return r.y0 >= 0.04 && r.y1 <= 0.86 && r.x0 >= -0.001 && r.x1 <= 1.001 && !blocked.some((b) => intersects(r, b, pad));
  };
  const cands: { x: number; y: number; d: number }[] = [];
  const xs: number[] = [ox];
  if (xRange) for (let x = xRange[0]; x <= xRange[1] + 1e-9; x += 0.01) xs.push(Math.round(x * 1000) / 1000);
  for (const x of xs)
    for (let y = lo; y <= hi + 1e-9; y += 0.005) cands.push({ x, y: Math.round(y * 1000) / 1000, d: Math.abs(y - oy) + Math.abs(x - ox) * 0.8 });
  cands.sort((a, b) => a.d - b.d);
  if (free(ox, oy)) return { x: ox, y: oy };
  for (const c of cands) if (free(c.x, c.y)) return { x: c.x, y: c.y };
  return null;
}

export function resolveLayout(sb: StoryboardSpec): ResolvedLayout {
  const moves: string[] = [];
  const conflicts: string[] = [];
  const debug: ResolvedLayout["debug"] = [];
  const hostHide: ResolvedLayout["hostHide"] = [];
  const topHide: ResolvedLayout["topHide"] = [];
  const badge = badgeRect(sb);
  const capY = defaultCaptionY(sb);
  const safeL = sb.format === "vertical" ? 60 / 1080 : 120 / 1920;
  const safeR = sb.format === "vertical" ? 1 - 160 / 1080 : 1 - 120 / 1920;
  const safeB = sb.format === "vertical" ? 1 - 340 / 1920 : 1 - 140 / 1080;
  const fullW = safeR - safeL;

  const sceneInfo = sb.scenes.map((sc) => ({ sc, chars: characterRects(sb, sc), label: brollLabelRect(sb, sc), source: brollSourceRect(sb, sc) }));
  for (const { sc, chars, label } of sceneInfo) {
    for (const r of chars) debug.push({ kind: "personagem", rect: r, startMs: sc.startMs, endMs: sc.endMs });
    if (label) debug.push({ kind: "rótulo", rect: label, startMs: sc.startMs, endMs: sc.endMs });
  }
  debug.push({ kind: "selo", rect: badge, startMs: 0, endMs: sb.durationMs });

  // 1) Legenda: desvia do personagem (para o lado livre; senão abaixo dos pés; senão acima da cabeça)
  const captionSlots: CaptionSlot[] = [];
  for (const { sc, chars } of sceneInfo) {
    let slot: CaptionSlot = { startMs: sc.startMs, endMs: sc.endMs, cx: safeL + fullW / 2, cy: capY, maxW: fullW };
    const band = captionRect(slot.cx, slot.cy, fullW * 0.62); // páginas de 1–3 palavras ocupam ~60% da largura
    const hits = chars.filter((r) => intersects(band, r, 0.01));
    if (hits.length > 0) {
      const u = union(hits)!;
      const leftW = u.x0 - 0.02 - safeL;
      const rightW = safeR - (u.x1 + 0.02);
      // gráficos/carimbos pedidos para esta cena também contam (a legenda não pode cair em cima deles)
      const others: Rect[] = [
        ...sb.graphics.filter((g) => overlapsTime(g.startMs, g.endMs, sc.startMs, sc.endMs)).map((g) => graphicRect(sb, g)),
        ...sb.stamps.filter((st) => st.atMs >= sc.startMs && st.atMs < sc.endMs).map((st) => stampRect(sb, st)),
      ];
      const ok = (cx: number, cy: number, w: number) => {
        const r = captionRect(cx, cy, w);
        return !chars.some((c) => intersects(r, c, 0.005)) && !others.some((o) => intersects(r, o, 0.005));
      };
      const candidates: [number, number, number][] = [];
      if (rightW >= 0.32) candidates.push([u.x1 + 0.02 + rightW / 2, capY, rightW]);
      if (leftW >= 0.32) candidates.push([safeL + leftW / 2, capY, leftW]);
      const below = u.y1 + CAPTION_HALF + 0.01;
      if (below <= Math.min(0.8, safeB - 0.02)) candidates.push([slot.cx, below, fullW]);
      const above = u.y0 - CAPTION_HALF - 0.01;
      if (above >= 0.2) candidates.push([slot.cx, above, fullW]);
      const pick = candidates.find(([cx, cy, w]) => ok(cx, cy, Math.min(w, fullW * 0.62)));
      if (pick) {
        slot = { ...slot, cx: pick[0], cy: pick[1], maxW: pick[2] };
        moves.push(`${sc.id}: legenda desviada do personagem (centro ${(slot.cx * 100).toFixed(0)}% × ${(slot.cy * 100).toFixed(0)}%)`);
      } else {
        conflicts.push(`${sc.id}: legenda em cima do personagem e sem espaço livre — enquadre o personagem num lado do quadro ou mais acima`);
      }
    }
    captionSlots.push(slot);
    debug.push({ kind: "legenda", rect: captionRect(slot.cx, slot.cy, Math.min(slot.maxW, fullW * 0.62)), startMs: sc.startMs, endMs: sc.endMs });
  }

  type Tagged = { rect: Rect; tag: "char" | "brollHost" | "top" | "caption" | "placed"; sceneId?: string };
  const blockersAt = (t0: number, t1: number): Tagged[] => {
    const rs: Tagged[] = [{ rect: badge, tag: "top", sceneId: "__badge" }];
    for (const { sc, chars, label, source } of sceneInfo) {
      if (!overlapsTime(t0, t1, sc.startMs, sc.endMs)) continue;
      if (source) rs.push({ rect: source, tag: "caption", sceneId: sc.id });
      const broll = sc.sceneType !== "three_3d";
      for (const c of chars) rs.push({ rect: c, tag: broll ? "brollHost" : "char", sceneId: sc.id });
      if (label) rs.push({ rect: label, tag: "top", sceneId: sc.id });
    }
    for (const s of captionSlots)
      if (overlapsTime(t0, t1, s.startMs, s.endMs)) rs.push({ rect: captionRect(s.cx, s.cy, Math.min(s.maxW, fullW * 0.62)), tag: "caption" });
    for (const p of placed) if (overlapsTime(t0, t1, p.startMs, p.endMs)) rs.push({ rect: p.rect, tag: "placed" });
    return rs;
  };
  const placed: { rect: Rect; startMs: number; endMs: number }[] = [];

  /**
   * Encaixa um elemento. Ordem de tentativas:
   *  1) lugar livre de tudo;  2) selo/rótulo do topo cedem (somem enquanto o elemento aparece);
   *  3) explicador 2D do B-roll sai de cena;  4) o elemento menos sobreposto possível (aviso).
   */
  const place = (
    name: string,
    t0: number,
    t1: number,
    ox: number,
    oy: number,
    lo: number,
    hi: number,
    rectAt: (x: number, y: number) => Rect,
    xr: [number, number] | null,
    pad: number,
  ) => {
    const all = blockersAt(t0, t1);
    const tries: { skip: Set<Tagged["tag"]>; note?: string }[] = [
      { skip: new Set() },
      { skip: new Set(["top"]) },
      { skip: new Set(["top", "brollHost"]) },
    ];
    for (const tr of tries) {
      const blocked = all.filter((b) => !tr.skip.has(b.tag)).map((b) => b.rect);
      const pos = searchXY(ox, oy, lo, hi, rectAt, blocked, pad, xr);
      if (!pos) continue;
      const r = rectAt(pos.x, pos.y);
      for (const b of all) {
        if (!tr.skip.has(b.tag) || !intersects(r, b.rect, pad)) continue;
        if (b.tag === "top") {
          topHide.push({ what: b.sceneId === "__badge" ? "badge" : "label", sceneId: b.sceneId!, startMs: t0, endMs: t1 });
          moves.push(`${name}: ${b.sceneId === "__badge" ? "selo editorial" : "rótulo/crédito da foto"} sai enquanto ele aparece`);
        }
        if (b.tag === "brollHost") {
          const sc = sb.scenes.find((x) => x.id === b.sceneId)!;
          hostHide.push({ sceneId: sc.id, startMs: Math.max(sc.startMs, t0), endMs: Math.min(sc.endMs, t1) });
          moves.push(`${name}: sem espaço ao lado do explicador — ele sai de cena enquanto o gráfico aparece`);
        }
      }
      if (Math.abs(pos.x - ox) > 0.001 || Math.abs(pos.y - oy) > 0.001)
        moves.push(`${name}: (${ox}, ${oy}) → (${pos.x}, ${pos.y})`);
      return { pos, ok: true };
    }
    // sem lugar livre: menor sobreposição com personagens (peso 4), legenda (2) e o resto (1)
    let best = { x: ox, y: oy }, bestCost = Infinity;
    const area = (a: Rect, b: Rect) => Math.max(0, Math.min(a.x1, b.x1) - Math.max(a.x0, b.x0)) * Math.max(0, Math.min(a.y1, b.y1) - Math.max(a.y0, b.y0));
    const xs = xr ? Array.from({ length: Math.floor((xr[1] - xr[0]) / 0.02) + 1 }, (_, k) => xr[0] + k * 0.02) : [ox];
    for (const x of xs)
      for (let y = lo; y <= hi; y += 0.01) {
        const r = rectAt(x, y);
        const cost = all.reduce((c, b) => c + area(r, b.rect) * (b.tag === "char" ? 4 : b.tag === "caption" ? 2 : b.tag === "top" || b.tag === "brollHost" ? 0 : 1), 0) + Math.abs(y - oy) * 0.001;
        if (cost < bestCost) (bestCost = cost), (best = { x: Math.round(x * 1000) / 1000, y: Math.round(y * 1000) / 1000 });
      }
    const rb = rectAt(best.x, best.y);
    for (const b of all) {
      if (!intersects(rb, b.rect, pad)) continue;
      if (b.tag === "top") topHide.push({ what: b.sceneId === "__badge" ? "badge" : "label", sceneId: b.sceneId!, startMs: t0, endMs: t1 });
      if (b.tag === "brollHost") {
        const sc = sb.scenes.find((x) => x.id === b.sceneId)!;
        hostHide.push({ sceneId: sc.id, startMs: Math.max(sc.startMs, t0), endMs: Math.min(sc.endMs, t1) });
      }
    }
    conflicts.push(`${name}: não há posição livre (personagem/legenda/outros elementos) — reduza, mude o tempo ou reenquadre`);
    return { pos: best, ok: false };
  };

  // 2) Gráficos (por ordem de entrada)
  const graphics = [...sb.graphics]
    .map((g, i) => ({ g, i }))
    .sort((a, b) => a.g.startMs - b.g.startMs)
    .map(({ g, i }) => {
      const gw = graphicRect(sb, g, g.y, 0.5);
      const half = (gw.x1 - gw.x0) / 2;
      const xr: [number, number] | null = g.kind === "callout" || half * 2 >= fullW ? null : [safeL + half, safeR - half];
      const ox = g.kind === "callout" ? 0.5 : (g.cx ?? 0.5);
      const at = (xx: number, yy: number) => graphicRect(sb, g, yy, xx);
      const { pos } = place(`${g.kind} @ ${fmt(g.startMs)}`, g.startMs, g.endMs, ox, g.y, 0.08, 0.72, at, xr, 0.012);
      const rect = at(pos.x, pos.y);
      placed.push({ rect, startMs: g.startMs, endMs: g.endMs });
      debug.push({ kind: g.kind, rect, startMs: g.startMs, endMs: g.endMs });
      return { i, g: (g.kind === "callout" ? { ...g, y: pos.y } : { ...g, y: pos.y, cx: pos.x }) as GraphicSpec };
    })
    .sort((a, b) => a.i - b.i)
    .map((x) => x.g);

  // 3) Carimbos: mesmo critério; se não couber, encolhe até 70% antes de desistir
  const stamps = sb.stamps.map((s0) => {
    const sc = sb.scenes.find((c) => s0.atMs >= c.startMs && s0.atMs < c.endMs);
    const endMs = s0.toMs ?? sc?.endMs ?? s0.atMs + 1500;
    let result: { s: StampSpec; pos: { x: number; y: number } } | null = null;
    for (const k of [1, 0.85, 0.7]) {
      const s = { ...s0, size: Math.max(40, Math.round(s0.size * k)) };
      const sw = stampRect(sb, s, s.y, 0.5);
      const half = (sw.x1 - sw.x0) / 2;
      const xr: [number, number] | null = half * 2 >= fullW ? null : [safeL + half, safeR - half];
      const nConf = conflicts.length;
      const r = place(`carimbo "${s.text}" @ ${fmt(s.atMs)}`, s.atMs, endMs, s.x, s.y, 0.12, 0.66, (xx, yy) => stampRect(sb, s, yy, xx), xr, 0.008);
      if (r.ok || k === 0.7) {
        result = { s, pos: r.pos };
        if (r.ok && k < 1) moves.push(`carimbo "${s.text}": tamanho ${s0.size} → ${s.size} para caber`);
        break;
      }
      conflicts.length = nConf; // tenta de novo menor
    }
    const { s, pos } = result!;
    const rect = stampRect(sb, s, pos.y, pos.x);
    placed.push({ rect, startMs: s.atMs, endMs });
    debug.push({ kind: "carimbo", rect, startMs: s.atMs, endMs });
    return { ...s, x: pos.x, y: pos.y };
  });

  return { graphics, stamps, captionSlots, hostHide, topHide, moves, conflicts, debug };
}
