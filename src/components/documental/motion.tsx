/**
 * Motion graphics 2D reutilizáveis (relógio, calendário, contador, gráfico, seta…).
 * Movimento estudado em referências do Pinterest e redesenhado com a paleta do canal: docs/motion-graphics.md.
 *
 * Todos recebem `t` = ms desde a entrada do elemento (pode ser negativo) e são determinísticos:
 * <Relogio t={ms - s.startMs} de={600} ate={930} durMs={4000} />
 */
import type { CSSProperties, ReactNode } from "react";
import { AbsoluteFill, random, useVideoConfig } from "remotion";
import { inOut, mix, outCubic, prog } from "../../lib/globo";
import { colors, fonts } from "../../theme/tokens";

type XY = [number, number];
const D = Math.PI / 180;
export const titulo: CSSProperties = { fontFamily: fonts.heading, fontWeight: 700, fontVariantNumeric: "tabular-nums" };
export const num = (v: number) => Math.round(v).toLocaleString("pt-BR");
/** passa um pouco do alvo e volta */
export const outBack = (x: number, forca = 1.7) => {
  const k = Math.min(1, Math.max(0, x)) - 1;
  return 1 + (forca + 1) * k ** 3 + forca * k ** 2;
};

/** fundo escuro de museu, para os gráficos que não vão sobre foto */
export const FundoEscuro: React.FC<{ children?: ReactNode }> = ({ children }) => (
  <AbsoluteFill style={{ background: "radial-gradient(ellipse 62% 70% at 50% 45%, #1A212C 0%, #0D1117 55%, #05070B 100%)", overflow: "hidden" }}>{children}</AbsoluteFill>
);
export const Centro: React.FC<{ children: ReactNode }> = ({ children }) => <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}>{children}</AbsoluteFill>;

/* ---------- tempo ---------- */

/** espera: barras acesas em rodízio, com cauda */
export const Espera: React.FC<{ t: number; tamanho?: number; cor?: string; barras?: number; voltaMs?: number }> = ({ t, tamanho = 170, cor = colors.surface, barras = 16, voltaMs = 1250 }) => {
  const passo = Math.floor((t / voltaMs) * barras);
  return (
    <svg width={tamanho} height={tamanho} viewBox="-50 -50 100 100" style={{ opacity: prog(t, 0, 300) }}>
      {Array.from({ length: barras }, (_, i) => {
        const atraso = (((passo - i) % barras) + barras) % barras;
        return <rect key={i} x={-2.6} y={-48} width={5.2} height={20} rx={2.6} fill={cor} opacity={mix(0.95, 0.1, Math.min(1, atraso / (barras * 0.75)))} transform={`rotate(${(i * 360) / barras})`} />;
      })}
    </svg>
  );
};

/** relógio de parede com as horas correndo; de/ate em minutos do dia. A luz passeia e a sombra dos ponteiros acompanha. */
export const Relogio: React.FC<{ t: number; de: number; ate: number; durMs: number; tamanho?: number }> = ({ t, de, ate, durMs, tamanho = 560 }) => {
  const min = mix(de, ate, inOut(prog(t, 0, durMs)));
  const luz = (t / 9000) * 360 * D;
  const lx = Math.cos(luz), ly = Math.sin(luz);
  const ponteiro = (ang: number, comp: number, larg: number) => (
    <path d={`M0 ${-comp} L${larg} 0 L${larg * 0.5} ${comp * 0.16} L${-larg * 0.5} ${comp * 0.16} L${-larg} 0 Z`} transform={`rotate(${ang})`} />
  );
  const par = <>{ponteiro((min / 720) * 360, 60, 4.2)}{ponteiro((min / 60) * 360, 86, 3.2)}<circle r={5.4} /></>;
  return (
    <svg width={tamanho} height={tamanho} viewBox="-110 -110 220 220" style={{ opacity: prog(t, 0, 350), overflow: "visible", filter: "drop-shadow(0 26px 40px rgba(0,0,0,.6))" }}>
      <defs>
        <radialGradient id="rel-luz" cx={0.5 + lx * 0.22} cy={0.5 + ly * 0.22} r={0.75}><stop offset="0" stopColor="#FFFBF1" /><stop offset="0.6" stopColor="#E5DAC4" /><stop offset="1" stopColor="#A99B80" /></radialGradient>
        <filter id="rel-sombra" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation={1.6} /></filter>
      </defs>
      <circle r={108} fill={colors.ink} stroke="#39424F" strokeWidth={1.5} />
      <circle r={102} fill="url(#rel-luz)" />
      {Array.from({ length: 60 }, (_, i) => <circle key={i} cx={Math.sin(i * 6 * D) * 95} cy={-Math.cos(i * 6 * D) * 95} r={i % 5 ? 0.8 : 1.9} fill={colors.ink} />)}
      {Array.from({ length: 12 }, (_, i) => <text key={i} x={Math.sin((i + 1) * 30 * D) * 79} y={-Math.cos((i + 1) * 30 * D) * 79 + 6.6} textAnchor="middle" style={{ ...titulo, fontSize: 19, fill: colors.ink }}>{i + 1}</text>)}
      <g transform={`translate(${-lx * 5} ${-ly * 5})`} opacity={0.3} filter="url(#rel-sombra)">{par}</g>
      <g fill={colors.ink}>{par}</g>
      <circle r={2.4} fill={colors.primary} />
    </svg>
  );
};

/** instante (0–1) em que inOut chega a y */
const inversoInOut = (y: number) => (y < 0.5 ? Math.cbrt(y / 4) : 1 - Math.cbrt((1 - y) * 2) / 2);

/** calendário de parede: as folhas caem, disparam no meio e freiam no último valor */
export const Calendario: React.FC<{ t: number; folhas: (string | number)[]; durMs: number; faixa?: string; tamanho?: number }> = ({ t, folhas, durMs, faixa, tamanho = 420 }) => {
  const n = folhas.length - 1;
  const cai = Array.from({ length: n }, (_, i) => 200 + inversoInOut((i + 0.15) / n) * (durMs - 200));
  // no trecho rápido cada folha cai mais depressa, senão as folhas em branco tapam os números
  const queda = cai.map((c, i) => Math.min(460, Math.max(150, ((cai[i + 1] ?? Infinity) - c) * 2.2)));
  const atual = cai.filter((c) => t >= c).length;
  const maior = Math.max(...folhas.map((f) => String(f).length));
  const corpo = Math.min(190, 350 / (maior * 0.66));
  const folha = (valor: string | number, sombra: number) => (
    <div style={{ ...titulo, position: "absolute", inset: 0, background: "linear-gradient(#FBF7EF, #EFE7D8)", color: colors.ink, display: "flex", alignItems: "center", justifyContent: "center", fontSize: corpo, letterSpacing: -2, borderRadius: "0 0 8px 8px", boxShadow: "0 6px 18px rgba(0,0,0,.28)" }}>
      {valor}
      <div style={{ position: "absolute", inset: 0, background: colors.ink, opacity: sombra, borderRadius: "0 0 8px 8px" }} />
    </div>
  );
  // a folha nova começa na sombra da que está caindo
  const ultima = atual > 0 ? prog(t, cai[atual - 1], cai[atual - 1] + queda[atual - 1] * 0.7) : 1;
  return (
    <div style={{ width: tamanho, height: tamanho * 1.08, opacity: prog(t, 0, 300) }}>
      <div style={{ width: 420, height: 454, position: "relative", transform: `scale(${tamanho / 420})`, transformOrigin: "0 0" }}>
        <div style={{ position: "absolute", inset: "14px 0 0", background: "#2C3440", borderRadius: 20, boxShadow: "0 34px 60px rgba(0,0,0,.6)" }} />
        <div style={{ position: "absolute", left: 14, right: 14, top: 104, height: 336, background: "#CFC5B2", borderRadius: "0 0 10px 10px" }} />
        <div style={{ position: "absolute", left: 14, right: 14, top: 104, height: 326 }}>
          {folha(folhas[atual], mix(0.28, 0, ultima))}
          {cai.map((c, i) => {
            if (i >= atual || t > c + queda[i]) return null;
            const k = prog(t, c, c + queda[i]);
            const giro = (random(`folha${i}`) - 0.35) * 16;
            return <div key={i} style={{ position: "absolute", inset: 0, zIndex: n - i, opacity: 1 - prog(k, 0.72, 1), transform: `translateY(${k * k * 420 + k * 90}px) rotate(${giro * k}deg)` }}>{folha(folhas[i], 0)}</div>;
          })}
        </div>
        <div style={{ ...titulo, position: "absolute", left: 14, right: 14, top: 26, height: 78, zIndex: 50, background: colors.primary, borderRadius: "12px 12px 0 0", color: colors.surface, fontSize: 32, letterSpacing: 3, textTransform: "uppercase", display: "flex", alignItems: "center", justifyContent: "center", boxShadow: "0 4px 8px rgba(0,0,0,.25)" }}>{faixa}</div>
        {[78, 324].map((x) => <div key={x} style={{ position: "absolute", left: x, top: -6, width: 18, height: 58, borderRadius: 9, background: "linear-gradient(90deg,#8A94A3,#4B5563)", zIndex: 51 }} />)}
      </div>
    </div>
  );
};

/** data que se monta: palavras → cartão → dia; com `eventos`, o cartão escurece e vira agenda */
export const CartaoData: React.FC<{ t: number; semana: string; dia: string; mes: string; eventos?: { titulo: string; hora: string; cor?: string }[]; abreMs?: number }> = ({ t, semana, dia, mes, eventos = [], abreMs = 2500 }) => {
  const c = inOut(prog(t, 850, 1400));
  const a = eventos.length ? inOut(prog(t, abreMs, abreMs + 620)) : 0;
  const alturaAberta = 96 + eventos.length * 92;
  const w = mix(270, 540, a), h = mix(270, alturaAberta, a);
  const topo = -h / 2 + mix(50, 48, a);
  const entra = (em: number): CSSProperties => {
    const k = outCubic(prog(t, em, em + 420));
    return { opacity: k, filter: k < 1 ? `blur(${(1 - k) * 12}px)` : undefined, marginTop: (1 - k) * -46 };
  };
  const palavra = (texto: string, x: number, y: number, tam: number, cor: string, em: number) => (
    <div key={texto} style={{ position: "absolute", left: x, top: y, transform: "translate(-50%,-50%)" }}>
      <div style={{ ...titulo, fontSize: tam, color: cor, whiteSpace: "nowrap", lineHeight: 1, ...entra(em) }}>{texto}</div>
    </div>
  );
  const cinza = a > 0.5 ? "#9AA4B2" : c > 0.5 ? "#6B7280" : "#B9C0CA";
  return (
    <div style={{ position: "relative", width: 0, height: 0 }}>
      <div style={{ position: "absolute", width: w, height: h, left: -w / 2 + (1 - c) * 520, top: -h / 2, borderRadius: 34, background: colors.surface, opacity: c, filter: c < 1 ? `blur(${(1 - c) * 16}px)` : undefined, boxShadow: "0 30px 70px rgba(0,0,0,.5)", overflow: "hidden" }}>
        <div style={{ position: "absolute", inset: 0, background: "#1B222D", opacity: a }} />
      </div>
      {palavra(semana, mix(mix(-78, -46, c), -w / 2 + 68, a), mix(0, topo, c), mix(mix(76, 38, c), 34, a), colors.primary, 0)}
      {palavra(mes, mix(mix(78, 46, c), -w / 2 + 202, a), mix(0, topo, c), mix(mix(76, 38, c), 34, a), cinza, 240)}
      {[...dia].map((d, i) => {
        const passo = mix(84, 21, a);
        return palavra(d, mix(0, -w / 2 + 135, a) + (i - (dia.length - 1) / 2) * passo, mix(32, topo, a), mix(146, 34, a), a > 0.5 ? colors.surface : colors.ink, 1450 + i * 130);
      }).map((el, i) => <div key={i} style={{ position: "absolute" }}>{el}</div>)}
      {eventos.map((e, i) => {
        const k = outCubic(prog(t, abreMs + 380 + i * 150, abreMs + 880 + i * 150));
        const cor = e.cor ?? colors.primary;
        return (
          <div key={i} style={{ position: "absolute", left: -246, top: -alturaAberta / 2 + 88 + i * 92, width: 492, height: 80, boxSizing: "border-box", padding: "12px 20px", borderRadius: 16, background: `${cor}2E`, borderLeft: `6px solid ${cor}`, opacity: k, filter: k < 1 ? `blur(${(1 - k) * 9}px)` : undefined, transform: `translateY(${(1 - k) * -26}px)` }}>
            <div style={{ ...titulo, fontSize: 25, color: colors.surface, lineHeight: 1.15 }}>{e.titulo}</div>
            <div style={{ fontFamily: fonts.mono, fontWeight: 600, fontSize: 18, color: cor, marginTop: 4 }}>{e.hora}</div>
          </div>
        );
      })}
    </div>
  );
};

/* ---------- números ---------- */

const ICONES = {
  curtir: "M1 21h4V9H1v12zm22-11c0-1.1-.9-2-2-2h-6.31l.95-4.57.03-.32c0-.41-.17-.79-.44-1.06L14.17 1 7.59 7.59C7.22 7.95 7 8.45 7 9v10c0 1.1.9 2 2 2h9c.83 0 1.54-.5 1.84-1.22l3.02-7.05c.09-.23.14-.47.14-.73v-2z",
  comentar: "M20 2H4c-1.1 0-2 .9-2 2v18l4-4h14c1.1 0 2-.9 2-2V4c0-1.1-.9-2-2-2z",
  pessoa: "M12 12a5 5 0 1 0 0-10 5 5 0 0 0 0 10zm0 2c-4 0-10 2-10 6v2h20v-2c0-4-6-6-10-6z",
} as const;

/** número que sobe com barra de progresso, num painel que gira devagar diante da câmera */
export const Contador: React.FC<{ t: number; valor: number; rotulo?: string; durMs: number; secundarios?: { icone: keyof typeof ICONES; valor: number }[]; largura?: number }> = ({ t, valor, rotulo, durMs, secundarios = [], largura = 760 }) => {
  const p = inOut(prog(t, 150, durMs)) * 0.55 + outCubic(prog(t, 150, durMs)) * 0.45;
  const giro = mix(24, -15, prog(t, 0, durMs * 1.25));
  return (
    <div style={{ perspective: 1100, opacity: prog(t, 0, 300) }}>
      <div style={{ width: largura, transform: `rotateY(${giro}deg) rotateX(${mix(9, 3, prog(t, 0, durMs))}deg) scale(${mix(0.94, 1.03, prog(t, 0, durMs * 1.25))})`, color: colors.surface }}>
        <div style={{ ...titulo, display: "flex", alignItems: "baseline", justifyContent: "space-between", fontSize: 104, lineHeight: 1, letterSpacing: -2 }}>
          <span>{num(valor * p)}</span>
          {rotulo && <span style={{ fontSize: 36, letterSpacing: 0, opacity: 0.75 }}>{rotulo}</span>}
        </div>
        <div style={{ height: 8, marginTop: 22, borderRadius: 4, background: "rgba(244,239,230,.16)" }}><div style={{ height: 8, borderRadius: 4, width: `${p * 100}%`, background: colors.primary, boxShadow: "0 0 18px rgba(239,68,68,.6)" }} /></div>
        <div style={{ display: "flex", gap: 90, marginTop: 28 }}>
          {secundarios.map((s, i) => (
            <div key={i} style={{ ...titulo, display: "flex", alignItems: "center", gap: 18, fontSize: 44 }}>
              <svg width={46} height={46} viewBox="0 0 24 24"><path d={ICONES[s.icone]} fill={colors.primary} /></svg>{num(s.valor * p)}
            </div>
          ))}
        </div>
      </div>
    </div>
  );
};

/** linha em zigue-zague que cresce para sempre: a ponta fica parada em x=ponta e o mundo corre para a esquerda */
const linhaViva = (t: number, o: { semente: string; vel: number; ponta: XY; inclina: number; ruido: number; passo?: number }): XY[] => {
  const passo = o.passo ?? 74;
  const s = t * o.vel;
  const r = (i: number) => (random(`${o.semente}${i}`) - 0.5) * 2 * o.ruido;
  const f = (s % passo) / passo;
  const base = Math.floor(s / passo);
  const y = (atras: number, ruido: number) => o.ponta[1] + atras * o.inclina - ruido;
  const pts: XY[] = [[o.ponta[0], y(0, mix(r(base), r(base + 1), f))]];
  for (let i = base; pts[pts.length - 1][0] > -200; i--) {
    const atras = s - i * passo;
    pts.push([o.ponta[0] - atras, y(atras, r(i))]);
  }
  return pts;
};
const caminho = (p: XY[]) => p.map(([x, y], i) => `${i ? "L" : "M"}${x.toFixed(1)} ${y.toFixed(1)}`).join(" ");

/** gráfico em papel: linha principal, linhas-fantasma em outras velocidades e porcentagem correndo */
export const GraficoPapel: React.FC<{ t: number; ate: number; durMs: number; prefixo?: string; sufixo?: string; cor?: string }> = ({ t, ate, durMs, prefixo = "+", sufixo = "%", cor = colors.primary }) => {
  const desl = (t * 0.1) % 120;
  return (
    <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 45%, #FBF7EF 30%, #E6DCC8 75%, #BFB197 100%)", overflow: "hidden" }}>
      <AbsoluteFill style={{ perspective: 1300 }}>
        <svg width={1280} height={720} viewBox="0 0 1280 720" style={{ overflow: "visible", transform: `rotateY(${mix(-16, -9, prog(t, 0, durMs))}deg) rotateZ(-4deg) scale(1.12)` }}>
          <g stroke={colors.ink} strokeOpacity={0.09}>
            {Array.from({ length: 14 }, (_, i) => <path key={i} d={`M${i * 120 - desl} -200 V920`} />)}
            {Array.from({ length: 10 }, (_, i) => <path key={i} d={`M-200 ${i * 120 - 180 + desl * 0.4} H1480`} />)}
          </g>
          <g fill="none" strokeLinejoin="round" strokeLinecap="round">
            <path d={caminho(linhaViva(t, { semente: "f1", vel: 0.3, ponta: [1080, 150], inclina: 0.5, ruido: 90, passo: 170 }))} stroke={cor} strokeOpacity={0.16} strokeWidth={26} style={{ filter: "blur(3px)" }} />
            <path d={caminho(linhaViva(t, { semente: "f2", vel: 0.12, ponta: [620, 90], inclina: 0.62, ruido: 46 }))} stroke={colors.ink} strokeOpacity={0.2} strokeWidth={4} />
            <path d={caminho(linhaViva(t, { semente: "f3", vel: 0.16, ponta: [830, 330], inclina: 0.55, ruido: 30, passo: 46 }))} stroke={colors.ink} strokeOpacity={0.35} strokeWidth={2.5} />
            <path d={caminho(linhaViva(t, { semente: "p", vel: 0.2, ponta: [760, 210], inclina: 0.62, ruido: 62, passo: 96 }))} stroke={cor} strokeWidth={13} style={{ filter: "drop-shadow(0 10px 8px rgba(13,17,23,.22))" }} />
          </g>
          <text x={1130} y={500} textAnchor="end" style={{ ...titulo, fontSize: 112, fill: colors.ink, letterSpacing: -3 }}>{prefixo}{num(ate * inOut(prog(t, 0, durMs)))}{sufixo}</text>
        </svg>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

/** painel de bolsa: barras que sobem, linha brilhante com seta e cotações flutuando em profundidades diferentes */
export const GraficoMercado: React.FC<{ t: number; cor?: string; ruidoTexto?: number }> = ({ t, cor = colors.secondary, ruidoTexto = 14 }) => {
  const LARG = 74;
  const s = t * 0.07;
  const linha = linhaViva(t, { semente: "m", vel: 0.17, ponta: [760, 250], inclina: 0.62, ruido: 66, passo: 82 });
  const [[px, py], [qx, qy]] = linha;
  const ang = Math.atan2(py - qy, px - qx) / D;
  const i0 = Math.floor(s / LARG);
  return (
    <AbsoluteFill style={{ background: "#04080B", overflow: "hidden", perspective: 1000 }}>
      <svg width={1280} height={720} viewBox="0 0 1280 720" style={{ overflow: "visible", transform: `rotateY(${mix(-22, -14, prog(t, 0, 9000))}deg) rotateX(6deg) scale(1.2)` }}>
        <defs><linearGradient id="merc" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor={cor} stopOpacity={0.75} /><stop offset="1" stopColor={cor} stopOpacity={0.1} /></linearGradient></defs>
        <g stroke={cor} strokeOpacity={0.16}>
          {Array.from({ length: 15 }, (_, i) => <path key={i} d={`M${i * 110 - (s % 110) - 60} -160 V880`} />)}
          {Array.from({ length: 10 }, (_, i) => <path key={i} d={`M-160 ${i * 110 - 130} H1440`} />)}
        </g>
        {Array.from({ length: 21 }, (_, j) => {
          const i = i0 + j;
          const x = i * LARG - s - 60;
          const h = (90 + Math.max(0, x) * 0.42 + random(`b${i}`) * 170) * outCubic(prog(t, j * 35, j * 35 + 700)) + Math.sin(t / 420 + i) * 9;
          return <rect key={i} x={x} y={780 - h} width={LARG - 14} height={Math.max(0, h)} fill="url(#merc)" />;
        })}
        {Array.from({ length: ruidoTexto }, (_, i) => {
          const prof = 0.5 + random(`p${i}`);
          const volta = 1700;
          const x = ((((random(`x${i}`) * volta - t * 0.1 * prof) % volta) + volta) % volta) - 200;
          const v = 40 + random(`v${i}-${Math.floor(t / 400 + i / 3)}`) * 220;
          return <text key={i} x={x} y={((i * 0.618) % 1) * 640 + 40} style={{ fontFamily: fonts.mono, fontWeight: 600, fontSize: 17 + prof * 15, fill: cor, opacity: 0.25 + prof * 0.35 }}>{v.toFixed(2).replace(".", ",")} {random(`d${i}`) > 0.35 ? "▲" : "▼"}</text>;
        })}
        <g style={{ filter: `drop-shadow(0 0 7px ${cor}) drop-shadow(0 0 22px ${cor})` }}>
          <path d={caminho(linha)} fill="none" stroke="#F3FEFF" strokeWidth={7} strokeLinejoin="round" />
          <path d="M20 0 L-14 -17 L-6 0 L-14 17 Z" fill="#F3FEFF" transform={`translate(${px} ${py}) rotate(${ang})`} />
        </g>
      </svg>
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at 55% 45%, transparent 40%, rgba(4,8,11,.85) 100%)" }} />
    </AbsoluteFill>
  );
};

/* ---------- destaque ---------- */

/** seta de luz desenhada de `de` até `ate`; `curva` = quanto ela arqueia (px, sinal escolhe o lado). Serve sobre foto. */
export const Seta: React.FC<{ t: number; de: XY; ate: XY; curva?: number; desenhaMs?: number; saiEmMs?: number; cor?: string; espessura?: number }> = ({ t, de, ate, curva = 80, desenhaMs = 700, saiEmMs, cor = colors.accent, espessura = 8 }) => {
  if (t <= 0) return null;
  const k = Math.max(0.02, outCubic(prog(t, 0, desenhaMs)));
  const [dx, dy] = [ate[0] - de[0], ate[1] - de[1]];
  const comp = Math.hypot(dx, dy) || 1;
  const meio: XY = [(de[0] + ate[0]) / 2 + (dy / comp) * curva * 2, (de[1] + ate[1]) / 2 - (dx / comp) * curva * 2];
  const m2 = (a: XY, b: XY): XY => [mix(a[0], b[0], k), mix(a[1], b[1], k)];
  const q1 = m2(de, meio); // trecho 0–k da curva
  const q2 = m2(q1, m2(meio, ate));
  const ang = Math.atan2(q2[1] - q1[1], q2[0] - q1[0]) / D;
  const c = espessura * 4.2 * Math.min(1, prog(t, 0, 180) + 0.3);
  const sai = saiEmMs === undefined ? 1 : 1 - prog(t, saiEmMs, saiEmMs + 260);
  const pulso = 1 + Math.sin(t / 260) * 0.12;
  return (
    <AbsoluteFill style={{ opacity: sai }}>
      <svg width="100%" height="100%" style={{ overflow: "visible", filter: `drop-shadow(0 0 ${6 * pulso}px ${cor}) drop-shadow(0 0 ${20 * pulso}px ${cor})` }}>
        <path d={`M${de} Q${q1} ${q2}`} fill="none" stroke={cor} strokeWidth={espessura} strokeLinecap="round" />
        <path d={`M${c} 0 L${-c * 0.75} ${-c * 0.68} L${-c * 0.35} 0 L${-c * 0.75} ${c * 0.68} Z`} fill={cor} transform={`translate(${q2}) rotate(${ang})`} />
      </svg>
    </AbsoluteFill>
  );
};

/** anel que completa, enche de cor e solta o ✓ */
export const AnelConfirma: React.FC<{ t: number; durMs: number; tamanho?: number; cor?: string }> = ({ t, durMs, tamanho = 340, cor = colors.primary }) => {
  const p = inOut(prog(t, 100, durMs));
  const enche = inOut(prog(t, durMs, durMs + 380));
  const v = prog(t, durMs + 330, durMs + 760);
  const r = mix(46, 25, enche); // o traço engrossa para dentro até fechar o miolo
  return (
    <svg width={tamanho} height={tamanho} viewBox="-52 -52 104 104" style={{ opacity: prog(t, 0, 250), overflow: "visible" }}>
      <circle r={46} fill="none" stroke={colors.surface} strokeOpacity={0.16} strokeWidth={4} />
      <circle r={r} fill="none" stroke={cor} strokeWidth={mix(4, 50, enche)} pathLength={1} strokeDasharray={p >= 1 ? undefined : `${p} 2`} transform="rotate(-90)" />
      {v > 0 && <path d="M-21 2 L-6 17 L22 -13" fill="none" stroke={colors.surface} strokeWidth={10} strokeLinejoin="round" strokeLinecap="round" transform={`scale(${outBack(v, 2.4)})`} />}
    </svg>
  );
};

/** chave liga/desliga: o botão encolhe ao toque, desliza e solta. `trocas` = instantes em que muda de estado */
export const Chave: React.FC<{ t: number; trocas: number[]; ligada?: boolean; icones?: boolean; largura?: number; cor?: string }> = ({ t, trocas, ligada = false, icones = true, largura = 360, cor = colors.primary }) => {
  let on = ligada ? 1 : 0;
  let aperto = 0;
  for (const em of trocas) {
    const destino = on > 0.5 ? 0 : 1;
    on = mix(on, destino, inOut(prog(t, em, em + 340)));
    aperto = Math.max(aperto, outCubic(prog(t, em - 170, em)) * (1 - inOut(prog(t, em + 300, em + 520))));
    if (t < em + 340) break;
  }
  const bot = mix(40, 34, aperto);
  return (
    <svg width={largura} height={largura / 2} viewBox="-104 -52 208 104" style={{ overflow: "visible", opacity: prog(t, 0, 250) }}>
      <rect x={-100} y={-50} width={200} height={100} rx={50} fill="#39424F" />
      <rect x={-100} y={-50} width={200} height={100} rx={50} fill={cor} opacity={on} style={{ filter: `drop-shadow(0 0 ${on * 16}px ${cor})` }} />
      <g transform={`translate(${mix(-50, 50, on)} 0)`}>
        <circle r={bot} fill={colors.surface} style={{ filter: `drop-shadow(0 ${mix(7, 2, aperto)}px ${mix(7, 3, aperto)}px rgba(0,0,0,.4))` }} />
        {icones && <g fill="none" strokeWidth={6} strokeLinecap="round" strokeLinejoin="round"><path d="M-13 1 L-4 10 L14 -9" stroke={cor} opacity={prog(on, 0.5, 0.9)} /><path d="M-10 -10 L10 10 M10 -10 L-10 10" stroke="#8A94A3" opacity={1 - prog(on, 0.1, 0.5)} /></g>}
      </g>
    </svg>
  );
};

const FITA = "M-16 -22 H16 V22 L0 9 L-16 22 Z";
/** ícone de contorno que estoura: bolha → anel → ícone cheio com salto → faíscas. `forma` = path em volta de 0,0 (~44 de altura) */
export const Estouro: React.FC<{ t: number; tocaMs?: number; forma?: string; tamanho?: number; cor?: string; faisca?: string }> = ({ t, tocaMs = 500, forma = FITA, tamanho = 420, cor = colors.primary, faisca = colors.accent }) => {
  const u = t - tocaMs;
  const some = prog(u, 0, 260);
  const bolha = outCubic(prog(u, 220, 480));
  const furo = outCubic(prog(u, 380, 580));
  const salto = u < 580 ? outCubic(prog(u, 380, 580)) * 1.55 : mix(1.55, 1, outBack(prog(u, 580, 960), 1.2));
  const f = prog(u, 540, 1080);
  const R = mix(8, 58, bolha);
  return (
    <svg width={tamanho} height={tamanho} viewBox="-90 -90 180 180" style={{ overflow: "visible" }}>
      {some < 1 && <path d={forma} fill="none" stroke={colors.surface} strokeWidth={5} opacity={prog(t, 0, 250) * (1 - some)} transform={`scale(${mix(1, 0.7, some)})`} />}
      {bolha > 0 && furo < 1 && <circle r={R - (R * (1 - furo)) / 2} fill="none" stroke={cor} strokeWidth={R * (1 - furo)} />}
      {u >= 380 && <path d={forma} fill={cor} transform={`scale(${salto})`} />}
      {f > 0 && f < 1 && Array.from({ length: 8 }, (_, i) => {
        const r = mix(38, 78, outCubic(f));
        return <rect key={i} x={-2} y={-r} width={4} height={mix(11, 3, f)} rx={2} fill={i % 2 ? faisca : colors.surface} opacity={1 - f * f} transform={`rotate(${i * 45})`} />;
      })}
    </svg>
  );
};

/* ---------- conteúdo ---------- */

/** aparelho genérico com qualquer conteúdo na tela (360×780); entra subindo e gira devagar */
export const Celular: React.FC<{ t: number; altura?: number; children?: ReactNode; giro?: [number, number]; durMs?: number }> = ({ t, altura = 620, children, giro = [-20, 10], durMs = 5000 }) => {
  const e = outCubic(prog(t, 0, 800));
  const k = altura / 812;
  return (
    <div style={{ perspective: 1500 }}>
      <div style={{ width: 392 * k, height: altura, opacity: prog(t, 0, 300), transform: `translateY(${(1 - e) * 160}px) rotateY(${mix(giro[0], giro[1], prog(t, 0, durMs))}deg) rotateX(4deg)` }}>
        <div style={{ position: "relative", width: 392, height: 812, transform: `scale(${k})`, transformOrigin: "0 0", borderRadius: 66, background: "linear-gradient(120deg,#C3CBD6,#7B8696 30%,#A3ADBB 70%,#6B7686)", boxShadow: "0 60px 90px rgba(0,0,0,.65)" }}>
          <div style={{ position: "absolute", inset: 5, borderRadius: 61, background: "#000" }} />
          <div style={{ position: "absolute", left: 16, top: 16, width: 360, height: 780, borderRadius: 50, overflow: "hidden", background: colors.background }}>{children}</div>
          <div style={{ position: "absolute", left: 141, top: 30, width: 110, height: 32, borderRadius: 16, background: "#000" }} />
        </div>
      </div>
    </div>
  );
};

/** cartões em fila: o do centro cresce e acende, os vizinhos ficam atrás e apagados. Volta ao começo no fim. */
export const Carrossel: React.FC<{ t: number; itens: { rotulo: string; conteudo: ReactNode }[]; pausaMs?: number; trocaMs?: number }> = ({ t, itens, pausaMs = 950, trocaMs = 520 }) => {
  const n = itens.length;
  const ciclo = pausaMs + trocaMs;
  const u = Math.max(0, t);
  const i0 = Math.floor(u / ciclo);
  const pos = i0 + inOut(prog(u % ciclo, pausaMs, ciclo));
  const parado = 1 - Math.sin(Math.PI * (pos - i0)); // na troca os vizinhos se recolhem
  return (
    <div style={{ position: "relative", width: 0, height: 0, opacity: prog(t, 0, 350) }}>
      {itens.map((it, i) => {
        const o = ((((i - pos + n / 2) % n) + n) % n) - n / 2;
        const d = Math.abs(o);
        if (d > 1.6) return null;
        const luz = 1 - Math.min(1, d);
        return (
          <div key={i} style={{ position: "absolute", left: -140, top: -190, width: 280, height: 380, zIndex: Math.round(100 - d * 40), opacity: 1 - prog(d, 1.05, 1.5), transform: `translateX(${o * mix(200, 262, parado)}px) scale(${mix(0.72, 1, luz)})`, borderRadius: 34, background: "linear-gradient(160deg,#2A323E,#151B24)", border: "1.5px solid rgba(244,239,230,.14)", boxShadow: "0 30px 60px rgba(0,0,0,.6)", overflow: "hidden" }}>
            <div style={{ position: "absolute", inset: "0 0 86px", display: "flex", alignItems: "center", justifyContent: "center" }}>{it.conteudo}</div>
            <div style={{ ...titulo, position: "absolute", left: 0, right: 0, bottom: 34, textAlign: "center", fontSize: 29, color: colors.surface }}>{it.rotulo}</div>
            <div style={{ position: "absolute", inset: 0, background: "#0B0F15", opacity: mix(0.66, 0, luz) }} />
          </div>
        );
      })}
    </div>
  );
};

/** peça de largura fixa que encolhe sozinha quando a tela é mais estreita (Short) */
export const cabendo = <P extends object>(Peca: React.FC<P>, largura: (p: P) => number): React.FC<P> => function Cabendo(p: P) {
  const { width: w } = useVideoConfig();
  return <div style={{ zoom: Math.min(1, (w * 0.93) / largura(p)) }}><Peca {...p} /></div>;
};
