/**
 * Motion graphics 2D, terceira leva (2/2): transições, comparações, explicação e fundos.
 * Mesma regra de motion.tsx: `t` = ms desde a entrada, tudo determinístico. Guia: docs/motion-graphics.md.
 */
import { type ReactNode, useId } from "react";
import { AbsoluteFill, random, useVideoConfig } from "remotion";
import { inOut, mix, outCubic, prog, span } from "../../lib/globo";
import { colors, fonts } from "../../theme/tokens";
import { cabendo, num, outBack, titulo } from "./motion";

type XY = [number, number];
const D = Math.PI / 180;

/* ---------- transições ---------- */
export type TipoTransicao = "liquido" | "faixas" | "diagonal" | "quadrados" | "circulos" | "iris" | "leque" | "queima";
/** forma que cobre a tela: e = quanto entrou, s = quanto já saiu (0–1) */
const forma = (tipo: TipoTransicao, w: number, h: number, e: number, s: number): string => {
  const cx = w / 2, cy = h / 2, R = Math.hypot(cx, cy) * 1.02, circ = (x: number, y: number, r: number) => `M${x - r} ${y}a${r} ${r} 0 1 0 ${2 * r} 0a${r} ${r} 0 1 0 ${-2 * r} 0Z`;
  if (tipo === "liquido") {
    const N = 9, borda = (k: number, sem: string, dir: number) => { // borda que escorre em dedos
      const A = w * 0.17 * Math.sin(Math.PI * Math.min(1, k * 1.05)), x = mix(-w * 0.22, w * 1.22, k), p = Array.from({ length: N + 1 }, (_, i): XY => [x + (i % 2 ? 1 : -1) * A * (0.45 + random(sem + i)), (i / N) * h]), q = dir > 0 ? p : [...p].reverse();
      return q.slice(1).map((b, i) => { const a = q[i], m = (a[1] + b[1]) / 2; return `C${a[0]} ${m} ${b[0]} ${m} ${b[0]} ${b[1]}`; }).reduce((d, c, i) => (i ? d + c : `${q[0][0]} ${q[0][1]}${c}`), "");
    };
    const gotas = [e < 1 ? e : 0, 0].map((k) => k > 0.04 ? Array.from({ length: 9 }, (_, i) => { const r = h * 0.022 * (0.5 + random(`gr${i}`)) * Math.sin(Math.PI * k); return circ(mix(-w * 0.22, w * 1.22, k) + w * (0.17 + random(`gx${i}`) * 0.16), random(`gy${i}`) * h, r); }).join("") : "").join("");
    return `M${borda(s, "s", 1)}L${borda(e, "e", -1)}Z${gotas}`;
  }
  if (tipo === "faixas") { const n = Math.max(5, Math.round(h / 130)), a = h / n + 1; return Array.from({ length: n }, (_, i) => { const at = (i / n) * 0.45, x2 = inOut(prog(e, at, at + 0.55)) * (w + a), x1 = inOut(prog(s, at, at + 0.55)) * (w + a) - a; return x2 - x1 < a ? "" : `M${x1} ${(i * h) / n}H${x2 - a / 2}a${a / 2} ${a / 2} 0 0 1 0 ${a}H${x1}Z`; }).join(""); }
  if (tipo === "diagonal") { const n = 8, L = w + h, p = L / n; return Array.from({ length: n }, (_, i) => { const a = i * p + p * inOut(prog(s, i * 0.05, i * 0.05 + 0.6)), b = i * p + (p + 1.5) * inOut(prog(e, i * 0.05, i * 0.05 + 0.6)); return b <= a ? "" : `M${a} 0H${b}L${b - h} ${h}H${a - h}Z`; }).join(""); }
  if (tipo === "quadrados") { const c = Math.round(w / 180), l = Math.round(h / 180), a = w / c, b = h / l; return Array.from({ length: c * l }, (_, i) => { const at = random(`q${i}`) * 0.45, k = inOut(prog(e, at, at + 0.55)) * (1 - inOut(prog(s, at, at + 0.55))), x = ((i % c) + 0.5) * a, y = (Math.floor(i / c) + 0.5) * b, m = (a / 2 + 1) * k, n = (b / 2 + 1) * k; return k > 0.01 ? `M${x - m} ${y - n}H${x + m}V${y + n}H${x - m}Z` : ""; }).join(""); }
  if (tipo === "circulos") return Array.from({ length: 11 }, (_, i) => { const at = (i / 11) * 0.4, k = inOut(prog(e, at, at + 0.6)) * (1 - inOut(prog(s, at, at + 0.6))), x = ((i * 0.38197) % 1) * w, y = ((i * 0.7236 + 0.2) % 1) * h; return k > 0.01 ? circ(x, y, R * 0.62 * k) : ""; }).join("");
  if (tipo === "iris") return e < 0.01 || s >= 1 ? "" : circ(cx, cy, R * outCubic(e)) + (s > 0 ? `M${cx - R * s} ${cy}a${R * s} ${R * s} 0 1 1 ${2 * R * s} 0a${R * s} ${R * s} 0 1 1 ${-2 * R * s} 0Z` : "");
  if (tipo === "leque") { const a = -90 + s * 360, b = -90 + e * 360; if (b - a < 0.5) return ""; if (b - a > 359.5) return `M0 0H${w}V${h}H0Z`; return `M${cx} ${cy}L${cx + R * Math.cos(a * D)} ${cy + R * Math.sin(a * D)}A${R} ${R} 0 ${b - a > 180 ? 1 : 0} 1 ${cx + R * Math.cos(b * D)} ${cy + R * Math.sin(b * D)}Z`; }
  return "";
};
/** cobre a tela inteira na metade de `durMs`: troque a cena nesse instante. Uma camada por cor, em sequência. */
export const Transicao: React.FC<{ t: number; durMs?: number; tipo: TipoTransicao; cores?: string[] }> = ({ t, durMs = 1100, tipo, cores = [colors.accent, colors.primary] }) => {
  const { width: w, height: h } = useVideoConfig(), k = t / durMs;
  if (k <= 0 || k >= 1) return null;
  if (tipo === "queima") { const f = Math.sin(Math.PI * k); return <AbsoluteFill><AbsoluteFill style={{ background: `radial-gradient(circle at ${mix(0, 100, k)}% 35%, #fff ${f * 55}%, #FFC24A ${f * 85}%, #E2470F ${f * 115}%, transparent ${f * 150}%)`, opacity: Math.min(1, f * 1.6) }} /><AbsoluteFill style={{ background: "#FFF6E0", opacity: prog(f, 0.8, 0.97) }} /></AbsoluteFill>; }
  const n = cores.length;
  return <svg width={w} height={h} style={{ position: "absolute" }}>{cores.map((c, i) => <path key={i} fillRule={tipo === "iris" ? "evenodd" : "nonzero"} d={forma(tipo, w, h, prog(k, i * 0.07, 0.48 - (n - 1 - i) * 0.03), prog(k, 0.52 + (n - 1 - i) * 0.07, 1 - i * 0.05))} fill={c} />)}</svg>;
};

/* ---------- comparar ---------- */

/** antes e depois (ou várias camadas): `cortes[i]` diz onde, de 0 a 1, a camada i dá lugar à i+1 */
export const AntesDepois: React.FC<{ t: number; camadas: { conteudo: ReactNode; rotulo?: string }[]; cortes: ((t: number) => number)[] }> = ({ t, camadas, cortes }) => {
  const { width: w } = useVideoConfig(), c = cortes.map((f) => Math.min(1, Math.max(0, f(t))));
  return (
    <AbsoluteFill style={{ overflow: "hidden" }}>
      {camadas.map((m, i) => { const a = i ? c[i - 1] : 0, b = c[i] ?? 1; return <AbsoluteFill key={i} style={{ clipPath: `inset(0 ${(1 - b) * 100}% 0 ${a * 100}%)` }}>{m.conteudo}{m.rotulo && <div style={{ ...titulo, position: "absolute", top: 36, left: a * w + 34, fontSize: 34, padding: "7px 18px", borderRadius: 10, background: "rgba(13,17,23,.78)", color: colors.surface, opacity: prog((b - a) * w, 210, 270) }}>{m.rotulo}</div>}</AbsoluteFill>; })}
      {c.map((x, i) => <div key={i} style={{ position: "absolute", left: `${x * 100}%`, top: 0, bottom: 0, width: 5, marginLeft: -2.5, background: colors.surface, boxShadow: "0 0 22px rgba(0,0,0,.6)" }}><svg width={68} height={68} viewBox="-34 -34 68 68" style={{ position: "absolute", left: -31, top: `${50 + i * 9}%` }}><circle r={31} fill={colors.surface} /><path d="M-9 -10L-19 0L-9 10M9 -10L19 0L9 10" fill="none" stroke={colors.primary} strokeWidth={5} strokeLinecap="round" strokeLinejoin="round" /></svg></div>)}
    </AbsoluteFill>
  );
};

/** silhuetas em caixa de 100 de altura, base em y = 0 */
export const SILHUETAS = {
  pessoa: { d: "M-9 -90a9 9 0 1 0 18 0a9 9 0 1 0 -18 0ZM-8 -78H8Q16 -78 17.5 -69L21 -42Q21 -37 17.5 -37T13 -41L11 -60V-5Q11 0 6.5 0T1.5 -5L1 -38H-1L-1.5 -5Q-2 0 -6.5 0T-11 -5V-60L-13 -41Q-14 -37 -17.5 -37T-21 -42L-17.5 -69Q-16 -78 -8 -78Z", l: 42 },
  cristo: { d: "M-9 0V-20H-6V-72L-38 -75V-82L-7 -86V-90A6.5 6.5 0 1 1 7 -90V-86L38 -82V-75L6 -72V-20H9V0Z", l: 78 },
  torre: { d: "M-8 0V-66H-10V-78H-7L0 -100L7 -78H10V-66H8V0Z", l: 22 },
  eiffel: { d: "M-20 0Q-7 -32 -3 -78V-84H-1L0 -100L1 -84H3V-78Q7 -32 20 0H11Q0 -22 -11 0ZM-9 -26H9V-30H-9Z", l: 42 },
  arranhaceu: { d: "M-13 0V-28H-10V-45H-7V-62H-4.5V-78H-2.5V-88H-1L0 -100L1 -88H2.5V-78H4.5V-54H7V-36H10V-18H13V0Z", l: 28 },
  bloco: { d: "M-14 0V-100H14V0Z", l: 30 },
} as const;
/** alturas reais lado a lado: a câmera se afasta quando chega algo maior */
export const CompararTamanho: React.FC<{ t: number; itens: { nome: string; metros: number; forma: keyof typeof SILHUETAS; emMs: number; cor?: string }[] }> = ({ t, itens }) => {
  const { width: w, height: h } = useVideoConfig(), chao = h * 0.84, util = h * 0.6;
  const larg = itens.map((i) => (SILHUETAS[i.forma].l / 100) * i.metros), xs: number[] = [];
  itens.forEach((it, i) => xs.push(i ? xs[i - 1] + larg[i - 1] / 2 + larg[i] / 2 + it.metros * 0.26 : 0));
  const { a, b, t: k } = span(itens.flatMap((it, i) => { const c = { z: Math.log(Math.min(util / it.metros, (w * 0.5) / larg[i])), x: xs[i] }, prox = itens[i + 1], em = it.emMs + (i ? 420 : 0); return [{ atMs: em, ...c }, ...(prox ? [{ atMs: Math.max(em + 1, prox.emMs - 200), ...c }] : [])]; }), t);
  const S = Math.exp(mix(a.z, b.z, k)), foco = mix(a.x, b.x, k), px = (x: number) => w * 0.6 + (x - foco) * S;
  return (
    <AbsoluteFill>
      <svg width={w} height={h} style={{ position: "absolute" }}>
        {[1, 10, 100, 1000].map((p) => { const passo = p * S; return passo > 34 && passo < 420 ? Array.from({ length: Math.floor(chao / passo) }, (_, i) => <path key={`${p}${i}`} d={`M0 ${chao - (i + 1) * passo}H${w}`} stroke={colors.surface} strokeOpacity={0.09} strokeWidth={1.5} />) : null; })}
        <rect y={chao} width={w} height={h} fill="#141A22" /><path d={`M0 ${chao}H${w}`} stroke={colors.surface} strokeWidth={4} />
        {itens.map((it, i) => { const e = i ? outBack(prog(t, it.emMs + 160, it.emMs + 760), 1.1) : outBack(prog(t, 0, 450), 1.2), s = (it.metros / 100) * S * e; return e > 0 && <path key={i} d={SILHUETAS[it.forma].d} transform={`translate(${px(xs[i])} ${chao}) scale(${s})`} fill={it.cor ?? (i % 2 ? colors.secondary : colors.primary)} />; })}
      </svg>
      {itens.map((it, i) => { const H = it.metros * S, prox = itens[i + 1]; return <div key={i} style={{ position: "absolute", left: px(xs[i]), top: chao - H, transform: "translate(-50%,-112%)", textAlign: "center", whiteSpace: "nowrap", color: colors.surface, opacity: prog(t, it.emMs + 420, it.emMs + 700) * (prox ? prog(H, 36, 90) : 1) }}><div style={{ ...titulo, fontSize: 46, lineHeight: 1 }}>{it.metros.toLocaleString("pt-BR")} m</div><div style={{ fontFamily: fonts.body, fontWeight: 500, fontSize: 24, marginTop: 4 }}>{it.nome}</div></div>; })}
    </AbsoluteFill>
  );
};

/** balança de dois pratos; `peso` > 0 desce o lado direito */
const BalancaCru: React.FC<{ t: number; esquerda: ReactNode; direita: ReactNode; pesos: { atMs: number; peso: number }[]; largura?: number; cor?: string }> = ({ t, esquerda, direita, pesos, largura = 820, cor = colors.accent }) => {
  let ang = 0; // cada mudança balança e assenta
  pesos.forEach((p, i) => { const u = t - p.atMs, antes = i ? pesos[i - 1].peso : 0; if (u > 0) ang += (p.peso - antes) * (1 - Math.exp(-u / 420) * Math.cos(u / 190)); });
  ang = Math.max(-1.15, Math.min(1.15, ang)) * 13;
  const B = largura * 0.36, x = Math.cos(ang * D) * B, y = Math.sin(ang * D) * B, H = largura * 0.62, topo = 60, C = largura * 0.2;
  const prato = (l: number, conteudo: ReactNode) => { const px = largura / 2 + l * x, py = topo + l * y; return <div key={l}><svg width={largura} height={H} style={{ position: "absolute", overflow: "visible" }}><path d={`M${px} ${py}L${px - largura * 0.13} ${py + C}M${px} ${py}L${px + largura * 0.13} ${py + C}`} stroke={colors.surface} strokeWidth={3} /><path d={`M${px - largura * 0.15} ${py + C}H${px + largura * 0.15}Q${px} ${py + C + largura * 0.09} ${px - largura * 0.15} ${py + C}Z`} fill={cor} /><circle cx={px} cy={py} r={8} fill={colors.surface} /></svg><div style={{ position: "absolute", left: px, top: py + C, transform: "translate(-50%,-118%)" }}>{conteudo}</div></div>; };
  return (
    <div style={{ position: "relative", width: largura, height: H, opacity: prog(t, 0, 300) }}>
      <svg width={largura} height={H} style={{ position: "absolute", overflow: "visible" }}><path d={`M${largura / 2} ${topo - 22}V${H - 20}`} stroke={cor} strokeWidth={14} strokeLinecap="round" /><path d={`M${largura * 0.36} ${H}Q${largura / 2} ${H - 52} ${largura * 0.64} ${H}Z`} fill={cor} /><path d={`M${largura / 2 - x} ${topo - y}L${largura / 2 + x} ${topo + y}`} stroke={cor} strokeWidth={13} strokeLinecap="round" /><circle cx={largura / 2} cy={topo} r={17} fill={colors.surface} /></svg>
      {prato(-1, esquerda)}{prato(1, direita)}
    </div>
  );
};

/** "x em cada y": bonecos que acendem um a um */
const GenteCru: React.FC<{ t: number; total: number; acesos: number; colunas: number; acendeMs?: number; durMs?: number; corpo?: number; cor?: string }> = ({ t, total, acesos, colunas, acendeMs = 900, durMs = 1200, corpo = 76, cor = colors.primary }) => (
  <div style={{ display: "grid", gridTemplateColumns: `repeat(${colunas}, ${corpo * 0.62}px)`, gap: `${corpo * 0.2}px ${corpo * 0.14}px` }}>
    {Array.from({ length: total }, (_, i) => { const e = outBack(prog(t, i * (700 / total), i * (700 / total) + 260), 2), em = acendeMs + (i / Math.max(1, acesos)) * durMs, on = i < acesos ? prog(t, em, em + 160) : 0; return <svg key={i} width={corpo * 0.62} height={corpo} viewBox="-22 -100 44 101" style={{ transform: `scale(${e * (1 + Math.sin(Math.PI * on) * 0.25)})`, filter: on ? `drop-shadow(0 0 7px ${cor}99)` : undefined }}><path d={SILHUETAS.pessoa.d} fill={on > 0.5 ? cor : "#4A5462"} /></svg>; })}
  </div>
);

/* ---------- por dentro ---------- */

/** lente passeando sobre a cena; `onde(t)` = centro em px */
export const Lupa: React.FC<{ t: number; children: ReactNode; onde: (t: number) => XY; zoom?: number; raio?: number; apaga?: boolean }> = ({ t, children, onde, zoom = 2.1, raio = 150, apaga = true }) => {
  const [x, y] = onde(t), e = outBack(prog(t, 0, 420), 1.4), r = raio * e;
  return (
    <AbsoluteFill style={{ overflow: "hidden" }}>
      <AbsoluteFill style={{ filter: apaga ? `blur(${e * 2.5}px) brightness(${mix(1, 0.5, e)})` : undefined }}>{children}</AbsoluteFill>
      <AbsoluteFill style={{ clipPath: `circle(${Math.max(0, r)}px at ${x}px ${y}px)` }}><AbsoluteFill style={{ transform: `scale(${zoom})`, transformOrigin: `${x}px ${y}px` }}>{children}</AbsoluteFill><AbsoluteFill style={{ background: `radial-gradient(circle ${raio}px at ${x}px ${y}px, transparent 68%, rgba(0,0,0,.42)), radial-gradient(circle ${raio * 0.7}px at ${x - raio * 0.45}px ${y - raio * 0.5}px, rgba(255,255,255,.28), transparent 70%)` }} /></AbsoluteFill>
      <svg width="100%" height="100%" style={{ position: "absolute", overflow: "visible", filter: "drop-shadow(0 18px 20px rgba(0,0,0,.55))" }}><g transform={`translate(${x} ${y}) rotate(${-38 + Math.sin(t / 800) * 5}) scale(${e})`}><rect x={-15} y={raio + 34} width={30} height={raio * 1.05} rx={15} fill="#7A3B1D" /><rect x={-10} y={raio + 4} width={20} height={40} fill="#B9C2CE" /><circle r={raio + 7} fill="none" stroke="#D5DCE5" strokeWidth={15} /><circle r={raio + 14} fill="none" stroke="#5E6875" strokeWidth={3} /></g></svg>
    </AbsoluteFill>
  );
};

/** objeto que se desmonta em camadas; a de índice 0 é a de baixo */
const VistaExplodidaCru: React.FC<{ t: number; camadas: { rotulo: string; cor: string; conteudo?: ReactNode }[]; abreMs?: number; tamanho?: number; vao?: number }> = ({ t, camadas, abreMs = 500, tamanho = 270, vao = 105 }) => {
  const n = camadas.length, k = outBack(prog(t, abreMs, abreMs + 1000), 0.9), g = -45 + Math.sin(t / 2600) * 5, X = 58, ALT = 22;
  return (
    <div style={{ position: "relative", width: 0, height: 0, transform: `translateY(${tamanho * 0.12}px)`, opacity: prog(t, 0, 300) }}>
      <div style={{ position: "absolute", transformStyle: "preserve-3d", transform: `rotateX(${X}deg) rotateZ(${g}deg)` }}>
        {camadas.flatMap((c, i) => { const z = (i - (n - 1) / 2) * mix(ALT + 2, vao, k); return Array.from({ length: 6 }, (_, j) => <div key={`${i}-${j}`} style={{ position: "absolute", left: -tamanho / 2, top: -tamanho / 2, width: tamanho, height: tamanho, borderRadius: tamanho * 0.14, background: j === 5 ? c.cor : `color-mix(in srgb, ${c.cor} ${52 + j * 3}%, #05070B)`, transform: `translateZ(${z + (j * ALT) / 5}px)`, overflow: "hidden", boxShadow: j === 0 ? "0 0 40px rgba(0,0,0,.45)" : undefined }}>{j === 5 && c.conteudo}</div>); })}
      </div>
      {camadas.map((c, i) => { const y = -(i - (n - 1) / 2) * mix(ALT + 2, vao, k) * Math.sin(X * D), l = i % 2 ? -1 : 1, e = inOut(prog(t, abreMs + 700 + i * 160, abreMs + 1050 + i * 160)), a = tamanho * 0.72; return <div key={i} style={{ position: "absolute", top: y - ALT * 0.5, opacity: e }}><div style={{ position: "absolute", left: l > 0 ? a : -a - 110 * e, width: 110 * e, height: 3, background: colors.surface }} /><div style={{ ...titulo, position: "absolute", top: -22, [l > 0 ? "left" : "right"]: a + 124, fontSize: 32, color: colors.surface, whiteSpace: "nowrap" }}>{c.rotulo}</div></div>; })}
    </div>
  );
};

/** descida com medidor. O número é real; a distância na tela não está em escala. */
export const Profundidade: React.FC<{ t: number; paradas: { metros: number; rotulo: string; emMs: number; conteudo?: ReactNode }[]; meio?: "agua" | "terra" }> = ({ t, paradas, meio = "agua" }) => {
  const { width: w, height: h } = useVideoConfig(), { a, b, t: k } = span(paradas.map((p, i) => ({ atMs: p.emMs, i, m: p.metros })), t), pos = mix(a.i, b.i, k), m = mix(a.m, b.m, k), P = h * 0.95, n = paradas.length - 1, f = n ? pos / n : 0;
  const cor = meio === "agua" ? `color-mix(in srgb, #1C8FC4 ${Math.max(0, 100 - f * 230)}%, color-mix(in srgb, #0A3A66 ${Math.min(100, Math.max(0, 130 - f * 130))}%, #02050B))` : `color-mix(in srgb, #8A5A2E ${100 - f * 75}%, #1A0E07)`;
  return (
    <AbsoluteFill style={{ background: cor, overflow: "hidden" }}>
      {meio === "agua" ? <><AbsoluteFill style={{ background: "repeating-linear-gradient(102deg, rgba(255,255,255,.16) 0 40px, transparent 60px 190px)", opacity: Math.max(0, 1 - pos * 1.3), maskImage: "linear-gradient(#000, transparent 85%)" }} />{Array.from({ length: 46 }, (_, i) => { const v = 0.5 + random(`bv${i}`), r = 2 + random(`br${i}`) * 5; return <div key={i} style={{ position: "absolute", left: random(`bx${i}`) * w, top: ((((random(`by${i}`) * h - pos * P * v - (t / 1000) * 22) % h) + h) % h), width: r, height: r, borderRadius: 9, background: "#DDF4FF", opacity: 0.35 }} />; })}</> : Array.from({ length: 12 }, (_, i) => <svg key={i} width={w} height={90} viewBox={`0 0 ${w} 90`} style={{ position: "absolute", top: i * P * 0.42 - pos * P + h * 0.5, overflow: "visible" }}><path d={`M0 40Q${w * 0.25} ${random(`e${i}`) * 80} ${w * 0.5} 40T${w} 40V${P * 0.42 + 60}H0Z`} fill={i % 2 ? "rgba(0,0,0,.16)" : "rgba(255,220,170,.09)"} />{Array.from({ length: 9 }, (_, j) => <ellipse key={j} cx={random(`px${i}${j}`) * w} cy={80 + random(`py${i}${j}`) * P * 0.3} rx={10 + random(`pr${i}${j}`) * 26} ry={7 + random(`pq${i}${j}`) * 12} fill="rgba(0,0,0,.2)" />)}</svg>)}
      {paradas.map((p, i) => { const y = h / 2 + (i - pos) * P, perto = Math.max(0, 1 - Math.abs(i - pos) * 1.6); return <div key={i} style={{ position: "absolute", left: 0, right: 0, top: y }}><div style={{ position: "absolute", left: 130, right: 0, height: 3, background: "repeating-linear-gradient(90deg,#F4EFE6 0 16px,transparent 16px 30px)", opacity: 0.6 }} /><div style={{ ...titulo, position: "absolute", left: 160, top: 18, fontSize: 40, color: colors.surface, opacity: perto }}>{p.rotulo}</div><div style={{ position: "absolute", right: w * 0.14, transform: "translateY(-50%)", opacity: perto }}>{p.conteudo}</div></div>; })}
      <div style={{ position: "absolute", left: 62, top: 60, bottom: 60, width: 14, borderRadius: 9, background: "rgba(244,239,230,.2)" }}><div style={{ height: `${f * 100}%`, borderRadius: 9, background: colors.primary }} /></div>
      <div style={{ ...titulo, position: "absolute", left: 150, top: 54, fontSize: 118, lineHeight: 1, color: colors.surface, textShadow: "0 4px 24px rgba(0,0,0,.5)" }}>{num(m)} m</div>
    </AbsoluteFill>
  );
};

/** árvore de antepassados que dobra a cada geração */
const ArvoreCru: React.FC<{ t: number; geracoes?: number; passoMs?: number; largura?: number; altura?: number; cor?: string }> = ({ t, geracoes = 6, passoMs = 520, largura = 1080, altura = 560, cor = colors.accent }) => {
  const xy = (g: number, i: number): XY => [((i + 0.5) / 2 ** g) * largura, altura - 40 - (g / geracoes) * (altura - 90)];
  const atual = Math.min(geracoes, Math.max(0, Math.floor(t / passoMs)));
  return (
    <div style={{ position: "relative", width: largura, height: altura }}>
      <svg width={largura} height={altura} style={{ position: "absolute", overflow: "visible" }}>
        {Array.from({ length: geracoes }, (_, g) => { const k = inOut(prog(t, (g + 0.5) * passoMs, (g + 1.2) * passoMs)); return k > 0 && Array.from({ length: 2 ** (g + 1) }, (_, i) => { const [x, y] = xy(g + 1, i), [a, b] = xy(g, i >> 1); return <path key={`${g}-${i}`} d={`M${a} ${b}C${a} ${(b + y) / 2} ${x} ${(b + y) / 2} ${x} ${y}`} fill="none" stroke={i % 2 ? colors.primary : colors.secondary} strokeOpacity={0.75} strokeWidth={Math.max(1.4, 5 - g)} pathLength={1} strokeDasharray={`${k} 2`} />; }); })}
        {Array.from({ length: geracoes + 1 }, (_, g) => { const e = outBack(prog(t, g * passoMs + passoMs * 0.7 * +!!g, g * passoMs + passoMs * 0.7 * +!!g + 320), 2.2), r = Math.min(30, (largura / 2 ** g) * 0.34); return e > 0 && Array.from({ length: 2 ** g }, (_, i) => { const [x, y] = xy(g, i); return <g key={`${g}n${i}`} transform={`translate(${x} ${y}) scale(${e})`}><circle r={r} fill={g ? "#1A212C" : cor} stroke={g ? (i % 2 ? colors.primary : colors.secondary) : colors.surface} strokeWidth={Math.min(4, r * 0.3)} />{r > 13 && <path d={SILHUETAS.pessoa.d} transform={`translate(0 ${r * 0.72}) scale(${(r * 1.45) / 100})`} fill={colors.surface} />}</g>; }); })}
      </svg>
      <div style={{ ...titulo, position: "absolute", left: 0, bottom: 0, color: colors.surface, fontSize: 92, lineHeight: 1, opacity: atual ? 1 : 0 }}>{2 ** atual}<div style={{ fontFamily: fonts.mono, fontWeight: 600, fontSize: 21, marginTop: 6 }}>{["", "PAIS", "AVÓS", "BISAVÓS", "TRISAVÓS", "TETRAVÓS"][atual] ?? `HÁ ${atual} GERAÇÕES`}</div></div>
    </div>
  );
};

/* ---------- espaço, interface e fundos ---------- */

/** sistema solar visto de lado, com câmera se aproximando. Cenário: tamanhos e distâncias não estão em escala. */
export const SistemaSolar: React.FC<{ t: number; durMs?: number; destaque?: number }> = ({ t, durMs = 5000, destaque }) => {
  const { width: w, height: h } = useVideoConfig(), z = mix(0.85, 1.25, t / durMs), inc = mix(0.26, 0.36, t / durMs), U = Math.min(w, h * 1.5) * 0.068 * z;
  const PL: [string, number, number, number][] = [["#B8A58F", 1.7, 0.16, 1.9], ["#E8B878", 2.4, 0.26, 1.4], ["#4FA3E3", 3.2, 0.29, 1.15], ["#D8683F", 4, 0.2, 0.9], ["#E2B58C", 5.4, 0.68, 0.5], ["#E8D3A2", 6.9, 0.56, 0.36], ["#9ADCE4", 8.2, 0.42, 0.26], ["#5570D8", 9.3, 0.42, 0.2]];
  const corpos = PL.map(([c, r, s, v], i) => { const a = i * 2.3 + (t / 1000) * v * 0.55; return { c, i, x: Math.cos(a) * r * U, y: Math.sin(a) * r * U * inc, s: s * U * (1 + Math.sin(a) * 0.28), z: Math.sin(a), a }; }).sort((p, q) => p.z - q.z);
  return (
    <AbsoluteFill style={{ background: "radial-gradient(ellipse, #14202F, #05070B 70%)", overflow: "hidden" }}>
      <svg width={w} height={h} viewBox={`${-w / 2} ${-h / 2} ${w} ${h}`} style={{ position: "absolute" }}>
        <defs><radialGradient id="ss-sol"><stop offset="0" stopColor="#FFFBE8" /><stop offset="0.35" stopColor="#FFC84A" /><stop offset="0.6" stopColor="#FF7A1C" stopOpacity={0.5} /><stop offset="1" stopColor="#FF5A00" stopOpacity={0} /></radialGradient></defs>
        {Array.from({ length: 120 }, (_, i) => <circle key={i} cx={(random(`sx${i}`) - 0.5) * w} cy={(random(`sy${i}`) - 0.5) * h} r={0.6 + random(`sr${i}`)} fill="#fff" opacity={0.2 + random(`so${i}`) * 0.6} />)}
        {PL.map(([, r], i) => <ellipse key={i} rx={r * U} ry={r * U * inc} fill="none" stroke={destaque === i ? colors.primary : "#9FC4E8"} strokeOpacity={destaque === i ? 1 : 0.28} strokeWidth={destaque === i ? 3.5 : 1.5} pathLength={1} strokeDasharray={`${inOut(prog(t, i * 60, i * 60 + 900))} 2`} />)}
        {[0, 1].flatMap((frente) => [...(frente ? [<circle key="sol" r={U * 2} fill="url(#ss-sol)" />] : []), ...corpos.filter((p) => (p.z >= 0 ? 1 : 0) === frente).map((p) => { const L = Math.hypot(p.x, p.y / inc) || 1; return <g key={p.i} transform={`translate(${p.x} ${p.y})`} opacity={prog(t, 200 + p.i * 60, 500 + p.i * 60)}>{p.i === 5 && <ellipse rx={p.s * 2} ry={p.s * 0.55} fill="none" stroke={p.c} strokeOpacity={0.7} strokeWidth={p.s * 0.22} transform="rotate(-14)" />}<circle r={p.s} fill={p.c} /><circle r={p.s} fill="#05070B" opacity={0.6} style={{ clipPath: `circle(${p.s}px at ${(p.x / L) * p.s * 0.9 + p.s * 0}px ${(p.y / L) * p.s * 0.9}px)` }} />{destaque === p.i && <circle r={p.s * 1.7} fill="none" stroke={colors.primary} strokeWidth={4} />}</g>; })])}
      </svg>
    </AbsoluteFill>
  );
};

/** play que gira e vira pause; `trocas` = instantes */
export const TocarPausar: React.FC<{ t: number; trocas: number[]; tamanho?: number; cor?: string }> = ({ t, trocas, tamanho = 320, cor = colors.surface }) => {
  let k = 0, g = 0; trocas.forEach((e, i) => { const u = outBack(prog(t, e, e + 480), 1.2); k = i % 2 ? 1 - u : u; if (t >= e) g = (i + u) * 180; });
  const q = Math.min(1, Math.max(0, k)), m = (a: XY[], b: XY[]) => `M${a.map(([x, y], i) => `${mix(x, b[i][0], q)} ${mix(y, b[i][1], q)}`).join("L")}Z`;
  return <svg width={tamanho} height={tamanho} viewBox="-50 -50 100 100" style={{ transform: `scale(${outBack(prog(t, 0, 380))}) rotate(${g}deg)`, overflow: "visible" }}><g fill={cor} stroke={cor} strokeWidth={9} strokeLinejoin="round"><path d={m([[-20, -28], [6, -13], [6, 13], [-20, 28]], [[-20, -26], [-11, -26], [-11, 26], [-20, 26]])} /><path d={m([[4, -14], [28, 0], [28, 0], [4, 14]], [[11, -26], [20, -26], [20, 26], [11, 26]])} /></g></svg>;
};

/** cápsulas que pulsam e assentam como barras; valores de 0 a 1 */
export const Capsulas: React.FC<{ t: number; valores: { v: number; rotulo?: string; cor?: string }[]; assentaMs?: number; altura?: number }> = ({ t, valores, assentaMs = 1300, altura = 400 }) => {
  const L = altura * 0.24, k = outBack(prog(t, assentaMs, assentaMs + 700), 1.2), CORES = [colors.primary, colors.accent, colors.secondary, colors.surface];
  return <div style={{ display: "flex", gap: L * 0.3, height: altura + 50, alignItems: "flex-end" }}>{valores.map((x, i) => { const pulso = L + (altura - L) * (0.1 + 0.42 * Math.abs(Math.sin(t / 380 + i * 1.1))), H = mix(pulso, L + (altura - L) * x.v, k), c = x.cor ?? CORES[i % 4]; return <div key={i} style={{ textAlign: "center", width: L }}><div style={{ width: L, height: H, marginBottom: mix((altura - H) / 2, 0, Math.min(1, k)), borderRadius: L, background: `linear-gradient(${c}, color-mix(in srgb, ${c} 45%, #0D1117))`, transform: `scale(${outBack(prog(t, i * 90, i * 90 + 400))})` }} /><div style={{ ...titulo, height: 40, marginTop: 10, fontSize: 25, color: colors.surface, opacity: prog(t, assentaMs + 400, assentaMs + 700), whiteSpace: "nowrap" }}>{x.rotulo}</div></div>; })}</div>;
};

/** campo de busca com borda colorida girando e o texto sendo digitado */
const BuscaCru: React.FC<{ t: number; texto: string; digitaMs?: number; largura?: number }> = ({ t, texto, digitaMs = 500, largura = 820 }) => {
  const n = Math.floor(prog(t, digitaMs, digitaMs + texto.length * 62) * texto.length), k = outBack(prog(t, 0, 520), 1.1), W = mix(110, largura, Math.max(0, k)), g = `conic-gradient(from ${t / 5}deg, ${colors.primary}, ${colors.accent}, #34D399, ${colors.secondary}, #8B5CF6, ${colors.primary})`;
  return <div style={{ position: "relative", width: W, height: 110 }}><div style={{ position: "absolute", inset: -6, borderRadius: 70, background: g, filter: "blur(20px)", opacity: 0.75 }} /><div style={{ position: "absolute", inset: -4, borderRadius: 70, background: g }} /><div style={{ position: "absolute", inset: 0, borderRadius: 70, background: "#0B0F16", display: "flex", alignItems: "center", overflow: "hidden", paddingLeft: 30, gap: 24, boxSizing: "border-box" }}><svg width={50} height={50} viewBox="0 0 24 24" fill="none" stroke={colors.surface} strokeWidth={2.4} strokeLinecap="round" style={{ flex: "none" }}><circle cx={10.5} cy={10.5} r={6.5} /><path d="M15.5 15.5L21 21" /></svg><div style={{ ...titulo, fontSize: 42, color: colors.surface, whiteSpace: "nowrap" }}>{texto.slice(0, n)}<span style={{ opacity: Math.floor(t / 270) % 2, color: colors.primary, fontWeight: 400 }}>|</span></div></div></div>;
};

/** figura de fios que se tece girando; `pontas` muda o desenho */
export const Fios: React.FC<{ t: number; pontas?: number; salto?: number; tamanho?: number; cor?: string; durMs?: number }> = ({ t, pontas = 24, salto = 9, tamanho = 480, cor = colors.accent, durMs = 2200 }) => {
  const k = inOut(prog(t, 0, durMs)) * pontas, p = (i: number): XY => { const a = (i * salto * 360) / pontas; return [Math.cos(a * D) * 90, Math.sin(a * D) * 90]; };
  return <svg width={tamanho} height={tamanho} viewBox="-100 -100 200 200" style={{ overflow: "visible", transform: `rotate(${t / 60}deg)`, filter: `drop-shadow(0 0 7px ${cor})` }}>{[1, 0.72].map((e, j) => <g key={j} transform={`scale(${e}) rotate(${(j * t) / -30})`}>{Array.from({ length: pontas }, (_, i) => { const f = Math.min(1, k - i); if (f <= 0) return null; const [a, b] = p(i), [c, d] = p(i + 1); return <path key={i} d={`M${a} ${b}L${mix(a, c, f)} ${mix(b, d, f)}`} stroke={cor} strokeOpacity={j ? 0.5 : 0.9} strokeWidth={1.1} />; })}</g>)}<circle r={96} fill="none" stroke={cor} strokeOpacity={0.35} /></svg>;
};

/** fundo de losangos flutuando em camadas */
export const FundoLosangos: React.FC<{ t: number; children?: ReactNode; claro?: boolean }> = ({ t, children, claro = false }) => {
  const { width: w, height: h } = useVideoConfig(), id = useId().replace(/:/g, "");
  return (
    <AbsoluteFill style={{ background: claro ? "#EFEADF" : "linear-gradient(140deg,#161D28,#090C12)", overflow: "hidden" }}>
      <svg width={w} height={h} style={{ position: "absolute" }}><defs><linearGradient id={id} x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor={colors.accent} /><stop offset="0.5" stopColor={colors.primary} /><stop offset="1" stopColor="#7C1D4E" /></linearGradient></defs>
        {Array.from({ length: 16 }, (_, i) => { const p = random(`lp${i}`), s = 60 + p * 210, borda = i % 2 ? 0 : w; const x = i % 3 === 0 ? random(`lx${i}`) * w : borda + (random(`lx${i}`) - 0.5) * w * 0.22, y = random(`ly${i}`) * h; return <rect key={i} x={-s / 2} y={-s / 2} width={s} height={s} transform={`translate(${x + Math.sin(t / 1900 + i) * 26 * (0.4 + p)} ${y + Math.cos(t / 2300 + i * 2) * 30 * (0.4 + p)}) rotate(45)`} fill={i % 5 === 0 ? `url(#${id})` : "none"} stroke={`url(#${id})`} strokeWidth={6 + p * 20} opacity={i % 3 === 0 ? 0.16 : 0.9} style={{ filter: "drop-shadow(0 12px 14px rgba(0,0,0,.35))" }} />; })}
      </svg>
      {children}
    </AbsoluteFill>
  );
};

/* versões que se ajustam à largura da tela */
export const Balanca = cabendo(BalancaCru, (p) => (p.largura ?? 820) + 90);
export const VistaExplodida = cabendo(VistaExplodidaCru, (p) => (p.tamanho ?? 270) * 1.44 + 560);
export const Arvore = cabendo(ArvoreCru, (p) => p.largura ?? 1080);
export const Busca = cabendo(BuscaCru, (p) => (p.largura ?? 820) + 40);
export const Gente = cabendo(GenteCru, (p) => p.colunas * (p.corpo ?? 76) * 0.78);
