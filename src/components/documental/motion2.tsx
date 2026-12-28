/**
 * Motion graphics 2D, segunda leva: globos digitais, radar, batimento, luz, etapas, conversa, texto falado.
 * Mesma regra de motion.tsx: `t` = ms desde a entrada, tudo determinístico. Guia: docs/motion-graphics.md.
 */
import type { Caption } from "@remotion/captions";
import type { ReactNode } from "react";
import { AbsoluteFill, random, useVideoConfig } from "remotion";
import pontos from "../../../assets/globo/pontos.json";
import { inOut, mix, outCubic, prog } from "../../lib/globo";
import { colors, fonts } from "../../theme/tokens";
import { outBack, titulo } from "./motion";

type XY = [number, number];
type LL = [number, number];
type V = [number, number, number];
const D = Math.PI / 180;
const TERRA = pontos as LL[];

/* ---------- globos digitais ---------- */
const vetor = ([lon, lat]: LL): V => [Math.cos(lat * D) * Math.sin(lon * D), Math.sin(lat * D), Math.cos(lat * D) * Math.cos(lon * D)];
/** gira o globo para que (lon, lat) fique de frente */
const girar = ([x, y, z]: V, lon: number, lat: number): V => {
  const a = lon * D, b = lat * D;
  const x1 = x * Math.cos(a) - z * Math.sin(a), z1 = x * Math.sin(a) + z * Math.cos(a);
  return [x1, y * Math.cos(b) - z1 * Math.sin(b), y * Math.sin(b) + z1 * Math.cos(b)];
};
const VT = TERRA.map(vetor);
const NOS = VT.filter((_, i) => i % 9 === 0);
const LIGACOES = NOS.flatMap((a, i) => NOS.map((b, j) => ({ j, d: a[0] * b[0] + a[1] * b[1] + a[2] * b[2] })).filter((o) => o.j > i).sort((p, q) => q.d - p.d).slice(0, 2).map((o) => [i, o.j] as const));
const arco = (de: LL, ate: LL, altura: number, n = 48): V[] => {
  const a = vetor(de), b = vetor(ate);
  const w = Math.acos(Math.min(1, a[0] * b[0] + a[1] * b[1] + a[2] * b[2])) || 1e-6;
  return Array.from({ length: n + 1 }, (_, i) => {
    const s = i / n, p = Math.sin((1 - s) * w) / Math.sin(w), q = Math.sin(s * w) / Math.sin(w), r = 1 + altura * w * Math.sin(Math.PI * s);
    return [(a[0] * p + b[0] * q) * r, (a[1] * p + b[1] * q) * r, (a[2] * p + b[2] * q) * r];
  });
};
const visivel = ([x, y, z]: V) => z > 0 || x * x + y * y > 1;

export type RotaDigital = { de: LL; ate: LL; emMs: number; durMs?: number };
/** Terra de pontos girando. `orbitas` = anéis em volta; `rede` = constelação ligando cidades; `rotas` = arcos com pulso; `marcas` = pontos que acendem */
export const GloboDigital: React.FC<{ t: number; tamanho?: number; cor?: string; lon?: number; lat?: number; giro?: number; orbitas?: number; rede?: boolean; rotas?: RotaDigital[]; marcas?: { em: LL; emMs: number; somemMs?: number }[]; corMarca?: string }> = ({ t, tamanho = 520, cor = colors.secondary, lon = -40, lat = 12, giro = 9, orbitas = 0, rede = false, rotas = [], marcas = [], corMarca = colors.accent }) => {
  const L = lon - (t / 1000) * giro;
  const g = (v: V) => girar(v, L, lat);
  const e = outCubic(prog(t, 0, 700));
  const R = 100 * mix(0.8, 1, e);
  const pt = (v: V) => `${(v[0] * R).toFixed(1)} ${(-v[1] * R).toFixed(1)}`;
  let frente = "", borda = "", fundo = "";
  for (const v of VT) {
    const q = g(v);
    if (q[2] > 0.35) frente += `M${pt(q)}h0`;
    else if (q[2] > 0) borda += `M${pt(q)}h0`;
    else if (q[2] > -0.6) fundo += `M${pt(q)}h0`;
  }
  const nos = rede ? NOS.map(g) : [];
  const orbita = (i: number, naFrente: boolean) => {
    const inc = mix(-26, 26, orbitas > 1 ? i / (orbitas - 1) : 0.5) * D;
    let d = "";
    for (let k = 0; k <= 60; k++) {
      const a = (naFrente ? 0 : Math.PI) + (k / 60) * Math.PI;
      const r = 1.42 + (i % 3) * 0.12;
      const [x, y] = [Math.cos(a) * r, -Math.sin(a) * r * 0.24];
      d += `${k ? "L" : "M"}${((x * Math.cos(inc) - y * Math.sin(inc)) * R).toFixed(1)} ${((x * Math.sin(inc) + y * Math.cos(inc)) * -R).toFixed(1)}`;
    }
    return <path key={i} d={d} fill="none" stroke={cor} strokeWidth={1.1} strokeOpacity={(naFrente ? 0.95 : 0.35) * prog(t, i * 90, i * 90 + 500)} strokeDasharray="34 5 60 9" strokeDashoffset={-(t / 14) * (i % 2 ? -1 : 1)} />;
  };
  return (
    <svg width={tamanho} height={tamanho} viewBox="-125 -125 250 250" style={{ overflow: "visible", opacity: prog(t, 0, 350) }}>
      <defs>
        <radialGradient id="gd-mar" cx="0.38" cy="0.32" r="0.8"><stop offset="0" stopColor={cor} stopOpacity={0.2} /><stop offset="0.7" stopColor={cor} stopOpacity={0.05} /><stop offset="1" stopColor={cor} stopOpacity={0.3} /></radialGradient>
        <radialGradient id="gd-halo"><stop offset="0.72" stopColor={cor} stopOpacity={0.42} /><stop offset="1" stopColor={cor} stopOpacity={0} /></radialGradient>
      </defs>
      <circle r={R * 1.24} fill="url(#gd-halo)" />
      {Array.from({ length: orbitas }, (_, i) => orbita(i, false))}
      <circle r={R} fill="#050B12" /><circle r={R} fill="url(#gd-mar)" stroke={cor} strokeWidth={0.9} strokeOpacity={0.8} />
      <g fill="none" stroke={cor} strokeLinecap="round"><path d={fundo} strokeWidth={1.1} strokeOpacity={0.14} /><path d={borda} strokeWidth={1.5} strokeOpacity={0.55} /><path d={frente} strokeWidth={2.1} /></g>
      {rede && <path d={LIGACOES.filter(([a, b]) => nos[a][2] > 0.05 && nos[b][2] > 0.05).map(([a, b]) => `M${pt(nos[a])}L${pt(nos[b])}`).join("")} stroke="#E9FBFF" strokeWidth={0.5} strokeOpacity={0.6 * prog(t, 300, 1200)} />}
      {rede && nos.map((q, i) => (q[2] > 0.05 ? <circle key={i} cx={q[0] * R} cy={-q[1] * R} r={0.9 + 0.8 * Math.max(0, Math.sin(t / 300 + i * 1.7))} fill="#fff" /> : null))}
      {rotas.map((r, i) => {
        const k = inOut(prog(t, r.emMs, r.emMs + (r.durMs ?? 900)));
        if (k <= 0) return null;
        const p = arco(r.de, r.ate, 0.16).map(g);
        const n = Math.max(1, Math.round(k * 48));
        let d = "";
        for (let j = 0; j <= n; j++) if (visivel(p[j])) d += `${j && visivel(p[j - 1]) ? "L" : "M"}${pt(p[j])}`;
        const c = p[k < 1 ? n : Math.floor((t / 28) % 49)];
        return <g key={i} style={{ filter: `drop-shadow(0 0 3px ${corMarca})` }}><path d={d} fill="none" stroke={corMarca} strokeWidth={1.3} strokeLinecap="round" />{visivel(c) && <circle cx={c[0] * R} cy={-c[1] * R} r={2.1} fill="#fff" />}</g>;
      })}
      {marcas.map((m, i) => {
        const u = t - m.emMs;
        const q = g(vetor(m.em));
        const fim = m.somemMs ?? 1e9;
        if (u < 0 || u > fim || q[2] < 0) return null;
        const o = 1 - prog(u, fim - 250, fim);
        const onda = prog(u % 1100, 0, 900);
        return <g key={i} transform={`translate(${q[0] * R} ${-q[1] * R})`} opacity={o}><circle r={3 + onda * 11} fill="none" stroke={corMarca} strokeOpacity={1 - onda} /><circle r={2.8 * outBack(prog(u, 0, 220), 3)} fill={corMarca} style={{ filter: `drop-shadow(0 0 4px ${corMarca})` }} /></g>;
      })}
      {Array.from({ length: orbitas }, (_, i) => orbita(i, true))}
    </svg>
  );
};

/* ---------- instrumentos ---------- */

/** radar: o feixe gira e cada alvo acende quando ele passa. ang em graus (0 = norte), dist 0–1 */
export const Radar: React.FC<{ t: number; alvos?: { ang: number; dist: number; rotulo?: string; aPartirMs?: number }[]; tamanho?: number; cor?: string; voltaMs?: number }> = ({ t, alvos = [], tamanho = 500, cor = "#34D399", voltaMs = 2600 }) => {
  const feixe = ((t / voltaMs) * 360) % 360;
  return (
    <div style={{ position: "relative", width: tamanho, height: tamanho, opacity: prog(t, 0, 350), transform: `scale(${mix(0.9, 1, outCubic(prog(t, 0, 600)))})` }}>
      <div style={{ position: "absolute", inset: "5%", borderRadius: "50%", background: `conic-gradient(from ${feixe - 130}deg, transparent 0deg, ${cor}10 40deg, ${cor}55 118deg, ${cor}DD 130deg, transparent 130.5deg), radial-gradient(circle, ${cor}22, #03110C 75%)`, boxShadow: `0 0 60px ${cor}40` }} />
      <svg width={tamanho} height={tamanho} viewBox="-100 -100 200 200" style={{ position: "absolute", inset: 0, overflow: "visible" }}>
        <g fill="none" stroke={cor} strokeWidth={0.7}>
          {[30, 60, 90].map((r) => <circle key={r} r={r} strokeOpacity={r === 90 ? 1 : 0.55} strokeWidth={r === 90 ? 1.4 : 0.7} />)}
          <path d="M-90 0H90M0 -90V90" strokeOpacity={0.4} />
          {Array.from({ length: 72 }, (_, i) => <path key={i} d={`M0 -90V${i % 6 ? -93 : -97}`} transform={`rotate(${i * 5})`} />)}
        </g>
        {alvos.map((a, i) => {
          if (t < (a.aPartirMs ?? 0)) return null;
          const passou = (((feixe - a.ang) % 360) + 360) % 360;
          const brilho = Math.max(0.12, 1 - passou / 300);
          const x = Math.sin(a.ang * D) * a.dist * 90, y = -Math.cos(a.ang * D) * a.dist * 90;
          return <g key={i} transform={`translate(${x} ${y})`} opacity={brilho}><circle r={3.4} fill="#EFFFF8" style={{ filter: `drop-shadow(0 0 5px ${cor})` }} /><circle r={4 + (passou / 360) * 14} fill="none" stroke={cor} />{a.rotulo && <text x={8} y={3} style={{ fontFamily: fonts.mono, fontWeight: 600, fontSize: 9, fill: "#EFFFF8" }}>{a.rotulo}</text>}</g>;
        })}
      </svg>
    </div>
  );
};

const batida = (x: number) => {
  const s = (c: number, l: number, a: number) => a * Math.exp(-(((x - c) / l) ** 2));
  return s(0.18, 0.035, 0.14) + s(0.29, 0.012, -0.16) + s(0.33, 0.014, 1) + s(0.37, 0.014, -0.38) + s(0.56, 0.05, 0.24);
};
/** batimento cardíaco; `forca` = altura da batida ao longo do tempo (0 = linha reta) */
export const Batimento: React.FC<{ t: number; largura?: number; altura?: number; cor?: string; bpm?: number; forca?: (t: number) => number }> = ({ t, largura = 900, altura = 320, cor = colors.primary, bpm = 70, forca = () => 1 }) => {
  const VEL = largura / 3400; // px por ms
  const N = 260;
  const ciclo = 60000 / bpm;
  const y = (quando: number) => (quando < 0 ? 0 : -batida((quando % ciclo) / ciclo) * forca(quando) * altura * 0.56);
  const x0 = Math.min(largura, t * VEL); // a ponta chega à direita e o traço passa a correr
  const p = Array.from({ length: N + 1 }, (_, i): XY => [(x0 * i) / N, y(t - (x0 - (x0 * i) / N) / VEL)]);
  const fatias = 13, por = N / fatias;
  return (
    <svg width={largura} height={altura} viewBox={`0 ${-altura * 0.66} ${largura} ${altura}`} style={{ overflow: "visible", filter: `drop-shadow(0 0 6px ${cor}) drop-shadow(0 0 22px ${cor})` }}>
      {Array.from({ length: fatias }, (_, f) => <path key={f} d={p.slice(f * por, (f + 1) * por + 1).map(([a, b], i) => `${i ? "L" : "M"}${a.toFixed(1)} ${b.toFixed(1)}`).join("")} fill="none" stroke={cor} strokeWidth={5} strokeLinejoin="round" strokeLinecap="round" opacity={mix(0.08, 1, f / (fatias - 1))} />)}
      <circle cx={p[N][0]} cy={p[N][1]} r={9} fill="#fff" />
    </svg>
  );
};

/** olho que pisca nos instantes de `pisca` */
export const Olho: React.FC<{ t: number; pisca: number[]; tamanho?: number; cor?: string }> = ({ t, pisca, tamanho = 460, cor = colors.secondary }) => {
  const f = Math.max(0, ...pisca.map((p) => prog(t, p - 90, p) * (1 - prog(t, p + 70, p + 220))));
  const h = mix(52, 1.5, f), ox = Math.sin(t / 900) * 7;
  const forma = `M-96 0Q0 ${-h * 1.9} 96 0Q0 ${h * 1.9} -96 0Z`;
  return (
    <svg width={tamanho} height={tamanho * 0.62} viewBox="-110 -68 220 136" style={{ overflow: "visible", opacity: prog(t, 0, 250) }}>
      <defs><clipPath id="olho"><path d={forma} /></clipPath><radialGradient id="iris"><stop offset="0.3" stopColor={cor} /><stop offset="1" stopColor="#0B3A48" /></radialGradient></defs>
      <path d={forma} fill={colors.surface} />
      <g clipPath="url(#olho)"><circle cx={ox} r={39} fill="url(#iris)" />{Array.from({ length: 28 }, (_, i) => <path key={i} d="M0 -20V-36" stroke="#CFF6FF" strokeOpacity={0.35} transform={`translate(${ox}) rotate(${i * 12.86})`} />)}<circle cx={ox} r={18} fill={colors.ink} /><circle cx={ox + 9} cy={-9} r={6} fill="#fff" /></g>
      <path d={forma} fill="none" stroke={colors.surface} strokeWidth={5} strokeLinejoin="round" />
      {[-60, -30, 0, 30, 60].map((x) => <path key={x} d={`M${x} ${mix(-h * 0.93 * (1 - (x / 96) ** 2) - 6, 7, f)}l${x * 0.12} ${mix(-15, 14, f)}`} stroke={colors.surface} strokeWidth={5} strokeLinecap="round" />)}
    </svg>
  );
};

/* ---------- contagens ---------- */

/** contagem de cinema: número enorme, círculo varrendo e fio de luz. `em` = instante de cada número */
export const Contagem: React.FC<{ t: number; numeros: string[]; em: number[]; tamanho?: number }> = ({ t, numeros, em, tamanho = 560 }) => {
  const i = em.filter((e) => t >= e).length - 1;
  if (i < 0) return null;
  const u = t - em[i], dura = (em[i + 1] ?? em[i] + 1100) - em[i], k = prog(u, 0, dura), ultimo = i === numeros.length - 1;
  return (
    <div style={{ position: "relative", width: tamanho, height: tamanho }}>
      <svg width={tamanho} height={tamanho} viewBox="-100 -100 200 200" style={{ position: "absolute", overflow: "visible" }}>
        <circle r={88} fill={ultimo ? colors.primary : "none"} stroke={colors.surface} strokeOpacity={0.2} strokeWidth={2} transform={`scale(${ultimo ? outBack(prog(u, 0, 300), 2) : 1})`} />
        {!ultimo && <circle r={88} fill="none" stroke={colors.primary} strokeWidth={5} pathLength={1} strokeDasharray={`${k} 2`} transform="rotate(-90)" />}
        <path d="M0 -240V240" stroke={colors.surface} strokeWidth={0.8} opacity={0.7 * (1 - prog(u, 0, 420))} style={{ filter: `drop-shadow(0 0 5px ${colors.primary})` }} />
      </svg>
      <div style={{ ...titulo, position: "absolute", inset: 0, display: "flex", alignItems: "center", justifyContent: "center", color: colors.surface, fontSize: tamanho * (numeros[i].length > 2 ? 0.185 : 0.6), transform: `scale(${mix(1.7, 1, outCubic(prog(u, 0, 260)))})`, filter: u < 200 ? `blur(${(1 - u / 200) * 14}px)` : undefined }}>{numeros[i]}</div>
    </div>
  );
};

/** ficha que rola de um valor para o outro, com o corpo amassando no tranco */
export const Rolagem: React.FC<{ t: number; valores: (string | number)[]; em: number[]; rotulo?: string; tamanho?: number; cor?: string }> = ({ t, valores, em, rotulo, tamanho = 340, cor = colors.primary }) => {
  const i = Math.max(0, em.filter((e) => t >= e).length - 1);
  const k = i ? outCubic(prog(t, em[i], em[i] + 300)) : 1;
  const m = i ? Math.sin(Math.PI * prog(t, em[i], em[i] + 300)) : 0;
  const face = (v: string | number, y: number) => <div style={{ position: "absolute", inset: 0, display: "flex", alignItems: "center", justifyContent: "center", transform: `translateY(${y}%)`, filter: m > 0.05 ? `blur(${m * 6}px)` : undefined }}>{v}</div>;
  return (
    <div style={{ textAlign: "center" }}>
      <div style={{ ...titulo, position: "relative", width: tamanho, height: tamanho, borderRadius: tamanho * 0.23, overflow: "hidden", background: `linear-gradient(160deg, ${cor}, color-mix(in srgb, ${cor} 50%, #0D1117))`, color: colors.surface, fontSize: Math.min(tamanho * 0.62, (tamanho * 1.25) / Math.max(...valores.map((v) => String(v).length))), boxShadow: `0 30px 70px rgba(0,0,0,.55), 0 0 60px ${cor}55`, transform: `scale(${outBack(prog(t, 0, 420))}) scale(${1 - m * 0.05}, ${1 + m * 0.08}) rotate(${m * (i % 2 ? 4 : -4)}deg)` }}>
        {i > 0 && k < 1 && face(valores[i - 1], k * 100)}{face(valores[i], i ? (k - 1) * 100 : 0)}
      </div>
      {rotulo && <div style={{ ...titulo, marginTop: 24, whiteSpace: "nowrap", fontSize: Math.max(34, tamanho * 0.15), color: colors.surface, opacity: prog(t, 250, 550) }}>{rotulo}</div>}
    </div>
  );
};

/** três cartões de vidro que viram, um por vez */
export const CartoesNumero: React.FC<{ t: number; itens: string[]; em: number[]; largura?: number; rotulo?: string }> = ({ t, itens, em, largura = 190, rotulo }) => (
  <div style={{ textAlign: "center" }}>
    <div style={{ display: "flex", gap: largura * 0.2, perspective: 900 }}>
      {itens.map((n, i) => {
        const k = outBack(prog(t, em[i], em[i] + 460), 1.3);
        return <div key={i} style={{ ...titulo, width: largura, height: largura * 1.18, borderRadius: 20, display: "flex", alignItems: "center", justifyContent: "center", whiteSpace: "pre-line", lineHeight: 1.05, fontSize: Math.min(largura * 0.66, (largura * 1.3) / Math.max(...itens.flatMap((x) => x.split("\n")).map((x) => x.length))), color: colors.surface, opacity: prog(t, em[i], em[i] + 160), background: "linear-gradient(165deg, rgba(120,190,215,.62), rgba(20,48,66,.75))", border: "2px solid rgba(207,246,255,.55)", boxShadow: "0 26px 50px rgba(0,0,0,.5), 0 0 34px rgba(6,182,212,.35)", transform: `rotateY(${(i - (itens.length - 1) / 2) * 24 + (1 - k) * 110}deg)` }}>{n}</div>;
      })}
    </div>
    {rotulo && <div style={{ ...titulo, marginTop: 30, fontSize: 38, color: colors.surface, opacity: prog(t, em[0], em[0] + 400) }}>{rotulo}</div>}
  </div>
);

/** porcentagem com aura colorida que acompanha o arco */
export const AnelBrilho: React.FC<{ t: number; ate: number; durMs: number; sufixo?: string; rotulo?: string; tamanho?: number }> = ({ t, ate, durMs, sufixo = "%", rotulo, tamanho = 400 }) => {
  const v = ate * inOut(prog(t, 100, durMs));
  const cor = `conic-gradient(${colors.accent} 0%, ${colors.primary} ${v * 0.6}%, #FF6A9A ${v}%, transparent ${v + 0.4}%)`;
  return (
    <div style={{ position: "relative", width: tamanho, height: tamanho, opacity: prog(t, 0, 300) }}>
      <div style={{ position: "absolute", inset: -tamanho * 0.05, borderRadius: "50%", background: cor, filter: `blur(${tamanho * 0.07}px)`, opacity: 0.9 }} />
      <div style={{ position: "absolute", inset: 0, borderRadius: "50%", background: cor }} />
      <div style={{ position: "absolute", inset: tamanho * 0.035, borderRadius: "50%", background: "radial-gradient(circle at 40% 30%, #222B38, #0D1117)", display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", color: colors.surface }}>
        <div style={{ ...titulo, fontSize: tamanho * 0.3, lineHeight: 1 }}>{Math.round(v)}{sufixo}</div>
        {rotulo && <div style={{ fontFamily: fonts.body, fontWeight: 500, fontSize: tamanho * 0.068, opacity: 0.8, marginTop: 10, width: "70%", textAlign: "center", lineHeight: 1.25 }}>{rotulo}</div>}
      </div>
    </div>
  );
};

/* ---------- luz e velocidade ---------- */

/** moldura com um ponto de luz correndo pela borda */
export const BordaViva: React.FC<{ t: number; largura: number; altura: number; children?: ReactNode; cor?: string; voltaMs?: number }> = ({ t, largura, altura, children, cor = colors.accent, voltaMs = 2600 }) => {
  const traco = (comp: number, w: number, op: number, blur?: number) => <rect x={2} y={2} width={largura - 4} height={altura - 4} rx={28} fill="none" stroke={cor} strokeWidth={w} strokeLinecap="round" pathLength={1} strokeDasharray={`${comp} ${1 - comp}`} strokeDashoffset={-((t / voltaMs) % 1) + comp} opacity={op} style={blur ? { filter: `blur(${blur}px)` } : undefined} />;
  return (
    <div style={{ position: "relative", width: largura, height: altura, borderRadius: 28, background: "rgba(10,14,20,.9)", boxShadow: `0 0 70px ${cor}26`, opacity: prog(t, 0, 300), transform: `scale(${mix(0.94, 1, outCubic(prog(t, 0, 500)))})` }}>
      <svg width={largura} height={altura} style={{ position: "absolute", overflow: "visible" }}><rect x={2} y={2} width={largura - 4} height={altura - 4} rx={28} fill="none" stroke={cor} strokeOpacity={0.18} strokeWidth={2} />{traco(0.3, 14, 0.4, 10)}{traco(0.22, 3, 0.7)}{traco(0.06, 5, 1)}</svg>
      <div style={{ position: "absolute", inset: 0, display: "flex", alignItems: "center", justifyContent: "center" }}>{children}</div>
    </div>
  );
};

/** bola de luz com rastro; `onde(t)` dá a posição em px a cada instante */
export const Cometa: React.FC<{ t: number; onde: (t: number) => XY; cor?: string; raio?: number; rastroMs?: number }> = ({ t, onde, cor = "#8B5CF6", raio = 20, rastroMs = 520 }) => {
  const N = 26;
  const p = Array.from({ length: N }, (_, i) => onde(t - (i / (N - 1)) * rastroMs));
  return (
    <AbsoluteFill>
      <svg width="100%" height="100%" style={{ overflow: "visible", filter: `drop-shadow(0 0 ${raio * 0.7}px ${cor})` }}>
        {p.slice(1).map((q, i) => <path key={i} d={`M${p[i]}L${q}`} stroke={cor} strokeWidth={mix(raio * 1.3, 1, i / N)} strokeLinecap="round" opacity={mix(0.9, 0, i / (N - 1))} />)}
        <circle cx={p[0][0]} cy={p[0][1]} r={raio} fill="#fff" style={{ filter: "drop-shadow(0 0 16px #fff)" }} />
      </svg>
    </AbsoluteFill>
  );
};

/** cabo cortado: camadas em volta de fios de vidro, com pulsos de luz correndo por dentro */
export const CaboDeLuz: React.FC<{ t: number; largura?: number; altura?: number; abreMs?: number }> = ({ t, largura = 1100, altura = 330, abreMs = 300 }) => {
  const camadas: [string, string][] = [["#1B222D", "#39424F"], ["#7B8696", "#C3CBD6"], ["#8E5A1C", "#F2B35A"], ["#0B2A36", "#175468"]];
  return (
    <svg width={largura} height={altura} viewBox="0 -100 660 200" style={{ overflow: "visible", opacity: prog(t, 0, 350) }}>
      <defs>{camadas.map(([a, b], i) => <linearGradient key={i} id={`cabo${i}`} x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor={a} /><stop offset="0.35" stopColor={b} /><stop offset="1" stopColor={a} /></linearGradient>)}</defs>
      {camadas.map((_, i) => {
        const r = 88 - i * 17, x = mix(640, 170 + i * 110, inOut(prog(t, abreMs + i * 120, abreMs + 900 + i * 120)));
        return <g key={i}><rect x={-60} y={-r} width={x + 60} height={r * 2} fill={`url(#cabo${i})`} /><ellipse cx={x} rx={r * 0.26} ry={r} fill={camadas[i][0]} stroke={camadas[i][1]} strokeWidth={1.5} /></g>;
      })}
      {[-20, -10, 0, 10, 20].map((y, i) => (
        <g key={y}><path d={`M500 ${y}H660`} stroke="#BFF3FF" strokeOpacity={0.55} strokeWidth={3} strokeLinecap="round" opacity={prog(t, abreMs + 700, abreMs + 1200)} />
          {[0, 1].map((j) => { const u = ((t / 620 + i * 0.37 + j * 0.5) % 1) * 170; return <path key={j} d={`M${500 + Math.max(0, u - 26)} ${y}H${500 + Math.min(160, u)}`} stroke="#fff" strokeWidth={5} strokeLinecap="round" opacity={prog(t, abreMs + 900, abreMs + 1300)} style={{ filter: `drop-shadow(0 0 5px ${colors.secondary})` }} />; })}</g>
      ))}
    </svg>
  );
};

/** qualquer coisa em alta velocidade: riscos passam para trás e o objeto vibra */
export const Velocidade: React.FC<{ t: number; children: ReactNode; cor?: string }> = ({ t, children, cor = colors.surface }) => {
  const { width: w, height: h } = useVideoConfig();
  const e = outBack(prog(t, 0, 520), 1.1);
  return (
    <AbsoluteFill style={{ overflow: "hidden" }}>
      <svg width={w} height={h} style={{ position: "absolute" }}>
        {Array.from({ length: 34 }, (_, i) => {
          const y = random(`vy${i}`) * h, v = 1.4 + random(`vv${i}`) * 2.6, c = 120 + v * 130, total = w + c * 2;
          const x = w + c - ((t * v + random(`vx${i}`) * total) % total), perto = 1 - Math.min(1, Math.abs(y - h / 2) / (h * 0.4));
          return <path key={i} d={`M${x} ${y}l${c} ${-1 - perto * 3}v${2 + perto * 6}Z`} fill={cor} opacity={0.12 + perto * 0.4} />;
        })}
      </svg>
      <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", transform: `translateX(${mix(-w, 0, e)}px) translateY(${Math.sin(t / 34) * 2.5}px) skewX(${(1 - Math.min(1, e)) * -24}deg)` }}>{children}</AbsoluteFill>
    </AbsoluteFill>
  );
};

/** fundo de círculos: ondas saindo do centro e dois discos nos cantos */
export const Ondas: React.FC<{ t: number; children?: ReactNode; cor?: string }> = ({ t, children, cor = colors.primary }) => {
  const { width: w, height: h } = useVideoConfig();
  const M = Math.min(w, h), e = outCubic(prog(t, 0, 900));
  return (
    <AbsoluteFill style={{ background: `linear-gradient(165deg, #2A0710, #5A0F1B 55%, ${cor})`, overflow: "hidden" }}>
      <svg width={w} height={h} style={{ position: "absolute" }}>
        {Array.from({ length: 6 }, (_, i) => { const k = (t / 4200 + i / 6) % 1; return <circle key={i} cx={w / 2} cy={h / 2} r={M * (0.1 + k * 0.75)} fill="none" stroke="#FFD9CF" strokeOpacity={0.32 * (1 - k)} strokeWidth={2.5} />; })}
        {[[0, 0], [w, h]].map(([x, y], i) => <circle key={i} cx={x} cy={y} r={M * (0.4 + Math.sin(t / 1300 + i) * 0.02) * e} fill={i ? cor : "#8E1D1D"} stroke="#FFE9E2" strokeWidth={3} style={{ filter: "drop-shadow(0 0 22px rgba(255,120,100,.45))" }} />)}
      </svg>
      {children}
    </AbsoluteFill>
  );
};

/** planetas em fila: a câmera anda e os mais próximos passam maiores. Cenário, sem escala real. */
export const Planetas: React.FC<{ t: number; durMs: number; children?: ReactNode }> = ({ t, durMs, children }) => {
  const { width: w, height: h } = useVideoConfig();
  const k = prog(t, 0, durMs), M = Math.min(w, h);
  const lista: [string, string, number, number, boolean][] = [["#B8A58F", "#5B4A3A", 0.1, -0.35, false], ["#E8B878", "#8A5426", 0.16, 0, false], ["#4FA3E3", "#123E6B", 0.22, 0.42, false], ["#D8683F", "#6E2410", 0.15, 0.86, false], ["#E2B58C", "#7A4A2A", 0.36, 1.42, false], ["#E8D3A2", "#8A6E3C", 0.28, 2.1, true]];
  return (
    <AbsoluteFill style={{ background: "radial-gradient(ellipse at -10% 45%, #FFB45A 0%, #7A2F1C 18%, #1A1230 45%, #05070B 80%)", overflow: "hidden" }}>
      <svg width={w} height={h} style={{ position: "absolute" }}>
        {Array.from({ length: 130 }, (_, i) => <circle key={i} cx={(((random(`ex${i}`) * w - k * 60 * random(`ep${i}`)) % w) + w) % w} cy={random(`ey${i}`) * h} r={0.6 + random(`er${i}`) * 1.6} fill="#fff" opacity={0.25 + random(`eo${i}`) * 0.6} />)}
        {lista.map(([a, b, r, x, anel], i) => {
          const R = r * M * mix(0.8, 1.2, k), cx = w * 0.5 + (x - mix(0.05, 0.85, k)) * M * 1.05, cy = h * 0.52 + Math.sin(i * 2.1) * M * 0.05;
          return <g key={i} transform={`translate(${cx} ${cy}) rotate(${anel ? -14 : -8})`}>
            <defs><radialGradient id={`pl${i}`} cx="0.3" cy="0.35" r="0.85"><stop offset="0" stopColor={a} /><stop offset="0.6" stopColor={b} /><stop offset="1" stopColor="#05070B" /></radialGradient><clipPath id={`pc${i}`}><circle r={R} /></clipPath></defs>
            {anel && <path d={`M${-R * 1.9} 0A${R * 1.9} ${R * 0.5} 0 0 1 ${R * 1.9} 0`} fill="none" stroke={a} strokeOpacity={0.6} strokeWidth={R * 0.2} />}
            <circle r={R} fill={`url(#pl${i})`} />
            <g clipPath={`url(#pc${i})`} opacity={0.22}>{i === 2 ? null : Array.from({ length: 7 }, (_, j) => <ellipse key={j} cx={Math.sin(t / 900 + j) * R * 0.12} cy={(j - 3) * R * 0.29} rx={R * 1.2} ry={R * (0.04 + random(`f${i}${j}`) * 0.08)} fill={j % 2 ? "#fff" : "#000"} />)}</g>
            {i === 2 && <path d={VT.map((v) => girar(v, -50 - t / 90, 8)).filter((v) => v[2] > 0.05).map((v) => `M${(v[0] * R).toFixed(1)} ${(-v[1] * R).toFixed(1)}h0`).join("")} stroke="#8FE07A" strokeWidth={R * 0.034} strokeLinecap="round" />}
            {anel && <path d={`M${-R * 1.9} 0A${R * 1.9} ${R * 0.5} 0 0 0 ${R * 1.9} 0`} fill="none" stroke={a} strokeOpacity={0.85} strokeWidth={R * 0.2} />}
          </g>;
        })}
      </svg>
      {children}
    </AbsoluteFill>
  );
};

/* ---------- explicação ---------- */

/** título ligado a passos que acendem um a um (na vertical, um embaixo do outro) */
export const Etapas: React.FC<{ t: number; titulo: string; passos: { rotulo: string; conteudo: ReactNode; emMs: number }[]; cor?: string }> = ({ t, titulo: nome, passos, cor = colors.secondary }) => {
  const LAR = 270, VAO = 70, total = passos.length * LAR + (passos.length - 1) * VAO;
  const cx = (i: number) => i * (LAR + VAO) + LAR / 2;
  return (
    <div style={{ position: "relative", width: total, height: 420, opacity: prog(t, 0, 250) }}>
      <div style={{ ...titulo, textAlign: "center", fontSize: 54, color: colors.surface, textShadow: `0 0 26px ${cor}`, letterSpacing: 1 }}>{nome}</div>
      <svg width={total} height={420} style={{ position: "absolute", inset: 0, overflow: "visible", filter: `drop-shadow(0 0 6px ${cor})` }}>
        {passos.map((p, i) => { const k = inOut(prog(t, p.emMs - 420, p.emMs)); return <path key={i} d={`M${total / 2} 78V120H${cx(i)}V176`} fill="none" stroke={cor} strokeWidth={3} pathLength={1} strokeDasharray={`${k} 2`} />; })}
      </svg>
      {passos.map((p, i) => {
        const k = prog(t, p.emMs, p.emMs + 420), on = t >= p.emMs;
        return (
          <div key={i} style={{ position: "absolute", left: cx(i) - LAR / 2, top: 176, width: LAR, height: 230, boxSizing: "border-box", borderRadius: 26, border: `3px solid ${cor}`, background: "rgba(6,20,30,.9)", boxShadow: `0 0 34px ${cor}55, inset 0 0 30px ${cor}22`, opacity: on ? prog(t, p.emMs, p.emMs + 160) : 0, transform: `scale(${outBack(k, 1.6)})` }}>
            <div style={{ fontFamily: fonts.mono, fontWeight: 600, fontSize: 20, letterSpacing: 2, color: cor, textAlign: "center", marginTop: 18, textTransform: "uppercase" }}>{p.rotulo}</div>
            <div style={{ ...titulo, height: 160, display: "flex", alignItems: "center", justifyContent: "center", color: colors.surface }}>{p.conteudo}</div>
          </div>
        );
      })}
    </div>
  );
};

const FORMULAS = ["v = d / t", "E = mc²", "∫ x dx", "c = λf", "√(a² + b²)", "S = πr²", "Δt = d/v", "n = c/v", "sen²x + cos²x = 1", "F = ma", "∑ xᵢ", "x² + y² = r²", "V = RI", "lim x→0", "dy/dx"];
/** quadro de fórmulas vindo ao encontro da câmera; `children` = a conta que importa, nítida no meio */
export const Equacoes: React.FC<{ t: number; children?: ReactNode }> = ({ t, children }) => {
  const { width: w, height: h } = useVideoConfig();
  return (
    <AbsoluteFill style={{ background: "radial-gradient(ellipse, #142036, #070B16)", overflow: "hidden" }}>
      {Array.from({ length: 34 }, (_, i) => {
        const z = (random(`z${i}`) + t / 9000) % 1, e = 0.25 / (1.04 - z);
        const x = (random(`qx${i}`) - 0.5) * w * 1.7, y = (random(`qy${i}`) - 0.5) * h * 1.7;
        return <div key={i} style={{ position: "absolute", left: w / 2 + x * e, top: h / 2 + y * e, transform: `translate(-50%,-50%) rotate(${(random(`qr${i}`) - 0.5) * 16}deg) scale(${e})`, fontFamily: "Georgia, serif", fontStyle: "italic", fontSize: 62, whiteSpace: "nowrap", color: "#DCE8FF", opacity: Math.min(1, z * 3) * (1 - prog(z, 0.82, 1)) * 0.5, filter: z > 0.6 ? `blur(${(z - 0.6) * 14}px)` : undefined }}>{FORMULAS[i % FORMULAS.length]}</div>;
      })}
      {children && <AbsoluteFill style={{ background: "radial-gradient(ellipse 55% 45%, rgba(7,11,22,.92) 30%, transparent)" }} />}
      {children}
    </AbsoluteFill>
  );
};

/** itens que entram e são riscados; `riscaMs` vazio = fica valendo (✓) */
export const ListaRiscada: React.FC<{ t: number; itens: { texto: string; emMs: number; riscaMs?: number }[]; largura?: number }> = ({ t, itens, largura = 520 }) => (
  <div style={{ width: largura, display: "flex", flexDirection: "column", gap: 20 }}>
    {itens.map((it, i) => {
      const e = outCubic(prog(t, it.emMs, it.emMs + 380)), r = it.riscaMs === undefined ? 0 : inOut(prog(t, it.riscaMs, it.riscaMs + 320)), ok = it.riscaMs === undefined;
      const cor = ok ? "#34D399" : colors.primary, selo = ok ? prog(t, it.emMs + 260, it.emMs + 620) : prog(t, it.riscaMs! + 220, it.riscaMs! + 560);
      return (
        <div key={i} style={{ position: "relative", boxSizing: "border-box", padding: "22px 28px", borderRadius: 20, background: "linear-gradient(120deg,#222B38,#151B24)", border: "1.5px solid rgba(244,239,230,.14)", boxShadow: "0 20px 40px rgba(0,0,0,.4)", opacity: e, transform: `translateY(${(1 - e) * 30}px)`, filter: e < 1 ? `blur(${(1 - e) * 8}px)` : undefined }}>
          <span style={{ ...titulo, position: "relative", fontSize: 38, color: colors.surface, opacity: mix(1, 0.5, r) }}>{it.texto}<span style={{ position: "absolute", left: -6, top: "54%", height: 5, borderRadius: 3, width: `calc(${r * 100}% + ${r * 12}px)`, background: colors.primary }} /></span>
          <svg width={48} height={48} viewBox="-24 -24 48 48" style={{ position: "absolute", right: 22, top: "calc(50% - 24px)", transform: `scale(${selo > 0 ? outBack(selo, 2.4) : 0})` }}><circle r={22} fill={cor} /><path d={ok ? "M-9 1L-3 8L10 -7" : "M-8 -8L8 8M8 -8L-8 8"} stroke={colors.surface} strokeWidth={5} strokeLinecap="round" strokeLinejoin="round" fill="none" /></svg>
        </div>
      );
    })}
  </div>
);

/* ---------- conversa e interface ---------- */

/** balões de conversa que estufam a partir do rabicho */
export const Baloes: React.FC<{ t: number; itens: { texto: string; lado: "e" | "d"; emMs: number }[]; largura?: number; corpo?: number }> = ({ t, itens, largura = 620, corpo = 38 }) => (
  <div style={{ width: largura, display: "flex", flexDirection: "column", gap: 20 }}>
    {itens.map((b, i) => {
      const k = prog(t, b.emMs, b.emMs + 420), d = b.lado === "d";
      return (
        <div key={i} style={{ alignSelf: d ? "flex-end" : "flex-start", maxWidth: "82%", padding: "20px 30px", borderRadius: 30, [d ? "borderBottomRightRadius" : "borderBottomLeftRadius"]: 6, background: d ? `linear-gradient(140deg,#FF7A6B,${colors.primary})` : "linear-gradient(140deg,#FFFDF8,#DDD5C5)", color: d ? colors.surface : colors.ink, ...titulo, fontSize: corpo, lineHeight: 1.15, boxShadow: "0 22px 44px rgba(0,0,0,.4)", opacity: prog(t, b.emMs, b.emMs + 140), transform: `scale(${k > 0 ? outBack(k, 1.8) : 0}) translateY(${Math.sin(t / 700 + i) * 3}px)`, transformOrigin: d ? "100% 100%" : "0 100%" }}>{b.texto}</div>
      );
    })}
  </div>
);

/** botão → bolinha → barra com etiqueta de % → ✓, com o cursor clicando */
export const BotaoEnvio: React.FC<{ t: number; clicaMs: number; fimMs: number; rotulo?: string }> = ({ t, clicaMs: c, fimMs: f, rotulo = "ENVIAR" }) => {
  const junta = inOut(prog(t, c + 60, c + 260)), abre = inOut(prog(t, c + 260, c + 460)), fecha = inOut(prog(t, f, f + 200));
  const p = inOut(prog(t, c + 440, f)), ok = prog(t, f + 160, f + 520);
  const w = mix(mix(mix(330, 110, junta), 520, abre), 130, fecha), h = mix(mix(110, 26, abre), 130, fecha);
  const toque = 1 - 0.07 * Math.sin(Math.PI * prog(t, c - 60, c + 120));
  const cur = outCubic(prog(t, c - 900, c - 80)), sai = prog(t, c + 200, c + 600);
  return (
    <div style={{ position: "relative", width: 560, height: 220, opacity: prog(t, 0, 250) }}>
      <div style={{ position: "absolute", left: 280 - w / 2, top: 110 - h / 2, width: w, height: h, borderRadius: mix(mix(30, 55, junta), 65, fecha), overflow: "hidden", transform: `scale(${toque})`, background: ok > 0 || fecha > 0.5 ? "#22C55E" : abre > 0.3 ? "rgba(244,239,230,.22)" : colors.primary, boxShadow: "0 24px 50px rgba(0,0,0,.45)" }}>
        {abre > 0.3 && fecha < 0.5 && <div style={{ width: `${p * 100}%`, height: "100%", background: colors.primary }} />}
        <div style={{ ...titulo, position: "absolute", inset: 0, display: "flex", alignItems: "center", justifyContent: "center", fontSize: 42, color: colors.surface, opacity: 1 - prog(junta, 0, 0.5), letterSpacing: 2 }}>{rotulo}</div>
        {ok > 0 && <svg viewBox="-50 -50 100 100" style={{ position: "absolute", inset: 0 }}><path d="M-20 2L-6 16L21 -13" fill="none" stroke="#fff" strokeWidth={10} strokeLinecap="round" strokeLinejoin="round" transform={`scale(${outBack(ok, 2.4)})`} /></svg>}
      </div>
      {abre >= 1 && fecha <= 0 && <div style={{ ...titulo, position: "absolute", left: 20 + 520 * p - 40, top: 36, width: 80, textAlign: "center", padding: "7px 0", borderRadius: 10, background: colors.accent, color: colors.ink, fontSize: 24, transform: `rotate(${(1 - p) * -9}deg)` }}>{Math.round(p * 100)}%</div>}
      <svg width={48} height={48} viewBox="0 0 24 24" style={{ position: "absolute", left: mix(620, 350, cur), top: mix(260, 130, cur), opacity: prog(t, 0, 200) * (1 - sai), transform: `scale(${toque})` }}><path d="M4 2l15 11-7 1-3 7z" fill="#fff" stroke={colors.ink} strokeWidth={1.4} strokeLinejoin="round" /></svg>
    </div>
  );
};

/** ícone cai, a pílula se abre inclinada, assenta e revela o texto */
export const Pilula: React.FC<{ t: number; icone: ReactNode; texto: string; corpo?: number }> = ({ t, icone, texto, corpo = 58 }) => {
  const a = outBack(prog(t, 260, 820), 1.1), w = texto.length * corpo * 0.6 + corpo * 0.7;
  return (
    <div style={{ display: "flex", alignItems: "center", padding: corpo * 0.28, borderRadius: corpo * 0.75, background: "#151B24", border: "2px solid rgba(244,239,230,.18)", boxShadow: "0 34px 70px rgba(0,0,0,.5)", transform: `rotate(${(1 - a) * -13}deg) scale(${outBack(prog(t, 0, 380), 1.8)})` }}>
      <div style={{ width: corpo * 1.35, height: corpo * 1.35, borderRadius: corpo * 0.48, background: colors.surface, display: "flex", alignItems: "center", justifyContent: "center", transform: `rotate(${(1 - a) * 200}deg)`, flex: "none" }}>{icone}</div>
      <div style={{ width: Math.max(0, w * a), overflow: "hidden", whiteSpace: "nowrap" }}><div style={{ ...titulo, fontSize: corpo, color: colors.surface, paddingLeft: corpo * 0.4, filter: a < 1 ? `blur(${Math.max(0, 1 - a) * 12}px)` : undefined }}>{texto}</div></div>
    </div>
  );
};

/** tarja com bolhas comendo a ponta; entra e sai pela esquerda */
export const Faixa: React.FC<{ t: number; titulo: string; sub?: string; saiMs?: number; largura?: number }> = ({ t, titulo: nome, sub, saiMs = 1e9, largura = 640 }) => {
  const x = mix(-largura - 120, 0, outCubic(prog(t, 0, 650))) - inOut(prog(t, saiMs, saiMs + 450)) * (largura + 160);
  return (
    <div style={{ position: "relative", width: largura, height: 116, transform: `translateX(${x}px)`, filter: "drop-shadow(0 14px 18px rgba(0,0,0,.45))" }}>
      <svg width={largura + 90} height={116} style={{ position: "absolute", overflow: "hidden" }}>
        <defs><linearGradient id="faixa"><stop offset="0" stopColor="#8E1D1D" /><stop offset="1" stopColor={colors.primary} /></linearGradient></defs>
        <rect width={largura - 60} height={116} fill="url(#faixa)" />
        {Array.from({ length: 26 }, (_, i) => { const u = (random(`b${i}`) + t / 2600) % 1; return <circle key={i} cx={largura - 72 + u * 130} cy={random(`by${i}`) * 116} r={(8 + random(`br${i}`) * 22) * (1 - u)} fill={colors.primary} />; })}
      </svg>
      <div style={{ position: "absolute", left: 34, top: sub ? 17 : 32, ...titulo, fontSize: 40, lineHeight: 1.1, color: colors.surface, whiteSpace: "nowrap" }}>{nome}{sub && <div style={{ fontFamily: fonts.mono, fontWeight: 600, fontSize: 21, marginTop: 6, opacity: 0.9 }}>{sub}</div>}</div>
    </div>
  );
};

/** barras de voz ou de telégrafo */
export const Espectro: React.FC<{ t: number; barras?: number; largura?: number; altura?: number; cor?: string; morse?: boolean }> = ({ t, barras = 34, largura = 620, altura = 120, cor = colors.accent, morse = false }) => (
  <div style={{ width: largura, height: altura, display: "flex", alignItems: "center", justifyContent: "space-between", opacity: prog(t, 0, 300) }}>
    {Array.from({ length: barras }, (_, i) => {
      const s = morse ? Math.floor(t / 120) - (barras - i) : 0;
      const v = morse ? (random(`mo${s}`) > 0.45 ? 0.5 : 0.05) : 0.15 + 0.85 * Math.abs(Math.sin(t / 140 + i * 0.9) * Math.sin(t / 310 + i * 0.37));
      return <div key={i} style={{ width: (largura / barras) * 0.6, height: v * altura, borderRadius: 99, background: cor, boxShadow: `0 0 12px ${cor}88` }} />;
    })}
  </div>
);

/* ---------- texto falado ---------- */
const limpa = (s: string) => s.toLowerCase().normalize("NFD").replace(/[^a-z0-9]/g, "");
type Grupo = { de: number; ate: number; palavras: Caption[] };
/** junta as palavras em frases curtas, quebrando na pontuação */
export const frases = (caps: Caption[], max: number): Grupo[] => {
  const g: Caption[][] = [[]];
  caps.forEach((c, i) => {
    const atual = g[g.length - 1];
    atual.push(c);
    const falta = caps.slice(i + 1).findIndex((x) => /[.!?:]$/.test(x.text.trim())) + 1; // não deixa palavra órfã
    if (/[.!?:]$/.test(c.text.trim()) || (/,$/.test(c.text.trim()) && atual.length >= max * 0.5) || (atual.length >= max && falta > 2)) g.push([]);
  });
  const cheios = g.filter((x) => x.length);
  return cheios.map((p, i) => ({ de: p[0].startMs - 60, ate: Math.min(cheios[i + 1]?.[0].startMs ?? 1e9, p[p.length - 1].endMs + 1100) - 60, palavras: p }));
};
/** cada palavra entra desfocada no instante em que é dita; as de `destaque` ganham cor */
export const TextoFalado: React.FC<{ ms: number; caps: Caption[]; destaque?: string[]; corpo?: number; max?: number; largura?: number; claro?: boolean }> = ({ ms, caps, destaque = [], corpo = 54, max = 7, largura = 640, claro = false }) => {
  const f = frases(caps, max).find((x) => ms >= x.de && ms < x.ate);
  if (!f) return null;
  const alvo = new Set(destaque.map(limpa));
  return (
    <div style={{ width: largura, textAlign: "center", textWrap: "balance", wordSpacing: 0, fontSize: corpo, lineHeight: 1.14, opacity: 1 - prog(ms, f.ate - 110, f.ate) }}>
      {f.palavras.map((c, i) => {
        const k = outCubic(prog(ms, c.startMs - 60, c.startMs + 220));
        return <span key={i}><span style={{ ...titulo, display: "inline-block", color: alvo.has(limpa(c.text)) ? (claro ? colors.primary : "#FF7A5C") : claro ? colors.ink : colors.surface, opacity: k, transform: `translateY(${(1 - k) * corpo * 0.35}px)`, filter: k < 1 ? `blur(${(1 - k) * 9}px)` : undefined, textShadow: claro ? "0 0 14px #F4EFE6, 0 0 6px #F4EFE6" : "0 2px 14px rgba(0,0,0,.85), 0 0 3px rgba(0,0,0,.6)" }}>{c.text.trim()}</span>{" "}</span>;
      })}
    </div>
  );
};
