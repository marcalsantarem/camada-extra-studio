/**
 * Motion graphics 2D, terceira leva (1/2): papel e arquivo, tempo e mapas.
 * Mesma regra de motion.tsx: `t` = ms desde a entrada, tudo determinístico. Guia: docs/motion-graphics.md.
 */
import { type CSSProperties, type ReactNode, useId } from "react";
import { AbsoluteFill, Img, random, staticFile, useVideoConfig } from "remotion";
import geo from "../../../assets/globo/geo.json";
import { inOut, mix, outCubic, prog, span } from "../../lib/globo";
import { colors, fonts } from "../../theme/tokens";
import { outBack, titulo } from "./motion";

type LL = [number, number];
export const SERIFA: CSSProperties = { fontFamily: "Georgia, 'Liberation Serif', serif", color: "#1D1A16" };
const MONO: CSSProperties = { fontFamily: fonts.mono, fontWeight: 600 };
const grao = (op: number, modo: CSSProperties["mixBlendMode"] = "multiply") => <AbsoluteFill style={{ backgroundImage: `url(${staticFile("assets/globo/grao.webp")})`, backgroundSize: "960px 540px", mixBlendMode: modo, opacity: op, pointerEvents: "none" }} />;

/* ---------- papel e arquivo ---------- */

/** mesa de papel envelhecido */
export const FundoPapel: React.FC<{ children?: ReactNode; cor?: string }> = ({ children, cor = "#D9C6A0" }) => (
  <AbsoluteFill style={{ background: `radial-gradient(ellipse 75% 80%, ${cor}, color-mix(in srgb, ${cor} 62%, #3A2712))`, overflow: "hidden" }}>
    {grao(0.35)}
    {children}
    <AbsoluteFill style={{ boxShadow: "inset 0 0 190px rgba(40,24,8,.6)", pointerEvents: "none" }} />
  </AbsoluteFill>
);

/** risco de marca-texto atrás das palavras, seguindo a leitura */
export const Marcado: React.FC<{ t: number; emMs: number; durMs?: number; cor?: string; children: string }> = ({ t, emMs, durMs = 700, cor = "#FFE14A", children }) => (
  <span style={{ backgroundImage: `linear-gradient(${cor},${cor})`, backgroundRepeat: "no-repeat", backgroundSize: `${prog(t, emMs, emMs + durMs) * 100}% 78%`, backgroundPosition: "0 62%", boxDecorationBreak: "slice", padding: "0 2px" }}>{children}</span>
);

/** círculo ou seta feitos à caneta */
export const Rabisco: React.FC<{ t: number; tipo?: "circulo" | "sublinhado" | "seta"; largura: number; altura: number; cor?: string; durMs?: number }> = ({ t, tipo = "circulo", largura: w, altura: h, cor = "#C81E1E", durMs = 600 }) => {
  const d = tipo === "circulo" ? `M${w * 0.2} ${h * 0.12}C${w * 0.7} ${-h * 0.12} ${w * 1.08} ${h * 0.2} ${w * 0.97} ${h * 0.6}C${w * 0.86} ${h * 1.1} ${w * 0.1} ${h * 1.1} ${w * 0.02} ${h * 0.58}C${-w * 0.04} ${h * 0.2} ${w * 0.3} ${-h * 0.06} ${w * 0.72} ${h * 0.06}` : tipo === "sublinhado" ? `M0 ${h * 0.6}C${w * 0.3} ${h * 0.3} ${w * 0.7} ${h * 0.9} ${w} ${h * 0.4}` : `M0 0C${w * 0.2} ${h * 0.6} ${w * 0.5} ${h * 0.9} ${w} ${h}M${w * 0.7} ${h * 1.05}L${w} ${h}L${w * 0.86} ${h * 0.66}`;
  return <svg width={w} height={h} style={{ overflow: "visible" }}><path d={d} fill="none" stroke={cor} strokeWidth={7} strokeLinecap="round" strokeLinejoin="round" pathLength={1} strokeDasharray={`${inOut(prog(t, 0, durMs))} 2`} opacity={t > 0 ? 0.88 : 0} /></svg>;
};

const LETRINHAS = "O repórter esteve no local e ouviu testemunhas. A notícia correu a cidade em poucas horas, e a multidão tomou as ruas. Autoridades pediram calma e prometeram novas informações. Quem viu de perto diz que nunca vai esquecer. Os jornais do mundo inteiro repetiram a história no dia seguinte. ".repeat(5);
/**
 * página de jornal com câmera: `camera` em px da página (900×1240), zoom 1 = página quase inteira.
 * É ilustração: não apresentar como recorte autêntico.
 */
export const Jornal: React.FC<{ t: number; manchete: string; nome?: string; data?: string; linhaFina?: string; marcaMs?: number; circulaMs?: number; foto?: ReactNode; camera?: { atMs: number; x: number; y: number; zoom: number; giro?: number }[] }> = ({ t, manchete, nome = "Gazeta da Camada", data = "", linhaFina, marcaMs = 1200, circulaMs, foto, camera = [{ atMs: 0, x: 450, y: 620, zoom: 0.55, giro: -3 }, { atMs: 900, x: 450, y: 330, zoom: 1.25, giro: 1.5 }] }) => {
  const { width: w, height: h } = useVideoConfig();
  const { a, b, t: k } = span(camera, t);
  const z = mix(a.zoom, b.zoom, k) * (1 + t / 90000) * Math.min(1, w / 1000), g = mix(a.giro ?? 0, b.giro ?? 0, k);
  return (
    <FundoPapel cor="#B99F74">
      <div style={{ position: "absolute", left: w / 2, top: h / 2, transform: `rotate(${g}deg) scale(${z}) translate(${-mix(a.x, b.x, k)}px,${-mix(a.y, b.y, k)}px)`, transformOrigin: "0 0" }}>
        <div style={{ ...SERIFA, position: "relative", width: 900, height: 1240, boxSizing: "border-box", padding: "38px 48px", background: "#EDE3CC", boxShadow: "0 30px 70px rgba(30,18,5,.6)", overflow: "hidden" }}>
          <div style={{ textAlign: "center", fontSize: 66, fontWeight: 700, letterSpacing: -1, borderBottom: "4px double #1D1A16", paddingBottom: 8 }}>{nome}</div>
          <div style={{ display: "flex", justifyContent: "space-between", fontSize: 17, padding: "7px 0", borderBottom: "1px solid #1D1A16" }}><span>Edição ilustrada</span><span>{data}</span></div>
          <div style={{ fontSize: 60, lineHeight: 1.04, fontWeight: 700, margin: "20px 0 10px", textAlign: "center" }}><Marcado t={t} emMs={marcaMs}>{manchete}</Marcado></div>
          {linhaFina && <div style={{ fontSize: 24, fontStyle: "italic", textAlign: "center", marginBottom: 16 }}>{linhaFina}</div>}
          <div style={{ position: "relative", height: 400, background: "#8D836E", filter: "grayscale(1) contrast(1.15) sepia(.35)", overflow: "hidden", margin: "8px 0 18px" }}>{foto}</div>
          {circulaMs !== undefined && <div style={{ position: "absolute", left: 300, top: 420 }}><Rabisco t={t - circulaMs} largura={300} altura={260} /></div>}
          <div style={{ columnCount: 3, columnGap: 22, fontSize: 15.5, lineHeight: 1.34, textAlign: "justify", height: 380 }}>{LETRINHAS}</div>
          {grao(0.4)}
        </div>
      </div>
      <AbsoluteFill style={{ background: "radial-gradient(ellipse 60% 62%, transparent 50%, rgba(30,18,5,.55))" }} />
    </FundoPapel>
  );
};

/** trecho de documento: a frase fica nítida e marcada, o resto desfoca */
export const Trecho: React.FC<{ t: number; antes: string; frase: string; depois: string; marcaMs?: number; corpo?: number; largura?: number; cor?: string }> = ({ t, antes, frase, depois, marcaMs = 700, corpo = 46, largura = 980, cor }) => {
  const { width: w } = useVideoConfig(), f = 3.2 * inOut(prog(t, marcaMs - 300, marcaMs + 500));
  const resto: CSSProperties = { filter: `blur(${f}px)`, opacity: mix(1, 0.62, f / 3.2) };
  return <FundoPapel cor="#EDE3CC"><AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}><div style={{ ...SERIFA, width: Math.min(largura, w * 0.84), fontSize: corpo, lineHeight: 1.45, transform: `rotate(-1.6deg) scale(${1.02 + t / 60000})` }}><span style={resto}>{antes} </span><Marcado t={t} emMs={marcaMs} durMs={frase.length * 22} cor={cor}>{frase}</Marcado><span style={resto}> {depois}</span></div></AbsoluteFill></FundoPapel>;
};

/** carimbo que desce, bate e treme */
export const Carimbo: React.FC<{ t: number; texto: string; cor?: string; corpo?: number; giro?: number }> = ({ t, texto, cor = "#C81E1E", corpo = 64, giro = -9 }) => {
  const k = prog(t, 0, 170), treme = t > 170 ? Math.sin(t / 14) * 5 * Math.exp(-(t - 170) / 90) : 0;
  return <div style={{ ...titulo, display: "inline-block", padding: "10px 26px", border: `7px solid ${cor}`, borderRadius: 12, outline: `3px solid ${cor}`, outlineOffset: 5, color: cor, fontSize: corpo, letterSpacing: 3, whiteSpace: "nowrap", opacity: k * 0.88, transform: `translateX(${treme}px) rotate(${giro}deg) scale(${mix(2.6, 1, k * k)})`, mixBlendMode: "multiply" }}>{texto}</div>;
};

/** foto impressa, com fita ou alfinete */
export const FotoImpressa: React.FC<{ children: ReactNode; largura: number; altura: number; legenda?: string; presa?: "fita" | "alfinete" | "nada" }> = ({ children, largura, altura, legenda, presa = "fita" }) => (
  <div style={{ position: "relative", background: "#F6F0E2", padding: 12, paddingBottom: legenda ? 44 : 12, boxShadow: "0 16px 30px rgba(20,10,0,.5)" }}>
    <div style={{ position: "relative", width: largura, height: altura, overflow: "hidden", background: "#777" }}>{children}</div>
    {legenda && <div style={{ ...MONO, position: "absolute", left: 14, bottom: 13, fontSize: 17, color: "#3A3026" }}>{legenda}</div>}
    {presa === "fita" && <div style={{ position: "absolute", left: "50%", top: -15, width: 96, height: 30, transform: "translateX(-50%) rotate(-3deg)", background: "rgba(228,205,140,.78)" }} />}
    {presa === "alfinete" && <div style={{ position: "absolute", left: "50%", top: -9, width: 22, height: 22, marginLeft: -11, borderRadius: 99, background: "radial-gradient(circle at 35% 30%, #FF9A9A, #C81E1E 60%, #6E0F0F)", boxShadow: "3px 7px 6px rgba(0,0,0,.45)" }} />}
  </div>
);

export type Pista = { x: number; y: number; giro?: number; emMs: number; conteudo: ReactNode };
/** quadro de investigação: as pistas são jogadas na mesa e um fio vermelho as liga (x, y = alfinete, em px do quadro) */
export const Investigacao: React.FC<{ t: number; pistas: Pista[]; fios?: { de: number; ate: number; emMs: number }[]; children?: ReactNode }> = ({ t, pistas, fios = [], children }) => (
  <FundoPapel>
    <AbsoluteFill style={{ transform: `scale(${1.01 + t / 70000}) rotate(${-0.4 + t / 16000}deg)` }}>
      {pistas.map((p, i) => {
        const k = outCubic(prog(t, p.emMs, p.emMs + 420)), dx = (random(`pi${i}`) - 0.5) * 900;
        return <div key={i} style={{ position: "absolute", left: p.x, top: p.y, opacity: prog(t, p.emMs, p.emMs + 120), transform: `translate(-50%,0) translate(${(1 - k) * dx}px,${(1 - k) * -520}px) rotate(${(p.giro ?? 0) + (1 - k) * 28}deg) scale(${mix(1.35, 1, k)})`, transformOrigin: "50% 0" }}>{p.conteudo}</div>;
      })}
      <svg width="100%" height="100%" style={{ position: "absolute", overflow: "visible", filter: "drop-shadow(2px 7px 3px rgba(0,0,0,.45))" }}>
        {fios.map((f, i) => { const a = pistas[f.de], b = pistas[f.ate], k = inOut(prog(t, f.emMs, f.emMs + 480)); return k > 0 && <path key={i} d={`M${a.x} ${a.y}Q${(a.x + b.x) / 2} ${(a.y + b.y) / 2 + 16} ${b.x} ${b.y}`} fill="none" stroke="#D11F1F" strokeWidth={4} pathLength={1} strokeDasharray={`${k} 2`} />; })}
      </svg>
      {children}
    </AbsoluteFill>
  </FundoPapel>
);

/** ficha secreta datilografada; `tarja` cobre o valor com caneta preta */
export const Dossie: React.FC<{ t: number; codigo: string; linhas: { rotulo: string; valor: string; tarja?: boolean }[]; foto?: ReactNode; carimbo?: string; carimboMs?: number }> = ({ t, codigo, linhas, foto, carimbo = "CONFIDENCIAL", carimboMs = 2300 }) => {
  const { width: w, height: h } = useVideoConfig(), v = h > w; // em pé, a foto fica em cima
  let de = 350;
  return (
    <FundoPapel cor="#8C7A5C">
      <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}>
        <div style={{ position: "relative", width: v ? 640 : 980, height: v ? 860 : 560, background: "#E9DDC0", boxShadow: "0 40px 80px rgba(0,0,0,.55)", transform: `translateY(${(1 - outCubic(prog(t, 0, 500))) * 700}px) rotate(-1.2deg)`, padding: "44px 54px", boxSizing: "border-box" }}>
          {grao(0.4)}
          <div style={{ ...MONO, fontSize: 24, color: "#5B4A33", letterSpacing: 3, borderBottom: "3px solid #5B4A33", paddingBottom: 12 }}>ARQUIVO {codigo}</div>
          <div style={{ display: "flex", flexDirection: v ? "column" : "row", alignItems: "flex-start", gap: v ? 14 : 44, marginTop: 34 }}>
            {foto && <FotoImpressa largura={250} altura={300} presa="fita">{foto}</FotoImpressa>}
            <div style={{ display: "flex", flexDirection: "column", gap: 24, marginTop: v ? 24 : 0 }}>
              {linhas.map((l, i) => {
                const ini = de, dur = (l.rotulo.length + l.valor.length) * 26; de += dur + 110;
                const n = Math.floor(prog(t, ini, ini + dur) * (l.rotulo.length + l.valor.length)), v = l.valor.slice(0, Math.max(0, n - l.rotulo.length)), r = inOut(prog(t, ini + dur + 120, ini + dur + 420));
                return <div key={i} style={{ ...MONO, fontSize: 31, color: "#2A2118", whiteSpace: "nowrap" }}><span style={{ opacity: 0.6 }}>{l.rotulo.slice(0, n)} </span><span style={{ position: "relative" }}>{v}{l.tarja && <span style={{ position: "absolute", left: -5, top: 2, height: 38, width: `calc(${r * 100}% + ${r * 10}px)`, background: "#14100B" }} />}</span></div>;
              })}
            </div>
          </div>
          <div style={{ position: "absolute", right: 50, bottom: 46 }}><Carimbo t={t - carimboMs} texto={carimbo} corpo={56} /></div>
        </div>
      </AbsoluteFill>
    </FundoPapel>
  );
};

/** foto antiga com profundidade: fundo e frente em velocidades diferentes, poeira e vinheta */
export const FotoViva: React.FC<{ t: number; fundo: ReactNode; frente?: ReactNode; durMs?: number; antiga?: boolean }> = ({ t, fundo, frente, durMs = 5000, antiga = true }) => {
  const { width: w, height: h } = useVideoConfig(), k = t / durMs;
  const poeira = (perto: boolean) => Array.from({ length: 22 }, (_, i) => { const v = perto ? 1.7 : 0.7, s = `${perto}${i}`; return <div key={s} style={{ position: "absolute", left: ((((random(`dx${s}`) * w + (t / 1000) * 26 * v) % w) + w) % w), top: (((random(`dy${s}`) * h - (t / 1000) * 14 * v) % h) + h) % h, width: perto ? 9 : 4, height: perto ? 9 : 4, borderRadius: 99, background: "#FFF4DC", opacity: 0.2 + 0.4 * random(`do${s}`), filter: `blur(${perto ? 3 : 1}px)` }} />; });
  return (
    <AbsoluteFill style={{ overflow: "hidden", background: "#000" }}>
      <AbsoluteFill style={{ filter: antiga ? "grayscale(1) sepia(.35) contrast(1.12)" : undefined }}>
        <AbsoluteFill style={{ transform: `scale(${1.1 + k * 0.05}) translateX(${mix(14, -14, k)}px)`, filter: `blur(${frente ? 2 : 0}px)` }}>{fundo}</AbsoluteFill>{poeira(false)}
        <AbsoluteFill style={{ transform: `scale(${1 + k * 0.15}) translateX(${mix(-30, 30, k)}px)`, transformOrigin: "50% 80%", filter: "drop-shadow(0 20px 40px rgba(0,0,0,.6))" }}>{frente}</AbsoluteFill>{poeira(true)}
      </AbsoluteFill>
      {antiga && grao(0.45, "overlay")}
      <AbsoluteFill style={{ background: "radial-gradient(ellipse 65% 70%, transparent 55%, rgba(0,0,0,.8))" }} />
    </AbsoluteFill>
  );
};

/* ---------- tempo ---------- */

/** contagem de rolo de filme, com perfurações, ponteiro varrendo e queimado */
export const ContagemFilme: React.FC<{ t: number; de?: number; passoMs?: number }> = ({ t, de = 5, passoMs = 1000 }) => {
  const { width: w, height: h } = useVideoConfig();
  const n = Math.max(0, de - Math.floor(t / passoMs)), a = ((t % passoMs) / passoMs) * 360, q = Math.floor(t / 42);
  const tremor = `translate(${(random(`fx${q}`) - 0.5) * 5}px,${(random(`fy${q}`) - 0.5) * 7}px)`, R = Math.min(w * 0.36, h * 0.38), F = Math.min(w, h) * 0.11;
  return (
    <AbsoluteFill style={{ background: "#0A0806", overflow: "hidden" }}>
      <AbsoluteFill style={{ transform: tremor }}>
        <div style={{ position: "absolute", left: F, right: F, top: 0, bottom: 0, borderRadius: 40, overflow: "hidden", background: `conic-gradient(from 0deg, #8C7D6C ${a}deg, #D8C8AC ${a}deg)` }}><div style={{ position: "absolute", inset: 0, background: `radial-gradient(circle at ${random(`fq${Math.floor(q / 9)}`) * 100}% 40%, rgba(255,205,90,${random(`fo${Math.floor(q / 9)}`) > 0.7 ? 0.5 : 0}), transparent 50%)` }} /></div>
        <svg width={w} height={h} style={{ position: "absolute" }}>
          <path d={`M${F} ${h / 2}H${w - F}M${w / 2} 0V${h}`} stroke="#2A231B" strokeWidth={2.5} opacity={0.6} />
          <circle cx={w / 2} cy={h / 2} r={R} fill="none" stroke="#F8F0DE" strokeWidth={7} /><circle cx={w / 2} cy={h / 2} r={R * 0.88} fill="none" stroke="#F8F0DE" strokeWidth={5} />
          <text x={w / 2} y={h / 2 + R * 0.5} textAnchor="middle" style={{ ...titulo, fontSize: R * 1.42, fill: "#14100B" }}>{n}</text>
          {[0, 1].map((l) => Array.from({ length: 12 }, (_, i) => <rect key={`${l}${i}`} x={l ? w - F * 0.78 : F * 0.22} y={(((i * h) / 10 + t * 0.45) % (h * 1.2)) - h * 0.1} width={F * 0.56} height={h / 17} rx={8} fill="#F2EAD8" />))}
          {Array.from({ length: 5 }, (_, i) => random(`r${q}${i}`) > 0.6 && <path key={i} d={`M${random(`rx${q}${i}`) * w} 0v${h}`} stroke="#fff" strokeOpacity={0.35} strokeWidth={1.5} />)}
        </svg>
      </AbsoluteFill>
      {grao(0.5, "overlay")}
    </AbsoluteFill>
  );
};

/** régua de anos: `paradas` diz em que instante cada ano chega ao centro; o cartão abre na parada */
export const LinhaDoTempo: React.FC<{ t: number; paradas: { ano: number; emMs: number; titulo: string; texto?: string }[]; pxPorAno?: number; passo?: number; cor?: string }> = ({ t, paradas, pxPorAno = 30, passo = 10, cor = colors.primary }) => {
  const { width: w, height: h } = useVideoConfig();
  const { a, b, t: k } = span(paradas.flatMap((p, i) => { const prox = paradas[i + 1]; return [{ ...p, atMs: p.emMs }, ...(prox ? [{ ...p, atMs: Math.max(p.emMs + 1, prox.emMs - 900) }] : [])]; }), t); // segura no ano e corre no fim
  const ano = mix(a.ano, b.ano, k), x = (v: number) => w / 2 + (v - ano) * pxPorAno, y = h * 0.68;
  const ini = Math.floor(ano - w / 2 / pxPorAno) - 1, qtd = Math.ceil(w / pxPorAno) + 3, borda = (v: number) => Math.max(0, 1 - Math.abs(x(v) - w / 2) / (w * 0.52));
  return (
    <AbsoluteFill style={{ opacity: prog(t, 0, 300) }}>
      <svg width={w} height={h} style={{ position: "absolute" }}>
        <path d={`M0 ${y}H${w}`} stroke={cor} strokeWidth={4} />
        {Array.from({ length: qtd }, (_, i) => { const v = ini + i, g = v % passo === 0; return <g key={v} opacity={borda(v)}><path d={`M${x(v)} ${y}v${g ? 34 : 15}`} stroke={colors.surface} strokeWidth={g ? 4 : 2} />{g && <text x={x(v)} y={y + 70} textAnchor="middle" style={{ ...MONO, fontSize: 26, fill: colors.surface }}>{v}</text>}</g>; })}
        {paradas.map((p) => <circle key={p.ano} cx={x(p.ano)} cy={y} r={t >= p.emMs - 60 ? 13 : 9} fill={t >= p.emMs - 60 ? cor : colors.ink} stroke={cor} strokeWidth={4} />)}
        <path d={`M${w / 2} ${y - 20}v-32`} stroke={cor} strokeWidth={4} />
      </svg>
      <div style={{ ...titulo, position: "absolute", left: 0, right: 0, top: h * 0.12, textAlign: "center", fontSize: 150, lineHeight: 1, letterSpacing: -4, color: colors.surface }}>{Math.round(ano)}</div>
      {paradas.map((p, i) => { const e = outCubic(prog(t, p.emMs - 80, p.emMs + 350)), s = paradas[i + 1] ? prog(t, paradas[i + 1].emMs - 900, paradas[i + 1].emMs - 650) : 0; return e > 0 && s < 1 && <div key={p.ano} style={{ position: "absolute", left: w / 2 - 280, width: 560, top: h * 0.37, padding: "20px 28px", boxSizing: "border-box", background: colors.surface, color: colors.ink, borderRadius: 14, borderLeft: `10px solid ${cor}`, opacity: e * (1 - s), clipPath: `inset(${(1 - e) * 100}% 0 0 0 round 14px)` }}><div style={{ ...titulo, fontSize: 38, lineHeight: 1.1 }}>{p.titulo}</div>{p.texto && <div style={{ fontFamily: fonts.body, fontWeight: 500, fontSize: 25, marginTop: 8 }}>{p.texto}</div>}</div>; })}
    </AbsoluteFill>
  );
};

/** épocas num arco que gira; a foto do centro ganha cor */
export const ArcoDoTempo: React.FC<{ t: number; epocas: { valor: string; unidade?: string; titulo: string; foto: ReactNode; emMs: number }[] }> = ({ t, epocas }) => {
  const { width: w, height: h } = useVideoConfig();
  const { a, b, t: k } = span(epocas.map((e, i) => ({ atMs: e.emMs, i })), t), f = mix(a.i, b.i, k), R = w * 0.9, cy = h * 0.27 + R;
  return (
    <AbsoluteFill style={{ background: "#EFEADB", overflow: "hidden", color: colors.ink }}>
      <svg width={w} height={h} style={{ position: "absolute" }}><circle cx={w / 2} cy={cy} r={R} fill="none" stroke="#8A8272" strokeWidth={2} /></svg>
      {epocas.map((e, i) => {
        const d = i - f, c = Math.max(0, 1 - Math.abs(d)), g = d * 0.21;
        return <div key={i}>
          <div style={{ position: "absolute", left: w / 2 + Math.sin(g) * R, top: cy - Math.cos(g) * R, transform: `translate(-50%,-100%) rotate(${g * 57.3}deg)`, textAlign: "center", paddingBottom: 14, color: c > 0.5 ? colors.primary : "#7D7565" }}><div style={{ ...titulo, fontSize: mix(40, 92, c), lineHeight: 1 }}>{e.valor}</div><div style={{ fontFamily: fonts.body, fontWeight: 500, fontSize: mix(16, 24, c) }}>{e.unidade}</div></div>
          <div style={{ position: "absolute", left: w / 2 + Math.sin(g) * R, top: cy - Math.cos(g) * R, width: 16, height: 16, margin: -8, borderRadius: 9, background: c > 0.5 ? colors.primary : colors.ink }} />
          <div style={{ position: "absolute", left: w / 2 + d * w * (h > w ? 0.72 : 0.5), bottom: 0, width: w * (h > w ? 1.5 : 1) * mix(0.36, 0.44, c), height: h * mix(0.38, 0.5, c), transform: "translateX(-50%)", overflow: "hidden", borderRadius: "14px 14px 0 0", filter: `grayscale(${1 - c})` }}>{e.foto}</div>
          <div style={{ ...titulo, position: "absolute", left: 0, right: 0, top: h * 0.33, textAlign: "center", fontSize: 42, opacity: Math.max(0, c * 3 - 2) }}>{e.titulo}</div>
        </div>;
      })}
    </AbsoluteFill>
  );
};

/** ano gigante ao fundo, foto e frase: capítulo novo */
export const AnoGigante: React.FC<{ t: number; ano: string; frase: string; foto: ReactNode }> = ({ t, ano, frase, foto }) => {
  const { width: w, height: h } = useVideoConfig(), v = h > w, e = outCubic(prog(t, 100, 900)), fw = v ? w * 0.8 : w * 0.38, fh = fw * 0.62;
  return (
    <AbsoluteFill style={{ background: "linear-gradient(120deg,#101B22,#0A1015)", overflow: "hidden" }}>
      <div data-decorative="1" style={{ ...titulo, position: "absolute", inset: 0, display: "flex", alignItems: "center", justifyContent: "center", fontSize: w * 0.44, letterSpacing: -w * 0.01, color: colors.surface, opacity: 0.13 * prog(t, 0, 500), transform: `translateX(${mix(60, -60, t / 5000)}px)` }}>{ano}</div>
      <svg width={w} height={h} style={{ position: "absolute" }}><path d={`M${v ? w * 0.1 : w / 2} ${h}V${mix(h, 0, inOut(prog(t, 0, 800)))}`} stroke={colors.surface} strokeWidth={4} strokeDasharray="0 11" strokeLinecap="round" /><circle cx={w} cy={h * 0.45} r={h * 0.42} fill="none" stroke={colors.surface} strokeOpacity={0.6} strokeWidth={2} pathLength={1} strokeDasharray={`${inOut(prog(t, 300, 1900)) * 0.6} 2`} transform={`rotate(110 ${w} ${h * 0.45})`} /></svg>
      <div style={{ position: "absolute", left: v ? w * 0.1 : w * 0.09, top: v ? h * 0.22 : (h - fh) / 2, width: fw, height: fh, overflow: "hidden", clipPath: `inset(0 ${(1 - e) * 100}% 0 0)` }}><div style={{ position: "absolute", inset: 0, transform: `scale(${1.18 - t / 40000})` }}>{foto}</div></div>
      <div style={{ position: "absolute", left: v ? w * 0.16 : w * 0.53, top: v ? h * 0.22 + fh + 50 : h * 0.4, width: v ? w * 0.76 : w * 0.4, color: colors.surface, opacity: prog(t, 500, 800), transform: `translateX(${(1 - outCubic(prog(t, 500, 1100))) * 160}px)`, filter: `blur(${(1 - outCubic(prog(t, 500, 1000))) * 9}px)` }}><div style={{ ...titulo, fontSize: 82, lineHeight: 1 }}>{ano} <span style={{ display: "inline-block", width: 72, height: 9, background: colors.primary, verticalAlign: "middle" }} /></div><div style={{ fontFamily: fonts.body, fontWeight: 500, fontSize: 34, marginTop: 12, lineHeight: 1.25 }}>{frase}</div></div>
    </AbsoluteFill>
  );
};

/** passos na vertical: a linha enche e cada ponto acende */
export const Passos: React.FC<{ t: number; itens: { texto: string; emMs: number }[]; cor?: string; corpo?: number }> = ({ t, itens, cor = colors.primary, corpo = 44 }) => {
  const P = corpo * 2.1;
  return <div style={{ position: "relative" }}>{itens.map((it, i) => { const on = prog(t, it.emMs, it.emMs + 260), prox = itens[i + 1]; return <div key={i} style={{ height: P, display: "flex", alignItems: "center", gap: corpo * 0.7 }}>
    {prox && <div style={{ position: "absolute", left: corpo * 0.5 - 3, top: P * (i + 0.5), width: 6, height: P, background: "rgba(244,239,230,.18)" }}><div style={{ height: `${inOut(prog(t, prox.emMs - 420, prox.emMs)) * 100}%`, background: cor }} /></div>}
    <div style={{ position: "relative", width: corpo, height: corpo, borderRadius: 99, boxSizing: "border-box", border: `5px solid ${on > 0 ? cor : "#4A5462"}`, background: colors.ink, transform: `scale(${1 + Math.sin(Math.PI * on) * 0.35})`, display: "flex", alignItems: "center", justifyContent: "center", flex: "none" }}><div style={{ width: corpo * 0.42 * on, height: corpo * 0.42 * on, borderRadius: 99, background: cor }} /></div>
    <div style={{ ...titulo, fontSize: corpo, color: colors.surface, opacity: mix(0.28, 1, on), transform: `translateX(${on * 8}px)`, whiteSpace: "nowrap" }}>{it.texto}</div></div>; })}</div>;
};

/** ampulheta: a areia desce em `durMs` e depois ela vira */
export const Ampulheta: React.FC<{ t: number; durMs: number; tamanho?: number; cor?: string }> = ({ t, durMs, tamanho = 440, cor = colors.accent }) => {
  const id = useId().replace(/:/g, ""), k = prog(t, 250, durMs), vira = inOut(prog(t, durMs + 250, durMs + 900));
  const vidro = "M-46 -84H46V-62C46 -26 9 -18 9 0C9 18 46 26 46 62V84H-46V62C-46 26 -9 18 -9 0C-9 -18 -46 -26 -46 -62Z";
  const topo = mix(-70, -6, k ** 0.8), monte = mix(84, 34, Math.sqrt(k)), onda = Math.sin(t / 240) * 2.5;
  return (
    <svg width={tamanho} height={tamanho} viewBox="-110 -110 220 220" style={{ overflow: "visible", opacity: prog(t, 0, 250) }}>
      <clipPath id={id}><path d={vidro} /></clipPath>
      {vira > 0 && vira < 1 && [70, 84].map((r) => <path key={r} d={`M0 ${-r}A${r} ${r} 0 0 1 ${r} 0M0 ${r}A${r} ${r} 0 0 1 ${-r} 0`} fill="none" stroke={colors.surface} strokeWidth={3} strokeLinecap="round" opacity={Math.sin(Math.PI * vira) * 0.7} transform={`rotate(${vira * 180})`} />)}
      <g transform={`rotate(${vira * 180})`}>
        <path d={vidro} fill="rgba(244,239,230,.13)" />
        <g clipPath={`url(#${id})`} fill={cor}><path d={`M-50 ${topo + onda}Q-20 ${topo - onda * 2} 0 ${topo + 3}T50 ${topo - onda}V0H-50Z`} />{k > 0 && k < 1 && <rect x={-1.8} y={-4} width={3.6} height={90} />}<path d={`M-50 90V${mix(86, 66, k)}Q-16 ${monte + 6} 0 ${monte}Q16 ${monte + 6} 50 ${mix(86, 66, k)}V90Z`} /></g>
        <path d={vidro} fill="none" stroke={colors.surface} strokeWidth={7} strokeLinejoin="round" /><path d="M-56 -86H56M-56 86H56" stroke={colors.surface} strokeWidth={11} strokeLinecap="round" />
      </g>
    </svg>
  );
};

/* ---------- mapas ---------- */
const EY = 1.2; // estica a latitude: menos achatado que lon/lat puro
const PAISES = geo.paises as unknown as Record<string, LL[][]>;
const traco = (aneis: LL[][]) => aneis.map((r) => `M${r.map(([a, b]) => `${a} ${(-b * EY).toFixed(2)}`).join("L")}Z`).join("");
const MUNDO = Object.entries(PAISES).filter(([n]) => n !== "Antarctica").map(([, p]) => traco(p)).join("");
const GRADE = Array.from({ length: 23 }, (_, i) => `M${-165 + i * 15} -108V108`).join("") + Array.from({ length: 11 }, (_, i) => `M-180 ${(-75 + i * 15) * EY}H180`).join("");
const TEMAS = {
  antigo: { mar: "#8DB0A2", terra: "#EBD9AC", linha: "#7A5A34", grade: "#5F8478", texto: "#2A1B0C" },
  digital: { mar: "#050B14", terra: "#0E2438", linha: "#22B8D6", grade: "#12384B", texto: "#EAFBFF" },
  satelite: { mar: "#050B14", terra: "none", linha: "#F4EFE6", grade: "none", texto: "#F4EFE6" },
} as const;
export type Territorio = { paises: string[]; emMs: number; durMs?: number; somemMs?: number; cor?: string; origem: LL };
export type RotaMapa = { de: LL; ate: LL; curva?: number; emMs: number; durMs?: number; icone?: "navio" | "aviao" };
/**
 * mapa plano com câmera (`graus` = largura visível em graus de longitude).
 * `territorios` crescem a partir de `origem`; nomes de país em inglês, como em geo.json. Fronteiras são as de hoje.
 * `ataques` são as setas largas de movimento de tropa.
 * `inclina` deita o mapa (graus) e os pinos ficam em pé.
 */
export const Mapa: React.FC<{ t: number; tema?: keyof typeof TEMAS; camera: { atMs: number; lon: number; lat: number; graus: number }[]; inclina?: number; territorios?: Territorio[]; rotas?: RotaMapa[]; pinos?: { em: LL; texto: string; sub?: string; emMs: number; somemMs?: number; lado?: "esquerda" }[]; ano?: { atMs: number; ano: number }[]; ataques?: { de: LL; ate: LL; emMs: number; cor?: string; curva?: number }[]; nuvens?: boolean }> = ({ t, tema = "antigo", camera, inclina = 0, territorios = [], rotas = [], pinos = [], ataques = [], ano, nuvens = false }) => {
  const { width: w, height: h } = useVideoConfig(), id = useId().replace(/:/g, ""), c = TEMAS[tema];
  const { a, b, t: k } = span(camera, t);
  const graus = Math.exp(mix(Math.log(a.graus), Math.log(b.graus), k)) * (1 - t / 220000), lon = mix(a.lon, b.lon, k), lat = mix(a.lat, b.lat, k), S = w / graus;
  const px = ([x, y]: LL): LL => [w / 2 + (x - lon) * S, h / 2 + (lat - y) * EY * S];
  const tela = (p: LL): [number, number, number] => { const [x, y] = px(p); if (!inclina) return [x, y, 1]; const q = (inclina * Math.PI) / 180, v = (y - h / 2) * 1.15, f = 1100 / (1100 - v * Math.sin(q)); return [w / 2 + (x - w / 2) * 1.15 * f, h / 2 + (v * Math.cos(q) + h * 0.06) * f, f]; }; // mesma projeção do CSS acima
  const meio = (r: RotaMapa): LL => { const dx = r.ate[0] - r.de[0], dy = (r.ate[1] - r.de[1]) * EY, q = r.curva ?? 0.2; return [(r.de[0] + r.ate[0]) / 2 + dy * q, -(r.de[1] + r.ate[1]) * EY / 2 - dx * q]; };
  const anoAgora = ano && (() => { const s = span(ano, t, (x) => x); return Math.round(mix(s.a.ano, s.b.ano, s.t)); })();
  return (
    <AbsoluteFill style={{ background: c.mar, overflow: "hidden", perspective: 1100 }}>
      <AbsoluteFill style={{ transformStyle: "preserve-3d", transform: inclina ? `translateY(${h * 0.06}px) rotateX(${inclina}deg) scale(1.15)` : undefined }}>
        <svg width={w} height={h} style={{ position: "absolute", overflow: "visible" }}>
          <g transform={`translate(${w / 2} ${h / 2}) scale(${S}) translate(${-lon} ${lat * EY})`} strokeLinejoin="round">
            {c.grade !== "none" && <path d={GRADE} stroke={c.grade} strokeWidth={1.4 / S} fill="none" />}
            {tema === "satelite" ? <image href={staticFile("assets/globo/terra.webp")} x={-180} y={-90 * EY} width={360} height={180 * EY} preserveAspectRatio="none" /> : <>
              {tema === "antigo" && [15, 9].map((e, i) => <path key={e} d={MUNDO} fill="none" stroke={i ? "#CFE0CC" : "#A9C7B7"} strokeWidth={e / S} />)}
              <path d={MUNDO} fill={c.terra} stroke={c.linha} strokeWidth={1.3 / S} strokeOpacity={tema === "digital" ? 0.55 : 0.9} />
            </>}
            {territorios.map((r, i) => {
              const e = outCubic(prog(t, r.emMs, r.emMs + (r.durMs ?? 1300))), o = r.somemMs === undefined ? 1 : 1 - prog(t, r.somemMs, r.somemMs + 400);
              if (e <= 0 || o <= 0) return null;
              const aneis = r.paises.flatMap((p) => PAISES[p] ?? []), R = Math.max(...aneis.flat().map(([x, y]) => Math.hypot(x - r.origem[0], (y - r.origem[1]) * EY))) + 0.5, cor = r.cor ?? colors.primary, d = traco(aneis);
              return <g key={i} opacity={o}><clipPath id={`${id}${i}`}><circle cx={r.origem[0]} cy={-r.origem[1] * EY} r={R * e} /></clipPath><g clipPath={`url(#${id}${i})`}><path d={d} fill={cor} fillOpacity={tema === "digital" ? 0.5 : 0.72} stroke={cor} strokeWidth={3.4 / S} /></g></g>;
            })}
            {rotas.map((r, i) => { const m = meio(r), e = inOut(prog(t, r.emMs, r.emMs + (r.durMs ?? 1500))); return e > 0 && <g key={i}><mask id={`${id}r${i}`} maskUnits="userSpaceOnUse" x={-200} y={-120} width={400} height={240}><path d={`M${r.de[0]} ${-r.de[1] * EY}Q${m} ${r.ate[0]} ${-r.ate[1] * EY}`} fill="none" stroke="#fff" strokeWidth={9 / S} pathLength={1} strokeDasharray={`${e} 2`} /></mask><path mask={`url(#${id}r${i})`} d={`M${r.de[0]} ${-r.de[1] * EY}Q${m} ${r.ate[0]} ${-r.ate[1] * EY}`} fill="none" stroke={tema === "antigo" ? "#B4231F" : colors.accent} strokeWidth={4.5 / S} strokeLinecap="round" strokeDasharray={`${11 / S} ${11 / S}`} /></g>; })}
          </g>
          {ataques.map((q, i) => { // corpo que afina na cauda e termina em ponta
            const e = outCubic(prog(t, q.emMs, q.emMs + 900)); if (e <= 0) return null;
            const [ax, ay] = px(q.de), [bx, by] = px(q.ate), L = Math.hypot(bx - ax, by - ay), cur = (q.curva ?? 0.18) * L, l = Math.max(26, Math.min(58, L * 0.17)), N = 22, corpo = Math.max(0.05, e * (1 - (l * 1.5) / L));
            const P = (u: number, v: number): LL => [u * L, -4 * cur * u * (1 - u) + v], cima = Array.from({ length: N + 1 }, (_, j) => P((j / N) * corpo, -l * (0.12 + 0.3 * (j / N)))), baixo = Array.from({ length: N + 1 }, (_, j) => P((1 - j / N) * corpo, l * (0.12 + 0.3 * (1 - j / N))));
            const pb = P(corpo, 0), pt = P(Math.min(1, corpo + (l * 1.5) / L), 0);
            return <path key={i} transform={`translate(${ax} ${ay}) rotate(${(Math.atan2(by - ay, bx - ax) * 180) / Math.PI})`} d={`M${[...cima, [pb[0], pb[1] - l], pt, [pb[0], pb[1] + l], ...baixo].map((v) => v.join(" ")).join("L")}Z`} fill={q.cor ?? colors.primary} stroke={tema === "antigo" ? "#3A1A10" : "#fff"} strokeWidth={2.5} strokeLinejoin="round" opacity={0.93} style={{ filter: "drop-shadow(0 8px 6px rgba(0,0,0,.4))" }} />;
          })}
          {rotas.map((r, i) => {
            const e = inOut(prog(t, r.emMs, r.emMs + (r.durMs ?? 1500))); if (!r.icone || t < r.emMs) return null;
            const m = meio(r), q = (u: number, A: number, B: number, C: number) => (1 - u) ** 2 * A + 2 * u * (1 - u) * B + u * u * C, P = (u: number) => px([q(u, r.de[0], m[0], r.ate[0]), -q(u, -r.de[1] * EY, m[1], -r.ate[1] * EY) / EY]), [x, y] = P(e), [x2, y2] = P(Math.min(1, e + 0.02)), [x1, y1] = P(Math.max(0, e - 0.02));
            const ang = (Math.atan2(y2 - y1, x2 - x1) * 180) / Math.PI;
            return <g key={i} transform={`translate(${x} ${y})`} style={{ filter: "drop-shadow(0 9px 5px rgba(0,0,0,.45))" }}>{r.icone === "aviao" ? <path transform={`rotate(${ang + 90}) scale(1.5)`} d="M0 -24C3 -24 4 -18 4 -12L24 4V9L4 3V14L10 19V22L0 19L-10 22V19L-4 14V3L-24 9V4L-4 -12C-4 -18 -3 -24 0 -24Z" fill="#F4EFE6" stroke={colors.ink} strokeWidth={1.6} /> : <g transform={`scale(${x2 < x1 ? -1.35 : 1.35} 1.35) rotate(${Math.sin(t / 330) * 5})`} stroke="#2A1B0C" strokeWidth={1.8} strokeLinejoin="round"><path d="M-26 6H28L20 20H-18Z" fill="#7A4A22" /><path d="M-8 6V-34M12 6V-27" /><path d="M-8 -32Q10 -20 -8 -4ZM12 -25Q27 -14 12 -2ZM-10 -28L-25 0H-10Z" fill="#F8F1DF" /></g>}</g>;
          })}
        </svg>
      </AbsoluteFill>
      {inclina > 0 && <AbsoluteFill style={{ background: `linear-gradient(${c.mar} 3%, transparent 38%)` }} />}
        {pinos.map((p, i) => {
          const u = t - p.emMs; if (u < 0 || (p.somemMs !== undefined && t > p.somemMs)) return null;
          const [x, y, f] = tela(p.em), e = outBack(prog(u, 0, 420), 1.6), onda = prog(u % 1300, 0, 1100);
          return <div key={i} style={{ position: "absolute", left: x, top: y, transform: `scale(${f})`, transformOrigin: "0 0" }}>
            <div style={{ position: "absolute", width: 90, height: 90, margin: -45, borderRadius: 99, border: `4px solid ${colors.primary}`, transform: `scale(${0.2 + onda}, ${(0.2 + onda) * Math.cos((inclina * Math.PI) / 180)})`, opacity: 1 - onda }} />
            <div style={{ position: "absolute" }}>
              <svg width={56} height={76} viewBox="-28 -76 56 76" style={{ position: "absolute", left: -28, top: -76, transformOrigin: "50% 100%", transform: `scale(${e}) rotateY(${(1 - outCubic(prog(u, 0, 900))) * 540}deg)`, overflow: "visible" }}><path d="M0 0C-7 -18 -25 -30 -25 -49A25 25 0 0 1 25 -49C25 -30 7 -18 0 0Z" fill={colors.primary} stroke="#fff" strokeWidth={3} /><circle cy={-49} r={9.5} fill="#fff" /></svg>
              <div style={{ position: "absolute", ...(p.lado === "esquerda" ? { right: 38, textAlign: "right" as const } : { left: 38 }), top: -76, whiteSpace: "nowrap", color: c.texto, textShadow: tema === "antigo" ? "0 0 8px #EBD9AC, 0 0 3px #EBD9AC" : "0 2px 10px #000, 0 0 4px #000" }}><div style={{ ...titulo, fontSize: 40, lineHeight: 1 }}>{p.texto.slice(0, Math.ceil(prog(u, 150, 150 + p.texto.length * 45) * p.texto.length))}</div>{p.sub && <div style={{ ...MONO, fontSize: 21, marginTop: 6, opacity: prog(u, 600, 850) }}>{p.sub}</div>}</div>
            </div>
          </div>;
        })}
      {nuvens && Array.from({ length: 6 }, (_, i) => { const e = inOut(prog(t, 0, 2200)), l = i % 2 ? 1 : -1; return <div key={i} style={{ position: "absolute", left: w * (0.5 + l * (0.12 + random(`n${i}`) * 0.3 + e * 0.75)), top: h * (0.05 + (i / 6) * 0.9), width: w * 0.55, height: h * 0.34, transform: "translate(-50%,-50%)", background: "radial-gradient(ellipse at 35% 55%, #fff 0, transparent 46%), radial-gradient(ellipse at 62% 42%, #fff 0, transparent 50%), radial-gradient(ellipse at 78% 62%, #EAE6DC 0, transparent 40%)", filter: "blur(9px)", opacity: 0.93 }} />; })}
      {tema === "antigo" && grao(0.5)}
      <AbsoluteFill style={{ boxShadow: `inset 0 0 170px ${tema === "antigo" ? "rgba(60,34,8,.6)" : "rgba(0,0,0,.75)"}` }} />
      {anoAgora !== undefined && <div style={{ ...titulo, position: "absolute", right: 54, bottom: 40, fontSize: 110, lineHeight: 1, color: tema === "antigo" ? "#8E1D1D" : colors.surface, textShadow: tema === "antigo" ? "0 0 16px #EBD9AC" : "0 4px 24px #000" }}>{anoAgora}</div>}
    </AbsoluteFill>
  );
};
/** foto de enchimento para amostras (imagem de satélite da NASA) */
export const FotoTeste: React.FC<{ x?: number; y?: number; zoom?: number }> = ({ x = 50, y = 50, zoom = 5 }) => <Img src={staticFile("assets/globo/terra.webp")} style={{ position: "absolute", inset: 0, width: "100%", height: "100%", objectFit: "cover", objectPosition: "50% 50%", transformOrigin: `${x}% ${y}%`, transform: `scale(${zoom})` }} />;
