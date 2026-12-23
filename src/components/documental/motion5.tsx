/**
 * Motion graphics 2D, quarta leva (1/2): cinema, mistério, passagens entre cenas e jogos.
 * Mesma regra de motion.tsx: `t` = ms desde a entrada, tudo determinístico. Guia: docs/motion-graphics.md.
 */
import { type CSSProperties, type ReactNode, useEffect, useId, useLayoutEffect, useMemo, useRef, useState } from "react";
import { AbsoluteFill, cancelRender, continueRender, delayRender, random, useVideoConfig } from "remotion";
import { inOut, mix, outCubic, prog } from "../../lib/globo";
import { colors, fonts } from "../../theme/tokens";
import { cabendo, num, outBack, titulo } from "./motion";
import { FundoPapel, Rabisco } from "./motion3";
import { SILHUETAS } from "./motion4";

export const MONO: CSSProperties = { fontFamily: fonts.mono, fontWeight: 600 };
const resto = (a: number, n: number) => ((a % n) + n) % n;

/** canvas redesenhado a cada quadro, em 1,5× (nítido em 1080p) */
export const Tela: React.FC<{ desenha: (g: CanvasRenderingContext2D, w: number, h: number) => void; style?: CSSProperties }> = ({ desenha, style }) => {
  const { width: w, height: h } = useVideoConfig(), ref = useRef<HTMLCanvasElement>(null);
  useLayoutEffect(() => { const g = ref.current?.getContext("2d"); if (!g) return; g.setTransform(1.5, 0, 0, 1.5, 0, 0); g.clearRect(0, 0, w, h); desenha(g, w, h); });
  return <canvas ref={ref} width={w * 1.5} height={h * 1.5} style={{ position: "absolute", width: w, height: h, ...style }} />;
};

/* ---------- cinema ---------- */

/** brasas subindo: pôr por cima de qualquer cena */
export const Brasas: React.FC<{ t: number; qtd?: number; cor?: string }> = ({ t, qtd = 70, cor = "255,130,50" }) => (
  <Tela style={{ mixBlendMode: "screen" }} desenha={(g, w, h) => { for (let i = 0; i < qtd; i++) { const v = 0.4 + random(`bv${i}`), y = h * 1.05 - resto(random(`by${i}`) * h * 1.1 + t * 0.09 * v, h * 1.1), x = random(`bx${i}`) * w + Math.sin(t / 700 / v + i) * 34, r = 0.8 + random(`br${i}`) * 2.8, a = Math.min(1, y / (h * 0.7)) * (0.5 + 0.5 * Math.sin(t / 130 + i * 3)); g.fillStyle = `rgba(${cor},${a * 0.22})`; g.beginPath(); g.arc(x, y, r * 4, 0, 7); g.fill(); g.fillStyle = `rgba(255,225,170,${a})`; g.beginPath(); g.ellipse(x, y, r * 0.7, r * 1.7, Math.sin(t / 300 + i) * 0.7, 0, 7); g.fill(); } }} />
);

/** névoa escura que respira, para fundo de título */
export const Nevoa: React.FC<{ t: number; cor?: string; children?: ReactNode }> = ({ t, cor = "120,24,20", children }) => (
  <AbsoluteFill style={{ background: "#07080C", overflow: "hidden" }}>{Array.from({ length: 7 }, (_, i) => <div key={i} style={{ position: "absolute", left: `${random(`nx${i}`) * 100}%`, top: `${20 + random(`ny${i}`) * 70}%`, width: "85%", height: "75%", background: `radial-gradient(ellipse, rgba(${cor},${0.2 + 0.1 * Math.sin(t / 1100 + i)}), transparent 65%)`, transform: `translate(-50%,-50%) translate(${Math.sin(t / 2400 + i * 2) * 130}px,${Math.cos(t / 2900 + i) * 60}px)` }} />)}{children}</AbsoluteFill>
);

/** título de trailer: letras saem do escuro, o espaço abre devagar e um fio de luz atravessa */
export const TituloTrailer: React.FC<{ t: number; texto: string; sub?: string; corpo?: number; saiMs?: number }> = ({ t, texto, sub, corpo: pedido = 118, saiMs = 1e9 }) => {
  const { width: w } = useVideoConfig(), corpo = Math.min(pedido, (w * 0.88) / (texto.length * 0.74)), s = prog(t, saiMs, saiMs + 500), luz = prog(t, 500, 1900);
  return (
    <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", opacity: 1 - s, filter: s ? `blur(${s * 14}px)` : undefined }}>
      <div style={{ position: "relative", ...titulo, fontSize: corpo, lineHeight: 1.1, letterSpacing: corpo * (0.1 + t / 60000), marginRight: -corpo * 0.1, whiteSpace: "nowrap", transform: `scale(${1 + t / 45000})` }}>
        {[...texto].map((c, i) => { const e = outCubic(prog(t, random(`tl${i}`) * 650, random(`tl${i}`) * 650 + 700)); return <span key={i} style={{ display: "inline-block", whiteSpace: "pre", opacity: e, filter: `blur(${(1 - e) * 16}px)`, transform: `scale(${mix(1.5, 1, e)})`, color: "transparent", backgroundImage: "linear-gradient(#FFFDF6 20%,#A9ADB8 58%,#4F5563)", backgroundClip: "text", WebkitBackgroundClip: "text" }}>{c}</span>; })}
        <div style={{ position: "absolute", left: `${mix(-10, 110, luz)}%`, top: "50%", width: 620, height: 5, background: "linear-gradient(90deg,transparent,#FFE2B0,transparent)", transform: "translate(-50%,-50%)", opacity: Math.sin(Math.PI * luz), boxShadow: "0 0 50px 14px rgba(255,150,60,.55)", mixBlendMode: "screen" }} />
      </div>
      {sub && <div style={{ ...MONO, fontSize: 25, letterSpacing: 9, color: "#B9BDC8", marginTop: 22, opacity: prog(t, 1000, 1700) }}>{sub}</div>}
    </AbsoluteFill>
  );
};

/** palavra que se forma de grãos soprados (e se desfaz a partir de `saiMs`) */
export const TituloAreia: React.FC<{ t: number; texto: string; corpo?: number; durMs?: number; saiMs?: number; cor?: string }> = ({ t, texto, corpo = 190, durMs = 1900, saiMs = 1e9, cor = "#E9C68C" }) => {
  const { width: w, height: h } = useVideoConfig(), fonte = `700 ${corpo}px ${fonts.heading}`, [pronta, setPronta] = useState(false), [espera] = useState(() => delayRender("fonte do TituloAreia"));
  useEffect(() => { document.fonts.load(fonte, texto).then(() => { setPronta(true); continueRender(espera); }).catch(cancelRender); }, [espera, fonte, texto]);
  const pontos = useMemo(() => {
    if (!pronta) return [];
    const c = document.createElement("canvas"); c.width = w; c.height = h;
    const g = c.getContext("2d", { willReadFrequently: true }); if (!g) return [];
    g.font = fonte; const lt = g.measureText(texto).width, k = Math.min(1, (w * 0.88) / lt); g.translate(w / 2, h / 2); g.scale(k, k); g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(texto, 0, 0);
    const d = g.getImageData(0, 0, w, h).data, p: [number, number][] = [];
    for (let y = 0; y < h; y += 3) for (let x = 0; x < w; x += 3) if (d[(y * w + x) * 4 + 3] > 120) p.push([x, y]);
    return p;
  }, [pronta, w, h, fonte, texto]);
  return <Tela desenha={(g) => { g.fillStyle = cor; pontos.forEach(([x, y], i) => { const a = random(`a${i}`), b = random(`b${i}`), ini = (x / w) * durMs * 0.45 + a * durMs * 0.2, e = outCubic(prog(t, ini, ini + durMs * 0.5)), s0 = saiMs + (x / w) * 700 + a * 300, s = prog(t, s0, s0 + 900) ** 2, f = 1 - e + s, dx = (-(1 - e) * (320 + b * 380) + s * (260 + b * 420)), dy = Math.sin(f * 5 + a * 6) * 90 * f + (b - 0.5) * 260 * f; g.globalAlpha = Math.max(0, Math.min(1, e * 1.6) * (1 - s)); const r = 1.5 + b * 1.4 + f; g.fillRect(x + dx, y + dy, r, r); }); }} />;
};

/** facho de lanterna revelando a cena; `onde(t)` em px */
export const Lanterna: React.FC<{ t: number; children: ReactNode; onde: (t: number) => [number, number]; raio?: number }> = ({ t, children, onde, raio = 230 }) => {
  const [x, y] = onde(t), r = raio * (0.97 + 0.03 * Math.sin(t / 70)) * (random(`la${Math.floor(t / 70)}`) > 0.96 ? 0.6 : 1);
  return <AbsoluteFill style={{ background: "#000", overflow: "hidden" }}>{children}<AbsoluteFill style={{ background: `radial-gradient(ellipse ${r * 1.15}px ${r}px at ${x}px ${y}px, rgba(255,240,200,.1) 0, rgba(0,0,0,.08) 62%, rgba(0,0,0,.72) 82%, rgba(0,0,0,.965) 105%)` }} /></AbsoluteFill>;
};

/** silhuetas que entram de trás da luz vermelha; `alvo` acende uma delas */
export const Suspeitos: React.FC<{ t: number; qtd?: number; alvo?: number; alvoMs?: number; texto?: string }> = ({ t, qtd = 5, alvo, alvoMs = 1900, texto }) => {
  const { width: w, height: h } = useVideoConfig(), H = Math.min(h * 0.62, (w / qtd) * 2.1), k = prog(t, alvoMs, alvoMs + 350);
  return (
    <AbsoluteFill style={{ background: "radial-gradient(ellipse 70% 80% at 50% 45%, #E01B1B, #7A0808 60%, #240203)", overflow: "hidden" }}>
      <AbsoluteFill style={{ background: "repeating-linear-gradient(rgba(0,0,0,.2) 0 5px, transparent 5px 46px)" }} />
      <svg width={w} height={h} style={{ position: "absolute" }}>{Array.from({ length: qtd }, (_, i) => { const e = outCubic(prog(t, i * 170, i * 170 + 1000)), alt = H * (0.86 + random(`su${i}`) * 0.16), x = (w * (i + 0.5)) / qtd, eu = i === alvo; return <g key={i} transform={`translate(${mix(x, w / 2, (1 - e) * 0.5)} ${h * 0.93}) scale(${(alt / 100) * mix(1.9, 1, e)})`} opacity={e * (alvo !== undefined && !eu ? 1 - k * 0.65 : 1)}><path d={SILHUETAS.pessoa.d} fill={eu && k > 0.5 ? colors.surface : "#120102"} />{i % 2 === 0 && <path d="M-17 -94Q0 -89 17 -94L10 -97L8 -108Q0 -104 -8 -108L-10 -97Z" fill={eu && k > 0.5 ? colors.surface : "#120102"} />}</g>; })}</svg>
      {texto && <div style={{ ...titulo, position: "absolute", top: h * 0.08, left: 0, right: 0, textAlign: "center", fontSize: 66, color: colors.surface, opacity: k }}>{texto}</div>}
      <AbsoluteFill style={{ background: "radial-gradient(ellipse 70% 70%, transparent 45%, rgba(0,0,0,.7))" }} />
    </AbsoluteFill>
  );
};

/** mapa do tesouro inventado: tracejado percorre os pontos e o X é riscado no fim */
export const MapaTesouro: React.FC<{ t: number; durMs?: number; pontos?: [number, number][] }> = ({ t, durMs = 2600, pontos = [[0.1, 0.78], [0.24, 0.5], [0.4, 0.68], [0.55, 0.36], [0.7, 0.56], [0.84, 0.3]] }) => {
  const { width: w, height: h } = useVideoConfig(), id = useId().replace(/:/g, ""), p = pontos.map(([a, b]) => [a * w, b * h]), d = p.slice(1).reduce((s, [x, y], i) => { const [a, b] = p[i], m = (a + x) / 2; return `${s}C${m} ${b} ${m} ${y} ${x} ${y}`; }, `M${p[0].join(" ")}`), k = inOut(prog(t, 300, 300 + durMs)), [fx, fy] = p[p.length - 1];
  return (
    <FundoPapel cor="#D8B878"><AbsoluteFill style={{ transform: `scale(${1.03 + t / 60000}) rotate(-0.8deg)` }}><svg width={w} height={h} style={{ position: "absolute", overflow: "visible" }}>
      <g fill="none" stroke="#5B3A18" strokeWidth={3} strokeLinecap="round" opacity={0.75}>{Array.from({ length: 13 }, (_, i) => { const x = random(`mx${i}`) * w, y = random(`my${i}`) * h, s = 0.6 + random(`ms${i}`) * 0.8; return p.some(([a, b]) => Math.hypot(a - x, b - y) < 95) ? null : <path key={i} transform={`translate(${x} ${y}) scale(${s})`} d={i % 3 ? "M-42 20Q-20 -32 0 -34Q18 -30 44 20M0 -34Q-6 -12 6 4M14 -18Q14 -4 24 8" : "M-40 0q10 -11 20 0t20 0t20 0M-28 15q10 -11 20 0t20 0"} />; })}
        <g transform={`translate(${w * 0.09} ${h * 0.2})`}><circle r={46} /><path d="M0 -66L9 -9L66 0L9 9L0 66L-9 9L-66 0L-9 -9Z" fill="#5B3A18" fillOpacity={0.25} /></g></g>
      <mask id={id} maskUnits="userSpaceOnUse" x={0} y={0} width={w} height={h}><path d={d} fill="none" stroke="#fff" strokeWidth={26} pathLength={1} strokeDasharray={`${k} 2`} /></mask><path d={d} mask={`url(#${id})`} fill="none" stroke="#B4231F" strokeWidth={8} strokeLinecap="round" strokeDasharray="20 20" /><circle cx={p[0][0]} cy={p[0][1]} r={12} fill="#B4231F" />
    </svg>{[0, 1].map((i) => <div key={i} style={{ position: "absolute", left: fx - 42, top: fy - 42, transform: i ? "scaleX(-1)" : undefined }}><Rabisco t={t - durMs - 350 - i * 200} tipo="sublinhado" largura={84} altura={84} durMs={180} cor="transparent" /><svg width={84} height={84} style={{ position: "absolute", inset: 0, overflow: "visible" }}><path d="M4 6Q40 38 80 80" fill="none" stroke="#B4231F" strokeWidth={15} strokeLinecap="round" pathLength={1} strokeDasharray={`${prog(t, durMs + 350 + i * 200, durMs + 520 + i * 200)} 2`} opacity={t > durMs + 350 + i * 200 ? 1 : 0} /></svg></div>)}</AbsoluteFill></FundoPapel>
  );
};

/** "vertigem": o fundo corre para longe enquanto a pessoa fica do mesmo tamanho */
export const Vertigem: React.FC<{ t: number; durMs?: number; fundo: ReactNode; frente: ReactNode }> = ({ t, durMs = 2600, fundo, frente }) => { const k = inOut(prog(t, 200, durMs)); return <AbsoluteFill style={{ overflow: "hidden" }}><AbsoluteFill style={{ transform: `scale(${mix(2.1, 1.02, k)})` }}>{fundo}</AbsoluteFill><AbsoluteFill style={{ transform: `scale(${mix(1, 1.05, k)})`, transformOrigin: "50% 100%" }}>{frente}</AbsoluteFill><AbsoluteFill style={{ background: `radial-gradient(ellipse 60% 65%, transparent 50%, rgba(0,0,0,${0.3 + k * 0.4}))` }} /></AbsoluteFill>; };

/** vazamento de luz de filme, por cima da cena */
export const VazaLuz: React.FC<{ t: number; forca?: number }> = ({ t, forca = 1 }) => <AbsoluteFill style={{ mixBlendMode: "screen", opacity: forca, overflow: "hidden", pointerEvents: "none" }}>{["255,110,30", "255,40,90", "255,200,90", "90,60,255"].map((c, i) => <div key={i} style={{ position: "absolute", left: `${50 + Math.sin(t / (900 + i * 260) + i * 2) * 60}%`, top: `${30 + Math.cos(t / (1200 + i * 200) + i) * 45}%`, width: "70%", height: "120%", transform: "translate(-50%,-50%) rotate(24deg)", background: `radial-gradient(ellipse, rgba(${c},${0.4 + 0.25 * Math.sin(t / 330 + i * 1.7)}), transparent 62%)` }} />)}</AbsoluteFill>;

/** tarjas de cinema que fecham o quadro */
export const Tarjas: React.FC<{ t: number; altura?: number; saiMs?: number }> = ({ t, altura = 0.12, saiMs = 1e9 }) => { const k = inOut(prog(t, 0, 600)) * (1 - inOut(prog(t, saiMs, saiMs + 500))); return <>{["top", "bottom"].map((l) => <div key={l} style={{ position: "absolute", left: 0, right: 0, [l]: 0, height: `${altura * 100 * k}%`, background: "#000" }} />)}</>; };

/** palavras num tambor: a do centro acende */
export const Tambor: React.FC<{ t: number; palavras: string[]; passoMs?: number; corpo?: number; cor?: string }> = ({ t, palavras, passoMs = 480, corpo = 92, cor = colors.primary }) => {
  const n = palavras.length, i0 = Math.floor(t / passoMs), pos = Math.min(n - 1, i0 + inOut(prog(t % passoMs, passoMs * 0.45, passoMs)));
  return <div style={{ position: "relative", width: 0, height: 0 }}><svg width={60} height={60} viewBox="0 0 24 24" style={{ position: "absolute", left: -corpo * 3.6, top: -30 }}><path d="M3 12H20M13 5L20 12L13 19" stroke={cor} strokeWidth={3.4} fill="none" strokeLinecap="round" strokeLinejoin="round" /></svg>{palavras.map((p, i) => { const d = i - pos, a = Math.abs(d); return a < 4 && <div key={i} style={{ ...titulo, position: "absolute", left: -corpo * 2.6, top: -corpo * 0.6, fontSize: corpo, lineHeight: 1.2, whiteSpace: "nowrap", color: a < 0.5 ? colors.surface : "#7C8593", opacity: Math.max(0, 1 - a * 0.3), filter: a > 0.5 ? `blur(${a * 1.6}px)` : undefined, transformOrigin: `${-corpo * 5}px 50%`, transform: `rotate(${d * 9.5}deg)` }}>{p}</div>; })}</div>;
};

/** parede de texto correndo em faixas, com uma linha acesa */
export const MuroTexto: React.FC<{ t: number; texto: string; linhas?: number; cor?: string }> = ({ t, texto, linhas = 7, cor = colors.primary }) => { const { height: h } = useVideoConfig(), c = h / linhas; return <AbsoluteFill style={{ background: colors.ink, overflow: "hidden" }}>{Array.from({ length: linhas }, (_, i) => { const m = i === Math.floor(linhas / 2), e = outCubic(prog(t, i * 50, i * 50 + 450)); return <div key={i} style={{ ...titulo, height: c, lineHeight: `${c}px`, fontSize: c * 0.92, whiteSpace: "nowrap", color: m ? colors.ink : "transparent", WebkitTextStroke: m ? undefined : `2px rgba(244,239,230,.4)`, background: m ? cor : undefined, transform: `translateX(${(i % 2 ? -1 : 1) * (1 - e) * 1500 + (i % 2 ? -(t * 0.12) : t * 0.12 - 900)}px)`, width: "400%" }}>{Array(16).fill(texto).join("  •  ")}</div>; })}</AbsoluteFill>; };

/** abertura anos 80: grade correndo, sol listrado e título cromado */
export const TituloRetro: React.FC<{ t: number; texto: string; sub?: string; corpo?: number }> = ({ t, texto, sub, corpo: pedido = 150 }) => {
  const { width: w, height: h } = useVideoConfig(), corpo = Math.min(pedido, (w * 0.86) / (texto.length * 0.6)), hz = h * 0.62, e = outCubic(prog(t, 250, 1000)), R = Math.min(w, h) * 0.3;
  return (
    <AbsoluteFill style={{ background: "linear-gradient(#0B0420,#3A0B4E 45%,#C22A6B 62%,#0B0420 62%)", overflow: "hidden" }}>
      <svg width={w} height={h} style={{ position: "absolute" }}><defs><linearGradient id="tr-sol" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#FFE36B" /><stop offset="1" stopColor="#FF3D81" /></linearGradient></defs>
        {Array.from({ length: 60 }, (_, i) => <circle key={i} cx={random(`rx${i}`) * w} cy={random(`ry${i}`) * h * 0.45} r={1.3} fill="#fff" opacity={0.3 + 0.7 * Math.abs(Math.sin(t / 500 + i))} />)}
        <circle cx={w / 2} cy={hz - R * 0.45} r={R} fill="url(#tr-sol)" />{Array.from({ length: 7 }, (_, i) => <rect key={i} x={0} y={hz - R * 0.75 + i * R * 0.16 + ((t / 60) % (R * 0.16))} width={w} height={3 + i * 2.2} fill="#5A1257" clipPath="url(#tr-c)" />)}<clipPath id="tr-c"><circle cx={w / 2} cy={hz - R * 0.45} r={R + 1} /></clipPath>
        <rect y={hz} width={w} height={h - hz} fill="#0B0420" /><g stroke="#FF4FA3" strokeWidth={2.5}>{Array.from({ length: 33 }, (_, i) => <path key={i} d={`M${w / 2 + (i - 16) * w * 0.035} ${hz}L${w / 2 + (i - 16) * w * 0.3} ${h}`} opacity={0.75} />)}{Array.from({ length: 12 }, (_, i) => { const z = ((i + (t / 420) % 1) / 12) ** 2.4; return <path key={i} d={`M0 ${hz + z * (h - hz)}H${w}`} opacity={0.3 + z} />; })}</g></svg>
      <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", flexDirection: "column" }}><div style={{ ...titulo, fontSize: corpo, lineHeight: 1, letterSpacing: -3, whiteSpace: "nowrap", color: "transparent", backgroundImage: "linear-gradient(#FFFFFF 14%,#7FDBFF 46%,#3B2A9E 50%,#FF8CC6 55%,#FFF6D8 86%)", backgroundClip: "text", WebkitBackgroundClip: "text", filter: "drop-shadow(0 0 2px #fff) drop-shadow(0 7px 0 #2A0B4A) drop-shadow(0 0 26px rgba(20,4,50,.9))", transform: `perspective(900px) translateZ(${(1 - e) * -2600}px) rotateX(${mix(60, 14, e)}deg)`, opacity: e }}>{texto}</div>{sub && <div style={{ ...MONO, marginTop: 60, fontSize: 30, letterSpacing: 6, color: "#fff", opacity: t > 1200 && Math.floor(t / 420) % 2 ? 1 : 0 }}>{sub}</div>}</AbsoluteFill>
    </AbsoluteFill>
  );
};

/* ---------- tela, fita e câmera ---------- */

/** imagem quebrando: cópias deslocadas em fatias e canais separados. `forca` 0–1 */
export const Falha: React.FC<{ t: number; forca: number; children: ReactNode }> = ({ t, forca, children }) => {
  const q = Math.floor(t / 55); if (forca <= 0.01) return <AbsoluteFill>{children}</AbsoluteFill>;
  return <AbsoluteFill style={{ overflow: "hidden", background: "#000" }}><AbsoluteFill>{children}</AbsoluteFill>{[["#f00", 1], ["#0ff", -1]].map(([c, l]) => <AbsoluteFill key={c} style={{ transform: `translateX(${+l * forca * (10 + random(`ff${q}`) * 22)}px)`, mixBlendMode: "screen", opacity: 0.55, isolation: "isolate" }}>{children}<AbsoluteFill style={{ background: String(c), mixBlendMode: "multiply" }} /></AbsoluteFill>)}{Array.from({ length: 7 }, (_, i) => { const y = random(`fy${q}${i}`) * 100, a = random(`fa${q}${i}`) * 9; return random(`fz${q}${i}`) < forca && <AbsoluteFill key={i} style={{ clipPath: `inset(${y}% 0 ${Math.max(0, 100 - y - a)}% 0)`, transform: `translateX(${(random(`fx${q}${i}`) - 0.5) * 340 * forca}px)` }}>{children}</AbsoluteFill>; })}</AbsoluteFill>;
};

/** fita antiga por cima da cena: linhas, faixa de rastreio e letreiro do aparelho */
export const Fita: React.FC<{ t: number; estado?: string; canto?: string; children?: ReactNode }> = ({ t, estado = "PLAY ►", canto = "", children }) => {
  const q = Math.floor(t / 50), y = resto(t / 26, 130) - 15, s = Math.floor(t / 1000), l: CSSProperties = { ...MONO, position: "absolute", fontSize: 42, color: "#fff", textShadow: "3px 0 #f0f8, -3px 0 #0ff8, 0 0 9px #fff8" };
  return <AbsoluteFill style={{ overflow: "hidden" }}><AbsoluteFill style={{ filter: "saturate(1.35) contrast(1.08) blur(.7px)", transform: `translateX(${Math.sin(t / 37) * 1.2}px)` }}>{children}</AbsoluteFill><AbsoluteFill style={{ background: "repeating-linear-gradient(rgba(0,0,0,.24) 0 2px, transparent 2px 5px)" }} /><div style={{ position: "absolute", left: 0, right: 0, top: `${y}%`, height: "11%", overflow: "hidden", backdropFilter: "hue-rotate(40deg) brightness(1.3)", background: "rgba(255,255,255,.08)" }}>{Array.from({ length: 26 }, (_, i) => <div key={i} style={{ position: "absolute", left: `${random(`vx${q}${i}`) * 100}%`, top: `${random(`vy${q}${i}`) * 100}%`, width: 20 + random(`vw${q}${i}`) * 150, height: 3, background: "#fff", opacity: 0.75 }} />)}</div><div style={{ ...l, left: 56, top: 44, opacity: Math.floor(t / 600) % 4 === 3 ? 0 : 1 }}>{estado}</div><div style={{ ...l, right: 56, top: 44 }}>{canto}</div><div style={{ ...l, left: 56, bottom: 62 }}>{`SP 0:00:${String(s % 60).padStart(2, "0")}`}</div></AbsoluteFill>;
};

/** televisor de tubo: liga num risco, desliga num ponto (`desligaMs`) */
export const Tubo: React.FC<{ t: number; children: ReactNode; desligaMs?: number }> = ({ t, children, desligaMs = 1e9 }) => {
  const a = prog(t, 0, 160), b = outCubic(prog(t, 160, 480)), c = prog(t, desligaMs, desligaMs + 180), d = prog(t, desligaMs + 180, desligaMs + 340), sx = Math.max(0.004, a * (1 - d)), sy = Math.max(0.005, b * (1 - c * 0.995));
  return <AbsoluteFill style={{ background: "#0B0A0C" }}><div style={{ position: "absolute", inset: "4% 5%", borderRadius: "7% / 9%", overflow: "hidden", background: "#050607", boxShadow: "0 0 0 16px #25222B, 0 0 0 20px #0A090C, 0 0 90px rgba(90,170,255,.22)" }}><AbsoluteFill style={{ transform: `scale(${sx},${sy})`, filter: `brightness(${1 + (1 - b) * 5 + c * 5}) contrast(1.1)`, opacity: d >= 1 ? 0 : 1 }}>{children}</AbsoluteFill><AbsoluteFill style={{ background: "repeating-linear-gradient(rgba(0,0,0,.28) 0 2px, transparent 2px 4px)" }} /><AbsoluteFill style={{ background: "radial-gradient(ellipse, transparent 58%, rgba(0,0,0,.7)), linear-gradient(155deg, rgba(255,255,255,.13), transparent 32%)" }} /></div></AbsoluteFill>;
};

export type Caixa = { x: number; y: number; w: number; h: number; rotulo: string; emMs: number; cor?: string };
/** visor de câmera ou vigilância; `caixas` (frações da tela) marcam o que foi "detectado" */
export const Visor: React.FC<{ t: number; children?: ReactNode; modo?: "filmadora" | "vigilancia"; nome?: string; hora?: string; caixas?: Caixa[] }> = ({ t, children, modo = "filmadora", nome = "CAM 04", hora = "", caixas = [] }) => {
  const vg = modo === "vigilancia", s = Math.floor(t / 1000), q = Math.floor((t % 1000) / (1000 / 30)), M: CSSProperties = { ...MONO, position: "absolute", fontSize: 27, color: "#fff", textShadow: "0 1px 5px #000" }, dd = (n: number) => String(n).padStart(2, "0");
  return (
    <AbsoluteFill style={{ overflow: "hidden", background: "#0A0D12" }}>
      <AbsoluteFill style={{ filter: vg ? "grayscale(1) contrast(1.25) brightness(.85)" : undefined }}>{children}</AbsoluteFill>
      {vg && <AbsoluteFill style={{ background: "repeating-linear-gradient(rgba(0,0,0,.25) 0 2px, transparent 2px 4px)" }} />}
      <svg width="100%" height="100%" viewBox="0 0 100 100" preserveAspectRatio="none" style={{ position: "absolute" }}>{[[3, 5, 1, 1], [97, 5, -1, 1], [3, 95, 1, -1], [97, 95, -1, -1]].map(([x, y, a, b], i) => <path key={i} d={`M${x} ${y + b * 7}V${y}H${x + a * 5}`} fill="none" stroke="#fff" strokeWidth={3.5} vectorEffect="non-scaling-stroke" />)}{!vg && <path d="M46 44V41H48.5M51.5 41H54V44M54 56V59H51.5M48.5 59H46V56M49.2 50H50.8M50 48.8V51.2" fill="none" stroke="#fff" strokeWidth={2.5} vectorEffect="non-scaling-stroke" />}</svg>
      <div style={{ ...M, left: "5.5%", top: "8%" }}>{nome}</div><div style={{ ...M, right: "5.5%", top: "8%", display: "flex", alignItems: "center", gap: 12 }}><span style={{ width: 20, height: 20, borderRadius: 20, background: "#FF2B2B", opacity: Math.floor(t / 500) % 2 ? 0.15 : 1 }} />REC</div><div style={{ ...M, left: "5.5%", bottom: "8%" }}>{hora}</div><div style={{ ...M, right: "5.5%", bottom: "8%" }}>{`00:00:${dd(s)}:${dd(q)}`}</div>
      {caixas.map((c, i) => { const e = outBack(prog(t, c.emMs, c.emMs + 260)), cor = c.cor ?? "#39FF88"; return t > c.emMs && <div key={i} style={{ position: "absolute", left: `${c.x * 100}%`, top: `${c.y * 100}%`, width: `${c.w * 100}%`, height: `${c.h * 100}%`, transform: `scale(${mix(1.5, 1, e)})`, border: `3px solid ${cor}`, boxSizing: "border-box", boxShadow: `0 0 16px ${cor}66`, opacity: Math.floor((t - c.emMs) / 70) === 1 ? 0.2 : 1 }}><div style={{ ...MONO, position: "absolute", left: -3, bottom: "100%", padding: "3px 10px", background: cor, color: "#04140B", fontSize: 21, whiteSpace: "nowrap" }}>{c.rotulo.slice(0, Math.ceil(prog(t, c.emMs + 100, c.emMs + 500) * c.rotulo.length))}</div></div>; })}
    </AbsoluteFill>
  );
};

/** passagem que mexe nas duas cenas (diferente de `Transicao`, que cobre a tela). Trocar no meio de `durMs`. */
export const Passagem: React.FC<{ t: number; durMs?: number; tipo: "chicote" | "zoom" | "giro" | "falha" | "tinta" | "blocos"; de: ReactNode; para: ReactNode }> = ({ t, durMs = 700, tipo, de, para }) => {
  const { width: w, height: h } = useVideoConfig(), id = useId().replace(/:/g, ""), k = prog(t, 0, durMs), e = inOut(k), v = Math.sin(Math.PI * k), meio = e >= 0.5;
  if (k <= 0) return <AbsoluteFill>{de}</AbsoluteFill>;
  if (k >= 1) return <AbsoluteFill>{para}</AbsoluteFill>;
  if (tipo === "chicote") return <AbsoluteFill style={{ overflow: "hidden", filter: `url(#${id})` }}><svg width={0} height={0} style={{ position: "absolute" }}><filter id={id} x="0" y="0" width="1" height="1"><feGaussianBlur stdDeviation={`${v * 55} 0`} /></filter></svg><AbsoluteFill style={{ transform: `translateX(${-e * w}px)` }}>{de}</AbsoluteFill><AbsoluteFill style={{ transform: `translateX(${(1 - e) * w}px)` }}>{para}</AbsoluteFill></AbsoluteFill>;
  if (tipo === "zoom" || tipo === "giro") { const g = tipo === "giro" ? 1 : 0; return <AbsoluteFill style={{ overflow: "hidden", background: "#000", filter: `blur(${v * 9}px)` }}><AbsoluteFill style={{ filter: `brightness(${1 - v * 0.55})` }}>{meio ? para : de}</AbsoluteFill><AbsoluteFill style={{ transform: meio ? `scale(${mix(0.45, 1, (e - 0.5) * 2)}) rotate(${g * (1 - e) * -70}deg)` : `scale(${mix(1, 3.4, e * 2)}) rotate(${g * e * 70}deg)` }}>{meio ? para : de}</AbsoluteFill></AbsoluteFill>; }
  if (tipo === "falha") return <Falha t={t} forca={v}>{(meio ? 1 : 0) !== (random(`pf${Math.floor(t / 60)}`) < v * 0.3 ? 1 : 0) ? para : de}</Falha>;
  if (tipo === "blocos") { const c = Math.round(w / 80), l = Math.round(h / 80); return <AbsoluteFill>{de}<AbsoluteFill style={{ clipPath: `path("${Array.from({ length: c * l }, (_, i) => { const x = i % c, y = Math.floor(i / c); return random(`pb${i}`) * 0.55 + (x / c) * 0.4 < k ? `M${(x * w) / c} ${(y * h) / l}h${w / c + 1}v${h / l + 1}h${-w / c - 1}Z` : ""; }).join("") || "M0 0"}")` }}>{para}</AbsoluteFill></AbsoluteFill>; }
  return <AbsoluteFill>{de}<svg width={w} height={h} style={{ position: "absolute" }}><filter id={`${id}f`} x="-20%" y="-20%" width="140%" height="140%"><feTurbulence type="fractalNoise" baseFrequency="0.011" numOctaves={4} seed={7} /><feDisplacementMap in="SourceGraphic" scale={230} xChannelSelector="R" yChannelSelector="G" /><feGaussianBlur stdDeviation={3} /></filter><mask id={id} maskUnits="userSpaceOnUse" x={0} y={0} width={w} height={h}><g filter={`url(#${id}f)`} fill="#fff">{[[0.5, 0.5, 1], [0.22, 0.3, 0.7], [0.8, 0.68, 0.75], [0.74, 0.2, 0.55], [0.28, 0.82, 0.55]].map(([x, y, s], i) => <circle key={i} cx={x * w} cy={y * h} r={Math.hypot(w, h) * 0.85 * s * Math.max(0, k * 1.15 - i * 0.05)} />)}</g></mask></svg><AbsoluteFill style={{ mask: `url(#${id})`, WebkitMask: `url(#${id})` }}>{para}</AbsoluteFill></AbsoluteFill>;
};

/* ---------- jogos (arte própria: nenhum personagem ou marca de terceiros) ---------- */
const COR: Record<string, string> = { K: "#15131F", B: "#F7F3EA", R: "#EF4444", D: "#2B4C7E", Y: "#FFC93C", O: "#D98A1F", G: "#3DB55D", V: "#1F7A45", M: "#8A4B2A", C: "#6BD3FF", W: "#FFFFFF", P: "#B85CFF" };
/** desenho em pixels a partir de linhas de texto; letras = cores (G verde, Y amarelo, C ciano, R vermelho, W branco, K preto, B creme, P roxo; ponto = vazio) */
export const Pixel: React.FC<{ mapa: string[]; px: number; style?: CSSProperties }> = ({ mapa, px, style }) => <svg width={mapa[0].length * px} height={mapa.length * px} viewBox={`0 0 ${mapa[0].length} ${mapa.length}`} shapeRendering="crispEdges" style={style}>{mapa.flatMap((l, y) => [...l].map((c, x) => COR[c] && <rect key={`${x}-${y}`} x={x} y={y} width={1.03} height={1.03} fill={COR[c]} />))}</svg>;
const CORPO = ["...KKKKKK...", "..KBBBBBBK..", ".KBBBBBBBBK.", ".KBBBBKBKBK.", ".KBBBBKBKBK.", ".KBBBBBBBBK.", "..KBBBBBBK..", "..KRRRRRRK..", ".KRRRRRRRRK.", "..KDDDDDDK.."];
const PERNAS = [["..KDDKKDDK..", "..KK....KK.."], ["...KDDDDK...", "...KKKKK...."], [".KDDK..KDDK.", ".KK.....KK.."], ["...KDDDDK...", "....KKKKK..."]];
const MOEDA = [["..KKKK..", ".KYYYYK.", "KYYOOYYK", "KYYOOYYK", "KYYOOYYK", "KYYOOYYK", ".KYYYYK.", "..KKKK.."], ["...KK...", "..KYYK..", ".KYOOYK.", ".KYOOYK.", ".KYOOYK.", ".KYOOYK.", "..KYYK..", "...KK..."], ["...KK...", "..KOOK..", "..KOOK..", "..KOOK..", "..KOOK..", "..KOOK..", "..KOOK..", "...KK..."]];
const VIDA = [".KK.KK.", "KRRKRRK", "KRWRRRK", "KRRRRRK", ".KRRRK.", "..KRK..", "...K..."];
const VILAO = ["..K....K..", "...KKKK...", "..KPPPPK..", ".KPPPPPPK.", "KPPWKPWKPK", "KPPWKPWKPK", "KPPPPPPPPK", "KPKKPPKKPK", ".K..KK..K."];
/** herói de pixels andando (ou no ar) */
export const Heroi: React.FC<{ t: number; px?: number; pulando?: boolean }> = ({ t, px = 9, pulando }) => { const q = Math.floor(t / 105) % 4; return <div style={{ transform: q % 2 && !pulando ? `translateY(${-px}px)` : undefined }}><Pixel mapa={[...CORPO, ...PERNAS[pulando ? 2 : q]]} px={px} style={{ display: "block" }} /></div>; };
/** fase de rolagem lateral: o herói corre, pula os obstáculos sozinho e pega moedas; placar em cima */
export const FaseCorrida: React.FC<{ t: number; vidas?: number; mundo?: string }> = ({ t, vidas = 3, mundo = "FASE 1-1" }) => {
  const { width: w, height: h } = useVideoConfig(), px = 8, x = t * 0.36, chao = h * 0.8, hx = w * 0.27, P = 620;
  const seg = Math.floor(x / P), arco = (dx: number) => Math.max(0, 1 - (dx / 200) ** 2), no = resto(x, P) - P * 0.6, y = arco(no) * 190, moedas = Math.max(0, Math.floor((x - P * 0.6 + 60) / P) + 1), T: CSSProperties = { ...MONO, fontSize: 34, color: "#fff", textShadow: "3px 3px 0 #15131F" };
  const faixa = (vel: number, larg: number, f: (i: number, x: number) => ReactNode) => Array.from({ length: Math.ceil(w / larg) + 2 }, (_, j) => { const i = Math.floor((x * vel) / larg) + j - 1; return f(i, i * larg - x * vel); });
  return (
    <AbsoluteFill style={{ background: "linear-gradient(#3A6FD8,#8FD0FF)", overflow: "hidden" }}>
      {faixa(0.12, 380, (i, a) => <div key={`n${i}`} style={{ position: "absolute", left: a, top: 90 + random(`nv${i}`) * 110 }}><Pixel px={11} mapa={["....WWWW......", "..WWWWWWWWW...", "WWWWWWWWWWWWW.", ".WWWWWWWWWWWWW"]} /></div>)}
      {faixa(0.3, 430, (i, a) => <svg key={`m${i}`} width={560} height={300} shapeRendering="crispEdges" style={{ position: "absolute", left: a, top: chao - 260 + random(`mo${i}`) * 90 }}>{Array.from({ length: 11 }, (_, j) => <rect key={j} x={j * 25} y={(10 - j) * 25} width={550 - j * 50} height={400} fill={j % 2 ? "#4E8F78" : "#468470"} />)}</svg>)}
      {faixa(1, 64, (i, a) => <div key={`c${i}`} style={{ position: "absolute", left: Math.floor(a), top: chao, width: 65, height: h, background: "#8A4B2A", boxSizing: "border-box", borderTop: "20px solid #3DB55D", boxShadow: "inset 0 7px 0 #1F7A45" }}><div style={{ position: "absolute", left: random(`ta${i}`) * 40, top: 28 + random(`tb${i}`) * 50, width: 16, height: 16, background: "#6B3517" }} /></div>)}
      {[seg - 1, seg, seg + 1, seg + 2, seg + 3].map((s) => { const a = hx + s * P + P * 0.6 - x; return <div key={s}>{s % 2 ? <div style={{ position: "absolute", left: a, top: chao - 9 * px }}><Pixel mapa={VILAO} px={px} style={{ display: "block" }} /></div> : <div style={{ position: "absolute", left: a, top: chao - 88, width: 84, height: 88, background: "#C46B3A", border: "7px solid #15131F", boxSizing: "border-box", boxShadow: "inset 8px 8px 0 #E89A5E" }} />}{[-1, 0, 1].map((c) => { const mx = a + c * 78, pega = mx < hx + 60; return pega ? null : <div key={c} style={{ position: "absolute", left: mx, top: chao - 330 + Math.abs(c) * 36 }}><Pixel mapa={MOEDA[Math.floor(t / 130) % 3]} px={6} /></div>; })}</div>; })}
      <div style={{ position: "absolute", left: hx, top: chao - 12 * px - y }}><Heroi t={t} px={px} pulando={y > 6} /></div>
      <div style={{ position: "absolute", left: 50, right: 50, top: 36, display: "flex", justifyContent: "space-between", alignItems: "center" }}><div style={{ display: "flex", gap: 9 }}>{Array.from({ length: vidas }, (_, i) => <Pixel key={i} mapa={VIDA} px={6} />)}</div><div style={T}>{mundo}</div><div style={{ display: "flex", alignItems: "center", gap: 12, ...T }}><Pixel mapa={MOEDA[0]} px={5} />×{String(moedas * 3).padStart(2, "0")}</div></div>
    </AbsoluteFill>
  );
};

/** aviso de conquista: medalha rola, a faixa abre e brilha */
const ConquistaCru: React.FC<{ t: number; titulo: string; texto: string; pontos?: string; saiMs?: number }> = ({ t, titulo: ti, texto, pontos, saiMs = 1e9 }) => {
  const a = outBack(prog(t, 0, 420)), s = inOut(prog(t, saiMs, saiMs + 380)), k = outCubic(prog(t, 420, 950)) * (1 - s), L = 700, g = prog(t, 1000, 1700);
  return <div style={{ position: "relative", width: mix(130, L, k), height: 130, borderRadius: 70, background: "linear-gradient(#2A3240,#161C26)", border: `3px solid ${colors.accent}`, boxSizing: "border-box", overflow: "hidden", transform: `scale(${a * (1 - prog(t, saiMs + 300, saiMs + 520))})`, boxShadow: "0 24px 60px rgba(0,0,0,.6)" }}>
    <div style={{ position: "absolute", left: 12, top: 12, width: 100, height: 100, borderRadius: 99, background: `radial-gradient(circle at 35% 30%, #FFE9A8, ${colors.accent} 55%, #9A5B06)`, transform: `rotate(${(1 - k) * -360}deg)`, display: "flex", alignItems: "center", justifyContent: "center" }}><svg width={62} height={62} viewBox="0 0 24 24" fill="#5A3403"><path d="M6 3H18V5H21V8C21 11 19 12.5 17 12.8C16 14.6 14.6 15.6 13 15.9V18H16V21H8V18H11V15.9C9.4 15.6 8 14.6 7 12.8C5 12.5 3 11 3 8V5H6ZM5 7V8C5 9.4 5.6 10.2 6.3 10.6C6.1 9.6 6 8.4 6 7ZM19 7H18C18 8.4 17.9 9.6 17.7 10.6C18.4 10.2 19 9.4 19 8Z" /></svg></div>
    <div style={{ position: "absolute", left: 140, top: 22, width: L - 170, whiteSpace: "nowrap", color: colors.surface, opacity: prog(k, 0.6, 1) }}><div style={{ ...MONO, fontSize: 21, color: colors.accent, letterSpacing: 2 }}>{ti}{pontos && ` · ${pontos}`}</div><div style={{ ...titulo, fontSize: 38, marginTop: 6 }}>{texto}</div></div>
    <div style={{ position: "absolute", top: -40, bottom: -40, width: 90, left: mix(-160, L + 60, g), background: "linear-gradient(90deg,transparent,rgba(255,255,255,.55),transparent)", transform: "rotate(18deg)" }} /></div>;
};

/** resultado: estrelas batem, pontos correm */
const FaseConcluidaCru: React.FC<{ t: number; titulo?: string; pontos: number; estrelas?: number; rotulo?: string }> = ({ t, titulo: ti = "FASE CONCLUÍDA", pontos, estrelas = 3, rotulo = "PONTOS" }) => (
  <div style={{ position: "relative", width: 620, height: 430, transform: `scale(${outBack(prog(t, 0, 480), 1.4)})` }}><div style={{ position: "absolute", inset: "70px 0 0", borderRadius: 38, background: colors.surface, boxShadow: "0 14px 0 #B9AE98, 0 40px 70px rgba(0,0,0,.5)" }} /><div style={{ ...titulo, position: "absolute", left: -46, right: -46, top: 132, padding: "16px 0", textAlign: "center", fontSize: 54, color: "#fff", background: colors.primary, borderRadius: 14, boxShadow: "0 9px 0 #A51F1F", transform: `scaleX(${outBack(prog(t, 260, 620), 1)})` }}>{ti}</div>{[0, 1, 2].map((i) => { const u = prog(t, 700 + i * 300, 960 + i * 300), on = i < estrelas; return <svg key={i} width={i === 1 ? 170 : 130} height={i === 1 ? 170 : 130} viewBox="-12 -12 24 24" style={{ position: "absolute", left: [70, 225, 420][i], top: [0, -48, 0][i], overflow: "visible", transform: `rotate(${(i - 1) * 14}deg)` }}><path id="e" d="M0 -11L3.2 -3.9L11 -3.2L5.1 2L6.9 9.6L0 5.6L-6.9 9.6L-5.1 2L-11 -3.2L-3.2 -3.9Z" fill="#C9BFAA" stroke="#8C8370" strokeWidth={1} strokeLinejoin="round" />{on && u > 0 && <g transform={`scale(${mix(2.6, 1, outCubic(u))}) rotate(${(1 - u) * 90})`} opacity={u}><path d="M0 -11L3.2 -3.9L11 -3.2L5.1 2L6.9 9.6L0 5.6L-6.9 9.6L-5.1 2L-11 -3.2L-3.2 -3.9Z" fill={colors.accent} stroke="#A85F05" strokeWidth={1} strokeLinejoin="round" /></g>}</svg>; })}<div style={{ position: "absolute", left: 0, right: 0, top: 262, textAlign: "center", color: colors.ink }}><div style={{ ...MONO, fontSize: 26, opacity: 0.65 }}>{rotulo}</div><div style={{ ...titulo, fontSize: 96, lineHeight: 1.05 }}>{num(pontos * outCubic(prog(t, 800, 2100)))}</div></div></div>
);

/** menu de jogo: a seta desce até a escolha e a linha pisca */
export const MenuJogo: React.FC<{ t: number; opcoes: string[]; escolha: number; passoMs?: number; corpo?: number }> = ({ t, opcoes, escolha, passoMs = 420, corpo = 74 }) => { const at = Math.min(escolha, Math.max(0, Math.floor((t - 500) / passoMs))), ok = t > 500 + (escolha + 1.3) * passoMs; const f = ok ? 1 - prog(t, 500 + (escolha + 1.3) * passoMs, 950 + (escolha + 1.3) * passoMs) : 0, dx = f * (5 + random(`mj${Math.floor(t / 50)}`) * 16); return <AbsoluteFill style={{ filter: f ? `drop-shadow(${dx}px 0 0 rgba(255,30,60,.75)) drop-shadow(${-dx}px 0 0 rgba(0,230,255,.75))` : undefined, justifyContent: "center", paddingLeft: "11%", perspective: 900 }}><div style={{ transform: "rotateY(13deg) rotate(2deg)", transformOrigin: "0 50%" }}>{opcoes.map((o, i) => { const e = outCubic(prog(t, i * 80, i * 80 + 300)), s = i === at; return <div key={o} style={{ ...titulo, fontSize: s ? corpo * 1.18 : corpo * 0.84, lineHeight: `${corpo * 1.28}px`, color: s ? colors.surface : "#8E98A6", opacity: e * (ok && s && Math.floor(t / 80) % 2 ? 0.25 : 1), transform: `translateX(${(1 - e) * -200 + (s ? 60 : 0)}px)`, whiteSpace: "nowrap" }}>{s && <span style={{ position: "absolute", left: -62, color: colors.primary }}>▸</span>}{o}</div>; })}</div></AbsoluteFill>; };

/** caixa de fala de RPG com letra a letra */
const FalaRPGCru: React.FC<{ t: number; nome: string; texto: string; retrato?: ReactNode; largura?: number }> = ({ t, nome, texto, retrato, largura = 1060 }) => { const n = Math.floor(prog(t, 350, 350 + texto.length * 38) * texto.length), e = outCubic(prog(t, 0, 300)); return <div style={{ position: "relative", width: largura, height: 230, background: "#141B3C", border: "7px solid #F7F3EA", outline: "7px solid #141B3C", borderRadius: 14, boxSizing: "border-box", transform: `scaleY(${e})`, display: "flex", gap: 28, padding: 24 }}>{retrato && <div style={{ width: 168, height: 168, flex: "none", overflow: "hidden", background: "#2B3A75", border: "5px solid #F7F3EA", boxSizing: "border-box", position: "relative" }}>{retrato}</div>}<div style={{ ...MONO, fontSize: 34, lineHeight: 1.4, color: "#fff" }}><div style={{ color: "#FFC93C", fontSize: 28 }}>{nome}</div>{texto.slice(0, n)}</div>{n >= texto.length && <div style={{ position: "absolute", right: 26, bottom: 14 + (Math.floor(t / 300) % 2) * 8, color: "#fff", fontSize: 30 }}>▼</div>}</div>; };

/** duelo: os lados entram batendo e a barra de vida cai nos golpes */
export const Duelo: React.FC<{ t: number; a: { nome: string; arte: ReactNode; cor?: string }; b: { nome: string; arte: ReactNode; cor?: string }; golpes?: { emMs: number; em: "a" | "b"; dano: number }[] }> = ({ t, a, b, golpes = [] }) => {
  const { width: w, height: h } = useVideoConfig(), e = outCubic(prog(t, 0, 420)), vs = prog(t, 420, 600), ult = golpes.filter((g) => t >= g.emMs).pop(), tr = ult ? Math.exp(-(t - ult.emMs) / 110) * 16 : t > 420 ? Math.exp(-(t - 420) / 110) * 20 : 0;
  const vida = (l: "a" | "b") => 1 - golpes.filter((g) => g.em === l).reduce((s, g) => s + g.dano * outCubic(prog(t, g.emMs, g.emMs + 350)), 0);
  return <AbsoluteFill style={{ overflow: "hidden", background: "#0A0D12", transform: `translate(${Math.sin(t / 11) * tr}px,${Math.cos(t / 9) * tr}px)` }}>
    {([["a", a, a.cor ?? colors.primary, `polygon(0 0,57% 0,43% 100%,0 100%)`, -1], ["b", b, b.cor ?? colors.secondary, `polygon(57% 0,100% 0,100% 100%,43% 100%)`, 1]] as const).map(([l, d, c, clip, s]) => { const bate = ult?.em === l && t - ult.emMs < 140; return <AbsoluteFill key={l} style={{ clipPath: clip, transform: `translateX(${s * (1 - e) * w}px)`, background: `repeating-linear-gradient(104deg, ${c} 0 60px, color-mix(in srgb, ${c} 82%, #000) 60px 120px)` }}><div style={{ position: "absolute", bottom: 0, [s < 0 ? "left" : "right"]: h > w ? 0 : w * 0.1, zoom: h > w ? 0.66 : 1, filter: bate ? "brightness(4)" : undefined, transform: `translateX(${bate ? s * 26 : 0}px) scaleX(${-s})` }}>{d.arte}</div></AbsoluteFill>; })}
    {([["a", a], ["b", b]] as const).map(([l, d]) => <div key={l} style={{ position: "absolute", top: 40, width: w * 0.4, [l === "a" ? "left" : "right"]: 44, textAlign: l === "a" ? "left" : "right", opacity: prog(t, 500, 750) }}><div style={{ height: 34, border: "5px solid #fff", background: "#2A0C0C", transform: l === "b" ? "scaleX(-1)" : undefined }}><div style={{ height: "100%", width: `${Math.max(0, vida(l)) * 100}%`, background: vida(l) < 0.3 ? "#FF3B3B" : "linear-gradient(#FFE36B,#F59E0B)" }} /></div><div style={{ ...titulo, fontSize: 40, color: "#fff", textShadow: "0 3px 0 #000", marginTop: 6 }}>{d.nome}</div></div>)}
    <div style={{ ...titulo, position: "absolute", left: 0, right: 0, top: h / 2 - 105, textAlign: "center", fontSize: 180, lineHeight: "210px", color: "#fff", WebkitTextStroke: "9px #0D1117", paintOrder: "stroke fill", opacity: vs, transform: `scale(${mix(4, 1, vs * vs)}) rotate(-6deg)` }}>VS</div>
  </AbsoluteFill>;
};

/** placar de recordes: linhas entram e a nova sobe para o lugar dela */
const RecordesCru: React.FC<{ t: number; linhas: { nome: string; pontos: number }[]; novo: { nome: string; pontos: number }; sobeMs?: number }> = ({ t, linhas, novo, sobeMs = 1400 }) => { const alvo = linhas.filter((l) => l.pontos > novo.pontos).length, k = inOut(prog(t, sobeMs, sobeMs + 900)), A = 74; return <div style={{ position: "relative", width: 720, height: A * (linhas.length + 2.2), ...MONO, fontSize: 42 }}><div style={{ ...titulo, textAlign: "center", fontSize: 62, color: colors.accent }}>RECORDES</div>{[...linhas, novo].map((l, i) => { const eu = i === linhas.length, base = eu ? mix(linhas.length, alvo, k) : i + (i >= alvo ? k : 0), e = outCubic(prog(t, i * 110, i * 110 + 350)); return <div key={i} style={{ position: "absolute", top: A * (1.3 + base), left: 0, right: 0, height: A - 10, display: "flex", alignItems: "center", padding: "0 22px", boxSizing: "border-box", background: eu ? colors.primary : "rgba(244,239,230,.07)", color: colors.surface, opacity: e, transform: `translateX(${(1 - e) * 200}px) scale(${eu ? 1 + Math.sin(Math.PI * k) * 0.07 : 1})`, zIndex: eu ? 2 : 1 }}><span style={{ width: 90, opacity: 0.7 }}>{Math.round(base) + 1}º</span><span style={{ flex: 1 }}>{l.nome}</span><span>{num(l.pontos)}</span></div>; })}</div>; };

/** barra "carregando" em blocos, que engasga antes do fim */
const CarregandoCru: React.FC<{ t: number; durMs?: number; texto?: string; largura?: number }> = ({ t, durMs = 2400, texto = "CARREGANDO", largura = 760 }) => { const k = prog(t, 0, durMs), p = k < 0.55 ? k * 1.45 : k < 0.82 ? 0.8 + (k - 0.55) * 0.3 : mix(0.881, 1, (k - 0.82) / 0.18), n = 20; return <div style={{ width: largura, ...MONO, color: colors.surface }}><div style={{ display: "flex", justifyContent: "space-between", fontSize: 34, marginBottom: 14 }}><span>{p >= 1 ? "PRONTO" : texto + ".".repeat(Math.floor(t / 280) % 4)}</span><span>{Math.floor(p * 100)}%</span></div><div style={{ display: "flex", gap: 5, padding: 8, border: `5px solid ${colors.surface}` }}>{Array.from({ length: n }, (_, i) => <div key={i} style={{ flex: 1, height: 42, background: i < Math.floor(p * n) ? (p >= 1 ? "#3DDC84" : colors.primary) : "rgba(244,239,230,.08)" }} />)}</div></div>; };

/* versões que se ajustam à largura da tela */
export const FalaRPG = cabendo(FalaRPGCru, (p) => (p.largura ?? 1060) + 14);
export const Carregando = cabendo(CarregandoCru, (p) => p.largura ?? 760);
export const Conquista = cabendo(ConquistaCru, () => 720);
export const Recordes = cabendo(RecordesCru, () => 740);
export const FaseConcluida = cabendo(FaseConcluidaCru, () => 730);
