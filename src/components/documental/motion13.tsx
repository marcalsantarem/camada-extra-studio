/**
 * Décima terceira parte da biblioteca: quiz (Short de pergunta e resposta, badge QUIZ). Quadro 720×1280.
 * Identidade: cada alternativa é uma camada do logo (chapa de canto cortado com aresta colorida). Código de cores fixo:
 * ciano = tempo correndo · vermelho = tempo acabando ou erro · âmbar = resposta certa (a "camada paga" do canal).
 * Mesma regra de motion.tsx: `t` = ms desde a entrada, tudo determinístico. Guia: docs/quiz.md.
 */
import type { CSSProperties, ReactNode } from "react";
import { AbsoluteFill, Img, random, staticFile, useVideoConfig } from "remotion";
import { inOut, mix, outCubic, prog } from "../../lib/globo";
import { colors, fonts } from "../../theme/tokens";
import { outBack, titulo } from "./motion";

const LETRAS = "ABCDEF", PAINEL = "#1A2230", APAGADO = "#8A94A3";
const mono: CSSProperties = { fontFamily: fonts.mono, fontWeight: 600 };
/** onda que sobe e morre: 0 → 1 → 0 */
const pulso = (t: number, em: number, dur: number) => (t < em || t > em + dur ? 0 : Math.sin(prog(t, em, em + dur) * Math.PI));

/** chapa de canto cortado, a "camada" do logo: face + aresta colorida por baixo */
const Chapa: React.FC<{ cor?: string; aresta?: string; corte?: number; funda?: number; style?: CSSProperties; children?: ReactNode }> = ({ cor = PAINEL, aresta = colors.secondary, corte = 22, funda = 7, style, children }) => {
  const forma = `polygon(${corte}px 0, 100% 0, 100% calc(100% - ${corte}px), calc(100% - ${corte}px) 100%, 0 100%, 0 ${corte}px)`;
  return (
    <div style={{ position: "relative", filter: "drop-shadow(0 14px 18px rgba(0,0,0,.45))", ...style }}>
      <div style={{ position: "absolute", inset: 0, transform: `translate(${funda * 0.7}px, ${funda}px)`, background: aresta, clipPath: forma }} />
      <div style={{ position: "relative", width: "100%", height: "100%", background: cor, clipPath: forma, overflow: "hidden", boxSizing: "border-box" }}>{children}</div>
    </div>
  );
};

const Visto: React.FC<{ k: number; tam?: number; cor?: string }> = ({ k, tam = 46, cor = colors.ink }) => (
  <svg width={tam} height={tam} viewBox="0 0 40 40"><path d="M7 21 L17 31 L34 10" fill="none" stroke={cor} strokeWidth={6.5} strokeLinecap="square" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - k} opacity={k > 0 ? 1 : 0} /></svg>
);
const Xis: React.FC<{ k: number; tam?: number }> = ({ k, tam = 38 }) => (
  <svg width={tam} height={tam} viewBox="0 0 40 40" opacity={k > 0 ? 1 : 0}>
    {["M9 9 L31 31", "M31 9 L9 31"].map((d, i) => <path key={d} d={d} stroke={colors.primary} strokeWidth={6} pathLength={1} strokeDasharray={1} strokeDashoffset={1 - prog(k, i * 0.5, i * 0.5 + 0.5)} />)}
  </svg>
);

/* ---------- palco ---------- */

/** fundo do quiz: palco escuro com feixes girando e "?" à deriva. `tensao` = [início, fim] do timer (avermelha e pulsa nos 3 s finais); `acertoMs` = clarão âmbar da resposta */
export const FundoQuiz: React.FC<{ t: number; tensao?: [number, number]; acertoMs?: number; ambar?: boolean }> = ({ t, tensao, acertoMs, ambar = false }) => {
  const { width: W, height: H } = useVideoConfig();
  const resta = tensao ? tensao[1] - t : Infinity;
  const aperto = tensao && t >= tensao[0] && resta > 0 ? prog(3000 - resta, 0, 3000) : 0;
  const bate = aperto > 0 ? 0.55 + 0.45 * Math.exp(-(((3000 - resta) % 1000) / 260)) : 0;
  const claro = ambar ? 1 : acertoMs !== undefined ? outCubic(prog(t, acertoMs, acertoMs + 260)) : 0;
  const flash = acertoMs !== undefined && t >= acertoMs ? Math.exp(-(t - acertoMs) / 240) : 0;
  const feixe = claro > 0.5 ? "245,158,11" : "6,182,212";
  return (
    <AbsoluteFill style={{ background: "radial-gradient(ellipse 85% 60% at 50% 42%, #1C2634 0%, #0D1117 58%, #05070B 100%)", overflow: "hidden" }}>
      <div style={{ position: "absolute", left: W / 2 - H, top: H * 0.42 - H, width: H * 2, height: H * 2, transform: `rotate(${t / 140}deg)`, background: `repeating-conic-gradient(rgba(${feixe},${mix(0.055, 0.2, claro)}) 0deg 9deg, transparent 9deg 30deg)`, WebkitMaskImage: "radial-gradient(circle, #000 0%, transparent 46%)", maskImage: "radial-gradient(circle, #000 0%, transparent 46%)" }} />
      {Array.from({ length: 9 }, (_, i) => {
        const r = (k: string) => random(`quiz-${k}${i}`), tam = 60 + r("s") * 130, y = (((r("y") - (t / 1000) * (0.012 + r("v") * 0.02)) % 1) + 1) % 1;
        return <div data-decorative="1" key={i} style={{ ...titulo, position: "absolute", left: r("x") * W - tam / 3, top: y * (H + 260) - 200, fontSize: tam, lineHeight: 1, color: "transparent", WebkitTextStroke: `2px rgba(244,239,230,${0.05 + r("o") * 0.06})`, transform: `rotate(${(r("g") - 0.5) * 50 + Math.sin(t / 1900 + i) * 6}deg)` }}>?</div>;
      })}
      <AbsoluteFill style={{ background: "radial-gradient(ellipse 75% 62% at 50% 45%, transparent 45%, rgba(239,68,68,.62) 130%)", opacity: aperto * bate }} />
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 55%, #FFD27A, #F59E0B 70%)", mixBlendMode: "screen", opacity: flash * 0.5 }} />
    </AbsoluteFill>
  );
};

/** confete em losangos do logo, estourando de um ponto (x, y de 0 a 1) */
export const QuizConfete: React.FC<{ t: number; x?: number; y?: number; quantos?: number; forca?: number }> = ({ t, x = 0.5, y = 0.42, quantos = 70, forca = 1 }) => {
  const { width: W, height: H } = useVideoConfig(), s = t / 1000;
  if (t < 0 || s > 4) return null;
  return (
    <svg width={W} height={H} style={{ position: "absolute", inset: 0 }}>
      {Array.from({ length: quantos }, (_, i) => {
        const r = (k: string) => random(`conf-${k}${i}`), a = -Math.PI / 2 + (r("a") - 0.5) * 3.6, v = (500 + r("v") * 1100) * forca;
        const freio = (1 - Math.exp(-2.1 * s)) / 2.1; // o ar segura o papel
        const px = x * W + Math.cos(a) * v * freio + Math.sin(s * 3 + i) * 14, py = y * H + Math.sin(a) * v * freio + 210 * s * s, l = 9 + r("l") * 13;
        return <path key={i} d={`M${-l * 0.5} ${-l * 0.2} L${l * 0.5} ${-l * 0.8} V${l * 0.2} L${-l * 0.5} ${l * 0.8} Z`} fill={[colors.primary, colors.accent, colors.secondary, colors.surface][i % 4]} transform={`translate(${px} ${py}) rotate(${r("r") * 360 + s * (r("w") - 0.5) * 700}) scale(${Math.cos(s * (5 + r("f") * 6) + i)} 1)`} opacity={1 - prog(s, 2.6, 3.8)} />;
      })}
    </svg>
  );
};

/** personagem que assiste ao quiz: troca de pose nos instantes de `poses`, com um pulinho em cada troca */
export const QuizTorcida: React.FC<{ t: number; poses: { atMs: number; pose: string }[]; variant?: string; altura?: number; flip?: boolean }> = ({ t, poses, variant = "padrao", altura = 230, flip = false }) => {
  const atual = [...poses].reverse().find((p) => t >= p.atMs) ?? poses[0], d = t - atual.atMs;
  const salto = Math.sin(prog(d, 0, 300) * Math.PI) * 24, treme = atual.pose === "em_panico" ? Math.sin(t / 26) * 3 : 0, respira = 1 + Math.sin(t / 420) * 0.008;
  return (
    <div style={{ width: altura * 0.8, height: altura, transform: `translate(${treme}px, ${-salto}px) scale(${flip ? -1 : 1}, ${respira * (1 - pulso(t, atual.atMs + 280, 160) * 0.06)})`, transformOrigin: "50% 100%", filter: "drop-shadow(0 12px 14px rgba(0,0,0,.5))" }}>
      <Img src={staticFile(`assets/characters/sprites/${variant}/${atual.pose}.png`)} style={{ height: altura, display: "block" }} />
    </div>
  );
};

/* ---------- abertura ---------- */

/** vinheta de ~1,5 s: as letras caem como camadas do logo, uma chapa por vez. Já nasce legível no primeiro quadro */
export const QuizAbertura: React.FC<{ t: number; texto?: string; chamada?: string; sub?: string; passoMs?: number }> = ({ t: t0, texto = "QUIZ", chamada = "CAMADA EXTRA", sub, passoMs = 110 }) => {
  const t = t0 + 170; // o quadro 0 já tem a primeira chapa no lugar e a segunda chegando
  const { width: W, height: H } = useVideoConfig(), n = texto.length, lado = Math.min(150, (W * 0.86) / n);
  const cores: [string, string, string][] = [[colors.primary, "#8E1D1D", colors.surface], [colors.surface, colors.accent, colors.ink], [colors.secondary, "#0B5563", colors.ink], [colors.accent, "#8A5606", colors.ink]];
  const fim = (n - 1) * passoMs + 200, treme = [...texto].reduce((s, _, i) => s + pulso(t, i * passoMs + 150, 130), 0);
  const k = outCubic(prog(t, fim, fim + 260));
  return (
    <AbsoluteFill style={{ transform: `translateY(${treme * 7}px)` }}>
      <div style={{ ...mono, position: "absolute", left: 0, right: 0, top: H * 0.235, textAlign: "center", fontSize: 27, letterSpacing: 9, color: colors.surface }}>{chamada}</div>
      {[...texto].map((l, i) => {
        const q = prog(t + (i === 0 ? 130 : i === 1 ? 60 : 0), i * passoMs, i * passoMs + 190), cai = q * q, [face, aresta, tinta] = cores[i % 4];
        const amassa = pulso(t, i * passoMs + 185, 170);
        return (
          <div key={i} style={{ position: "absolute", left: W / 2 + (i - n / 2) * lado, top: H * 0.4 - (i - (n - 1) / 2) * lado * 0.27 - lado * 0.72, width: lado, height: lado * 1.44, opacity: q > 0 ? 1 : 0, transform: `translateY(${(1 - cai) * -620}px) rotate(${(1 - cai) * (i % 2 ? 14 : -14)}deg) skewY(-15deg) scale(${1 + amassa * 0.05}, ${1 - amassa * 0.1})`, transformOrigin: "50% 100%" }}>
            <div style={{ position: "absolute", inset: 0, transform: "translate(9px, 15px)", background: aresta, boxShadow: "0 34px 40px rgba(0,0,0,.5)" }} />
            <div style={{ ...titulo, position: "absolute", inset: 0, background: face, color: tinta, display: "flex", alignItems: "center", justifyContent: "center", fontSize: lado * 1.06, lineHeight: 1 }}>{l}</div>
          </div>
        );
      })}
      {sub && <div style={{ position: "absolute", left: 0, right: 0, top: H * 0.545, display: "flex", justifyContent: "center", opacity: k, transform: `translateY(${(1 - k) * 26}px)` }}><div style={{ ...titulo, fontSize: 44, color: colors.accent, textAlign: "center" }}>{sub}</div></div>}
    </AbsoluteFill>
  );
};

/* ---------- pergunta ---------- */

/** linha do topo: selo [ + QUIZ ], em que pergunta estamos (uma camada por pergunta) e a dificuldade */
export const QuizTopo: React.FC<{ t: number; atual?: number; total?: number; nivel?: "FÁCIL" | "MÉDIO" | "DIFÍCIL" | "IMPOSSÍVEL"; largura?: number; selo?: string }> = ({ t, atual = 1, total = 1, nivel, largura = 580, selo = "QUIZ" }) => {
  const forca = nivel ? { FÁCIL: 1, MÉDIO: 2, DIFÍCIL: 3, IMPOSSÍVEL: 4 }[nivel] : 0;
  return (
    <div style={{ ...mono, width: largura, display: "flex", justifyContent: "space-between", alignItems: "center", fontSize: 25, color: colors.surface, opacity: outCubic(prog(t, 0, 260)) }}>
      <span>[ <span style={{ color: colors.primary }}>+</span> {selo} ]</span>
      {total > 1 && <span style={{ display: "flex", gap: 7 }}>{Array.from({ length: total }, (_, i) => <span key={i} style={{ width: Math.min(34, 200 / total), height: 13, transform: "skewX(-24deg)", background: i + 1 < atual ? colors.accent : i + 1 === atual ? colors.surface : "#39424F" }} />)}</span>}
      {nivel && <span style={{ display: "flex", gap: 9, alignItems: "center" }}>{nivel}<span style={{ display: "flex", gap: 4, alignItems: "flex-end" }}>{[1, 2, 3, 4].map((i) => <span key={i} style={{ width: 7, height: 8 + i * 5, background: i <= forca ? (forca > 2 ? colors.primary : colors.accent) : "#39424F" }} />)}</span></span>}
    </div>
  );
};

/** maior letra (até 68 px) em que o texto quebrado em linhas cabe na caixa */
const corpoQueCabe = (palavras: string[], w: number, h: number) => {
  for (let c = 68; c > 26; c -= 2) {
    let linhas = 1, x = 0;
    for (const p of palavras) { const l = p.length * c * 0.58; if (x > 0 && x + c * 0.27 + l > w) { linhas++; x = l; } else x += (x ? c * 0.27 : 0) + l; }
    if (linhas * c * 1.1 <= h) return c;
  }
  return 26;
};

/** cartão da pergunta: a chapa abre e cada palavra entra em sequência; `em` = instantes das palavras (senão, `passoMs`); `destaque` fica em vermelho */
export const QuizPergunta: React.FC<{ t: number; texto: string; destaque?: string[]; em?: number[]; passoMs?: number; largura?: number; altura?: number; corpo?: number; figura?: ReactNode }> = ({ t, texto, destaque = [], em, passoMs = 75, largura = 580, altura = 210, corpo, figura }) => {
  const palavras = texto.split(" "), abre = outBack(prog(t, 0, 340), 1.1), limpa = (p: string) => p.toLowerCase().replace(/[?!.,:;]/g, "");
  const tam = corpo ?? corpoQueCabe(palavras, largura - 76, figura ? altura * 0.4 : altura - 34), alvo = destaque.map(limpa);
  return (
    <div style={{ width: largura, height: altura, transform: `scaleY(${abre}) rotate(${(1 - abre) * -3}deg)`, opacity: prog(t, 0, 90) }}>
      <Chapa cor={colors.surface} aresta={colors.primary} corte={30} funda={11} style={{ width: "100%", height: "100%" }}>
        <div style={{ ...titulo, width: "100%", height: "100%", boxSizing: "border-box", padding: "14px 34px", display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", gap: 14 }}>
          {figura && <div style={{ position: "relative", width: "100%", flex: 1, overflow: "hidden" }}>{figura}</div>}
          <div style={{ display: "flex", flexWrap: "wrap", justifyContent: "center", columnGap: tam * 0.27, fontSize: tam, lineHeight: 1.1, letterSpacing: -1 }}>
            {palavras.map((p, i) => { const k = prog(t, em?.[i] ?? 140 + i * passoMs, (em?.[i] ?? 140 + i * passoMs) + 230); return <span key={i} style={{ color: alvo.includes(limpa(p)) ? "#D92F2F" : colors.ink, opacity: Math.min(1, k * 2.5), transform: `translateY(${(1 - outBack(k)) * 30}px)`, display: "inline-block" }}>{p}</span>; })}
          </div>
        </div>
      </Chapa>
    </div>
  );
};

/** em que alternativa está o holofote do suspense: corre, freia e para na certa */
const holofote = (t: number, n: number, certa: number, deMs: number, ateMs: number) => {
  if (t < deMs || t >= ateMs) return -1;
  const passos = n * 2 + certa; // duas voltas e para na certa
  return Math.floor(mix(0, passos + 0.999, 1 - (1 - prog(t, deMs, ateMs - 160)) ** 2.1)) % n;
};

/**
 * alternativas A–F. Entram nos instantes de `em`; `apagaMs` tira erradas uma a uma antes da hora (dica); de `suspenseMs` a `revelaMs` o holofote corre e para na certa;
 * em `revelaMs` a certa fica âmbar com ✓ e as erradas apagam com ×. `escolha` marca (vermelho) uma resposta errada dada antes. `figura` + formato "grade" para opções com imagem.
 */
export const QuizOpcoes: React.FC<{ t: number; opcoes: { texto: string; figura?: ReactNode }[]; certa: number; em?: number[]; passoMs?: number; suspenseMs?: number; revelaMs?: number; apagaMs?: { opcao: number; emMs: number }[]; escolha?: number; formato?: "lista" | "grade"; largura?: number; altura?: number; vao?: number; corpo?: number }> = ({ t, opcoes, certa, em, passoMs = 130, suspenseMs, revelaMs = Infinity, apagaMs = [], escolha, formato = "lista", largura = 580, altura, vao = 20, corpo }) => {
  const grade = formato === "grade", n = opcoes.length, h = altura ?? (grade ? 220 : 92), w = grade ? (largura - vao) / 2 : largura;
  const maior = Math.max(...opcoes.map((o) => o.texto.length)), tam = corpo ?? (grade ? Math.min(32, 380 / maior) : Math.min(44, ((w - 170) / maior) * 1.72));
  const luz = suspenseMs !== undefined && Number.isFinite(revelaMs) ? holofote(t, n, certa, suspenseMs, revelaMs) : -1;
  return (
    <div style={{ position: "relative", width: largura, height: grade ? Math.ceil(n / 2) * (h + vao) - vao : n * (h + vao) - vao }}>
      {opcoes.map((o, i) => {
        const ini = em?.[i] ?? i * passoMs, k = prog(t, ini, ini + 340);
        // vaga vazia: mostra quantas alternativas ainda vêm
        if (k <= 0) return <div key={i} style={{ position: "absolute", left: grade ? (i % 2) * (w + vao) : 0, top: (grade ? Math.floor(i / 2) : i) * (h + vao), width: w, height: h, boxSizing: "border-box", border: "2px dashed #3A4656", opacity: 0.7 * prog(t, 250 + i * 90, 500 + i * 90) }} />;
        const ok = i === certa, r = prog(t, revelaMs, revelaMs + 320), cai = apagaMs.find((a) => a.opcao === i)?.emMs ?? (ok ? Infinity : revelaMs + 60 + i * 60);
        const morta = ok ? 0 : outCubic(prog(t, cai, cai + 300)), venceu = ok && t >= revelaMs, acesa = luz === i, errou = escolha === i && !ok && t >= revelaMs;
        const lado = outBack(k, 1.2), brilho = venceu ? prog(t, revelaMs + 180, revelaMs + 800) : 0, noSuspense = suspenseMs !== undefined && t >= suspenseMs && t < revelaMs && !acesa ? 0.62 : 1;
        const face = venceu ? colors.accent : errou ? colors.primary : PAINEL, tinta = venceu ? colors.ink : colors.surface;
        return (
          <div key={i} style={{ position: "absolute", left: grade ? (i % 2) * (w + vao) : 0, top: (grade ? Math.floor(i / 2) : i) * (h + vao), width: w, height: h, zIndex: venceu ? 5 : 1, opacity: Math.min(1, k * 3) * mix(1, errou ? 0.75 : 0.34, morta) * noSuspense, transform: `translateX(${(1 - lado) * -(grade ? 120 : 420) + morta * -10}px) scale(${(venceu ? 1 + 0.055 * outBack(r, 4) : 1) * (acesa ? 1.02 : 1) * mix(1, 0.965, morta)})` }}>
            {venceu && [0, 130].map((d) => { const q = outCubic(prog(t, revelaMs + d, revelaMs + d + 620)); return <div key={d} style={{ position: "absolute", inset: -q * 46, border: `${6 * (1 - q)}px solid ${colors.accent}`, opacity: 1 - q }} />; })}
            <Chapa cor={face} aresta={venceu ? "#8A5606" : acesa ? colors.accent : morta > 0 ? "#2A313B" : colors.secondary} style={{ width: "100%", height: "100%" }}>
              {o.figura && <div style={{ position: "absolute", inset: grade ? "0 0 58px 0" : `0 0 0 ${w - h * 1.5}px`, overflow: "hidden" }}>{o.figura}</div>}
              <div style={{ position: "absolute", left: 0, right: 0, bottom: 0, height: grade ? 58 : "100%", background: grade ? face : undefined, display: "flex", alignItems: "center" }}>
                <div style={{ ...titulo, height: "100%", width: grade ? 58 : 88, flexShrink: 0, display: "flex", alignItems: "center", justifyContent: "center", background: venceu ? colors.ink : acesa ? colors.accent : colors.surface, color: venceu ? colors.accent : colors.ink, fontSize: grade ? 32 : 50, clipPath: "polygon(0 0, 100% 0, 84% 100%, 0 100%)" }}>{LETRAS[i]}</div>
                <div style={{ ...titulo, position: "relative", flex: 1, padding: grade ? "0 6px 0 8px" : "0 10px 0 18px", fontSize: tam, lineHeight: 1.05, letterSpacing: -0.5, color: tinta, whiteSpace: "nowrap" }}>{o.texto}</div>
                <div style={{ width: grade ? 44 : 66, display: "flex", justifyContent: "center" }}>{ok ? <Visto k={prog(t, revelaMs + 120, revelaMs + 380)} tam={grade ? 32 : 50} /> : <Xis k={prog(t, cai, cai + 260)} tam={grade ? 26 : 38} />}</div>
              </div>
              {brilho > 0 && brilho < 1 && <div style={{ position: "absolute", top: 0, bottom: 0, left: `${mix(-35, 125, brilho)}%`, width: "22%", background: "linear-gradient(90deg,transparent,rgba(255,255,255,.75),transparent)", transform: "skewX(-24deg)" }} />}
            </Chapa>
          </div>
        );
      })}
    </div>
  );
};

/* ---------- timer ---------- */

/** contagem regressiva de `segundos` a partir de `iniMs`. "hexagono" (com régua, a forma do logo), "barra" (faixa estreita) ou "camadas" (uma chapa some por segundo). Nos 3 s finais fica vermelha e pulsa; em zero, estoura em "TEMPO!" */
export const QuizTimer: React.FC<{ t: number; segundos: number; iniMs?: number; formato?: "hexagono" | "barra" | "camadas"; tamanho?: number; fimTexto?: string }> = ({ t, segundos, iniMs = 0, formato = "hexagono", tamanho = 210, fimTexto = "TEMPO!" }) => {
  const c = t - iniMs, total = segundos * 1000, resta = Math.max(0, total - c), n = c <= 0 ? segundos : Math.ceil(resta / 1000), acabou = c >= total;
  const q = 1 - prog(c, 0, total), dentro = c <= 0 ? 1000 : (total - resta) % 1000, fim = !acabou && c > 0 && n <= 3, cor = acabou || fim ? colors.primary : colors.secondary;
  const bate = c > 0 && !acabou ? Math.exp(-dentro / 130) : 0, chega = outBack(prog(t, 0, 360)), escala = chega * (1 + bate * (fim ? 0.13 : 0.04)) * (acabou ? 1 + 0.16 * Math.exp(-(c - total) / 120) : 1), treme = fim ? Math.sin(t / 17) * 2.4 : 0;
  const numero = (corpo: number) => <span style={{ ...titulo, fontSize: corpo, lineHeight: 1, color: fim ? "#FF7A7A" : colors.surface, display: "inline-block", transform: `translateY(${-bate * 9}px) scale(${1 + bate * 0.16})` }}>{n}</span>;
  if (formato === "barra") return (
    <div style={{ width: tamanho, display: "flex", alignItems: "center", gap: 18, opacity: prog(t, 0, 200), transform: `translateX(${treme}px)` }}>
      <div style={{ position: "relative", flex: 1, height: 26, background: "#242C38", clipPath: "polygon(12px 0,100% 0,calc(100% - 12px) 100%,0 100%)" }}>
        <div style={{ position: "absolute", inset: 0, width: `${q * 100}%`, background: cor }} />
        {Array.from({ length: segundos - 1 }, (_, i) => <div key={i} style={{ position: "absolute", left: `${((i + 1) / segundos) * 100}%`, top: 0, bottom: 0, width: 3, background: colors.ink, transform: "skewX(-24deg)" }} />)}
      </div>
      <div style={{ width: 56, textAlign: "center" }}>{numero(54)}</div>
    </div>
  );
  if (formato === "camadas") return (
    <div style={{ width: tamanho, height: segundos * 24 + 80, position: "relative", transform: `translateX(${treme}px)`, opacity: prog(t, 0, 200) }}>
      <svg width={tamanho} height={segundos * 24 + 80} style={{ overflow: "visible" }}>
        {Array.from({ length: segundos }, (_, i) => { const some = outCubic(prog(c, (segundos - 1 - i) * 1000 + 760, (segundos - i) * 1000)), y = (segundos - 1 - i) * 24 + 40 - some * 70, topo = i === n - 1; const L = tamanho / 2; return <g key={i} opacity={(1 - some) * prog(t, i * 45, i * 45 + 160)} transform={`translate(${L} ${y + 6})`}><path d={`M0 -38 L${L} 0 L0 38 L${-L} 0 Z`} transform="translate(0 11)" fill={colors.ink} /><path d={`M0 -38 L${L} 0 L0 38 L${-L} 0 Z`} fill={topo ? cor : i % 2 ? "#2C3645" : "#364253"} stroke={colors.ink} strokeWidth={2} />{topo && <text y={15} textAnchor="middle" style={{ ...titulo, fontSize: 44, fill: fim ? colors.surface : colors.ink }}>{n}</text>}</g>; })}
      </svg>
      {acabou && <div style={{ ...titulo, position: "absolute", inset: 0, display: "flex", alignItems: "center", justifyContent: "center", fontSize: tamanho * 0.24, color: colors.primary }}>{fimTexto}</div>}
    </div>
  );
  const hex = (r: number) => Array.from({ length: 6 }, (_, i) => { const a = (i * 60 - 90) * (Math.PI / 180); return `${i ? "L" : "M"}${(Math.cos(a) * r).toFixed(2)} ${(Math.sin(a) * r).toFixed(2)}`; }).join(" ") + " Z";
  // cabeça do traço: ponto do hexágono em que o tempo está
  const onde = (1 - q) * 6, lado = Math.min(5, Math.floor(onde)), va = (i: number) => { const a = (i * 60 - 90) * (Math.PI / 180); return [Math.cos(a) * 82, Math.sin(a) * 82]; }, [p0, p1] = [va(lado), va(lado + 1)], f = onde - lado;
  const onda = acabou ? outCubic(prog(c, total, total + 520)) : 0;
  return (
    <svg width={tamanho} height={tamanho} viewBox="-110 -110 220 220" style={{ overflow: "visible", transform: `translateX(${treme}px) scale(${escala})`, filter: "drop-shadow(0 16px 22px rgba(0,0,0,.55))" }}>
      <path d={hex(98)} fill={colors.ink} stroke="#39424F" strokeWidth={2} />
      <path d={hex(68)} fill={acabou ? colors.primary : fim ? "#3A1418" : PAINEL} />
      <path d={hex(82)} fill="none" stroke="#2A3340" strokeWidth={15} />
      {/* o traço some no sentido do relógio, a partir do topo */}
      {q > 0 && <path d={hex(82)} fill="none" stroke={cor} strokeWidth={15} pathLength={1} strokeDasharray={`${q} 2`} strokeDashoffset={q - 1} />}
      {Array.from({ length: segundos * 2 }, (_, i) => { const p = (i / (segundos * 2)) * 6, l = Math.floor(p), g = p - l, [a, b] = [va(l), va(l + 1)], x = mix(a[0], b[0], g) / 82, y = mix(a[1], b[1], g) / 82; return <line key={i} x1={x * 103} y1={y * 103} x2={x * (i % 2 ? 108 : 114)} y2={y * (i % 2 ? 108 : 114)} stroke={i / (segundos * 2) >= 1 - q ? cor : "#39424F"} strokeWidth={2.5} />; })}
      {q > 0 && q < 1 && <circle cx={mix(p0[0], p1[0], f)} cy={mix(p0[1], p1[1], f)} r={9 + bate * 4} fill={colors.surface} />}
      {onda > 0 && onda < 1 && <path d={hex(98 + onda * 90)} fill="none" stroke={colors.primary} strokeWidth={10 * (1 - onda)} />}
      {acabou
        ? <text y={10} textAnchor="middle" style={{ ...titulo, fontSize: Math.min(60, 104 / (fimTexto.length * 0.62)), fill: colors.surface }}>{fimTexto}</text>
        : <text y={31} textAnchor="middle" transform={`scale(${1 + bate * 0.18})`} style={{ ...titulo, fontSize: n > 9 ? 72 : 90, fill: fim ? "#FF8A8A" : colors.surface }}>{n}</text>}
    </svg>
  );
};

/* ---------- resposta e resultados ---------- */

/** tela da resposta: letra gigante (ou "✓"/"×") na chapa âmbar, o texto e uma linha de explicação (`nota`, em `notaMs`). Com `foto` (imagem real), a foto ocupa o alto e a letra vira selo no canto dela */
export const QuizResposta: React.FC<{ t: number; letra: string; texto: string; nota?: string; notaMs?: number; rotulo?: string; figura?: ReactNode; foto?: ReactNode }> = ({ t, letra, texto, nota, notaMs = 900, rotulo = "RESPOSTA CERTA", figura, foto }) => {
  const { width: W, height: H } = useVideoConfig(), bate = outBack(prog(t, 0, 320), 2.4), k = outCubic(prog(t, 220, 520)), q = outCubic(prog(t, notaMs, notaMs + 340)), corpo = Math.min(92, (W * 0.84) / (texto.length * 0.6));
  const sinal = letra === "✓" ? "M7 21 L17 31 L34 10" : letra === "×" ? "M9 9 L31 31 M31 9 L9 31" : undefined;
  const marca = (tam: number) => <div style={{ ...titulo, width: "100%", height: "100%", display: "flex", alignItems: "center", justifyContent: "center", fontSize: tam, lineHeight: 1, color: colors.ink }}>{sinal ? <svg width={tam * 0.9} height={tam * 0.9} viewBox="0 0 40 40"><path d={sinal} fill="none" stroke={colors.ink} strokeWidth={6.5} strokeLinecap="square" /></svg> : letra}</div>;
  if (foto) return (
    <AbsoluteFill>
      <div style={{ position: "absolute", left: W * 0.48 - 290, top: 176, transform: `scale(${mix(1.25, 1, outCubic(prog(t, 0, 300)))}) rotate(${mix(4, -1.2, outCubic(prog(t, 0, 420)))}deg)`, opacity: prog(t, 0, 80) }}>
        <Chapa cor={colors.ink} aresta={colors.accent} corte={40} funda={14} style={{ width: 580, height: 480 }}><div style={{ position: "absolute", inset: 0, transform: `scale(${1.04 + t / 90000})` }}>{foto}</div></Chapa>
        <div style={{ position: "absolute", left: -16, bottom: -62, transform: `scale(${bate}) rotate(-6deg)` }}><Chapa cor={colors.accent} aresta="#8A5606" corte={26} funda={11} style={{ width: 136, height: 136 }}>{marca(112)}</Chapa></div>
      </div>
      <div style={{ ...titulo, position: "absolute", left: W * 0.48 - 290, width: 580, top: 742, fontSize: Math.min(84, 580 / (texto.length * 0.6)), lineHeight: 1.05, letterSpacing: -2, color: colors.accent, opacity: k, transform: `translateY(${(1 - k) * 40}px)` }}>{texto}</div>
      {nota && <div style={{ position: "absolute", left: W * 0.48 - 290, width: 580, top: 848, fontFamily: fonts.body, fontWeight: 500, fontSize: 38, lineHeight: 1.24, color: colors.surface, opacity: q, transform: `translateY(${(1 - q) * 20}px)` }}>{nota}</div>}
    </AbsoluteFill>
  );
  return (
    <AbsoluteFill>
      <div style={{ ...mono, position: "absolute", left: 0, right: 0, top: H * 0.125, textAlign: "center", fontSize: 29, letterSpacing: 6, color: colors.accent, opacity: prog(t, 60, 260) }}>{rotulo}</div>
      <div style={{ position: "absolute", left: W / 2 - 135, top: H * 0.185, transform: `scale(${mix(1.9, 1, bate)}) rotate(${mix(-14, -4, bate) + Math.sin(t / 700) * 1.2}deg)`, opacity: prog(t, 0, 80) }}>
        <Chapa cor={colors.accent} aresta="#8A5606" corte={48} funda={18} style={{ width: 270, height: 270 }}>
          {figura ?? marca(230)}
        </Chapa>
      </div>
      <div style={{ ...titulo, position: "absolute", left: 0, right: 0, top: H * 0.435, textAlign: "center", fontSize: corpo, lineHeight: 1.05, letterSpacing: -2, color: colors.surface, opacity: k, transform: `translateY(${(1 - k) * 40}px)`, textShadow: "0 8px 24px rgba(0,0,0,.6)" }}>{texto}</div>
      {nota && <div style={{ position: "absolute", left: W * 0.1, right: W * 0.1, top: H * 0.515, textAlign: "center", fontFamily: fonts.body, fontWeight: 500, fontSize: 37, lineHeight: 1.25, color: "#D8D2C6", opacity: q, transform: `translateY(${(1 - q) * 20}px)` }}>{nota}</div>}
    </AbsoluteFill>
  );
};

/** resultado por letra marcada ("se você marcou A…"): cada linha acende em `em`; a `certa` fica âmbar. Bom para uma pergunta só */
export const QuizPerfil: React.FC<{ t: number; perfis: { titulo: string; texto?: string }[]; certa?: number; em?: number[]; passoMs?: number; largura?: number; altura?: number }> = ({ t, perfis, certa, em, passoMs = 420, largura = 580, altura = 124 }) => (
  <div style={{ width: largura, display: "flex", flexDirection: "column", gap: 22 }}>
    {perfis.map((p, i) => {
      const ini = em?.[i] ?? i * passoMs, k = outBack(prog(t, ini, ini + 340), 1.2), ok = i === certa, viva = pulso(t, ini, 520);
      return (
        <div key={i} style={{ height: altura, opacity: prog(t, ini, ini + 120), transform: `translateX(${(1 - k) * (i % 2 ? 260 : -260)}px) scale(${1 + viva * 0.025})` }}>
          <Chapa cor={ok ? colors.accent : PAINEL} aresta={ok ? "#8A5606" : colors.secondary} corte={24} style={{ width: "100%", height: "100%" }}>
            <div style={{ height: "100%", display: "flex", alignItems: "center" }}>
              <div style={{ ...titulo, height: "100%", width: 108, flexShrink: 0, display: "flex", alignItems: "center", justifyContent: "center", fontSize: 64, background: ok ? colors.ink : colors.surface, color: ok ? colors.accent : colors.ink, clipPath: "polygon(0 0,100% 0,84% 100%,0 100%)" }}>{LETRAS[i]}</div>
              <div style={{ padding: "0 14px 0 18px" }}>
                <div style={{ ...titulo, fontSize: Math.min(42, 700 / p.titulo.length), lineHeight: 1.05, color: ok ? colors.ink : colors.surface, whiteSpace: "nowrap" }}>{p.titulo}</div>
                {p.texto && <div style={{ fontFamily: fonts.body, fontWeight: 500, fontSize: 27, marginTop: 5, color: ok ? "#3A2604" : "#B9C0CA", whiteSpace: "nowrap" }}>{p.texto}</div>}
              </div>
            </div>
          </Chapa>
        </div>
      );
    })}
  </div>
);

/** placar final de quiz com várias perguntas: "quantas você acertou?" e a escada de títulos, da faixa mais baixa à mais alta (a última, âmbar) */
export const QuizPlacar: React.FC<{ t: number; total: number; faixas: { de: number; ate: number; titulo: string }[]; em?: number[]; passoMs?: number; largura?: number; pergunta?: string }> = ({ t, total, faixas, em, passoMs = 480, largura = 580, pergunta = "QUANTAS VOCÊ ACERTOU?" }) => (
  <div style={{ width: largura }}>
    <div style={{ ...titulo, fontSize: Math.min(56, (largura / pergunta.length) * 1.6), color: colors.surface, textAlign: "center", whiteSpace: "nowrap", opacity: prog(t, 0, 220) }}>{pergunta}</div>
    <div style={{ display: "flex", gap: 9, justifyContent: "center", margin: "28px 0 40px" }}>{Array.from({ length: total }, (_, i) => { const k = outBack(prog(t, 160 + i * 70, 400 + i * 70), 2.5); return <div key={i} style={{ width: Math.min(66, largura / total - 14), height: 34, background: colors.accent, transform: `skewX(-24deg) scale(${k})` }} />; })}</div>
    <div style={{ display: "flex", flexDirection: "column-reverse", gap: 20 }}>
      {faixas.map((f, i) => {
        const ini = em?.[i] ?? 700 + i * passoMs, k = outBack(prog(t, ini, ini + 340), 1.3), topo = i === faixas.length - 1;
        return (
          <div key={i} style={{ height: 98, opacity: prog(t, ini, ini + 110), transform: `translateY(${(1 - k) * 70}px)` }}>
            <Chapa cor={topo ? colors.accent : PAINEL} aresta={topo ? "#8A5606" : colors.secondary} style={{ width: "100%", height: "100%" }}>
              <div style={{ ...titulo, height: "100%", display: "flex", alignItems: "center", color: topo ? colors.ink : colors.surface }}>
                <div style={{ width: 136, textAlign: "center", fontSize: 44, color: topo ? colors.ink : colors.accent }}>{f.de === f.ate ? f.de : `${f.de}–${f.ate}`}</div>
                <div style={{ fontSize: Math.min(40, 660 / f.titulo.length), whiteSpace: "nowrap" }}>{f.titulo}</div>
              </div>
            </Chapa>
          </div>
        );
      })}
    </div>
  </div>
);

/** como o público respondeu, em % por alternativa. Só com número de verdade (enquete do canal), com a origem em `fonte` */
export const QuizVotos: React.FC<{ t: number; votos: { texto: string; pct: number }[]; certa?: number; fonte: string; durMs?: number; largura?: number }> = ({ t, votos, certa, fonte, durMs = 1100, largura = 580 }) => (
  <div style={{ width: largura, display: "flex", flexDirection: "column", gap: 20 }}>
    {votos.map((v, i) => {
      const k = inOut(prog(t, i * 110, i * 110 + durMs)), ok = i === certa;
      return (
        <div key={i} style={{ opacity: prog(t, i * 110, i * 110 + 180) }}>
          <div style={{ ...titulo, display: "flex", justifyContent: "space-between", fontSize: 34, color: ok ? colors.accent : colors.surface, marginBottom: 8 }}><span>{LETRAS[i]} · {v.texto}</span><span>{Math.round(v.pct * k)}%</span></div>
          <div style={{ height: 34, background: "#242C38", clipPath: "polygon(12px 0,100% 0,calc(100% - 12px) 100%,0 100%)" }}><div style={{ width: `${v.pct * k}%`, height: "100%", background: ok ? colors.accent : "#5B6675" }} /></div>
        </div>
      );
    })}
    <div style={{ ...mono, fontSize: 22, color: APAGADO, textAlign: "center" }}>{fonte}</div>
  </div>
);

/** gabarito de quiz com várias perguntas: uma linha por pergunta, com a resposta certa */
export const QuizGabarito: React.FC<{ t: number; linhas: { pergunta: string; resposta: string }[]; em?: number[]; passoMs?: number; largura?: number }> = ({ t, linhas, em, passoMs = 300, largura = 580 }) => (
  <div style={{ width: largura, display: "flex", flexDirection: "column", gap: 16 }}>
    {linhas.map((l, i) => {
      const ini = em?.[i] ?? i * passoMs, k = outCubic(prog(t, ini, ini + 300));
      return (
        <div key={i} style={{ display: "flex", alignItems: "center", gap: 18, padding: "10px 0 16px", borderBottom: "2px solid #2A3340", opacity: k, transform: `translateX(${(1 - k) * -60}px)` }}>
          <div style={{ ...titulo, width: 54, height: 54, flexShrink: 0, background: colors.accent, display: "flex", alignItems: "center", justifyContent: "center", clipPath: "polygon(12px 0,100% 0,100% calc(100% - 12px),calc(100% - 12px) 100%,0 100%,0 12px)" }}><Visto k={prog(t, ini + 160, ini + 400)} tam={36} /></div>
          <div><div style={{ fontFamily: fonts.body, fontWeight: 500, fontSize: 26, color: "#B9C0CA" }}>{l.pergunta}</div><div style={{ ...titulo, fontSize: 38, lineHeight: 1.1, color: colors.surface }}>{l.resposta}</div></div>
        </div>
      );
    })}
  </div>
);

/** convite para comentar: um balão de comentário em que as letras vão sendo digitadas e apagadas, e param em "?" */
export const QuizChamada: React.FC<{ t: number; texto?: string; letras?: string; passoMs?: number; largura?: number }> = ({ t, texto = "COMENTA A SUA LETRA", letras = "ABCD", passoMs = 330, largura = 580 }) => {
  const k = outBack(prog(t, 0, 340), 1.4), i = Math.floor(Math.max(0, t - 380) / passoMs), fila = letras + "?", l = t < 380 ? "" : fila[Math.min(i, fila.length - 1)], fresca = t - 380 - Math.min(i, fila.length - 1) * passoMs;
  return (
    <div style={{ width: largura, transform: `scale(${k})`, transformOrigin: "20% 100%" }}>
      <Chapa cor={colors.surface} aresta={colors.primary} corte={26} funda={10} style={{ height: 150 }}>
        <div style={{ height: "100%", display: "flex", alignItems: "center", gap: 22, padding: "0 28px" }}>
          <div style={{ width: 92, height: 92, borderRadius: 46, overflow: "hidden", background: colors.ink, flexShrink: 0 }}><Img src={staticFile("assets/characters/sprites/padrao/expr_curioso.png")} style={{ width: 92, height: 92, objectFit: "contain" }} /></div>
          <div style={{ flex: 1 }}>
            <div style={{ ...titulo, fontSize: Math.min(34, 680 / texto.length), color: colors.ink, whiteSpace: "nowrap" }}>{texto}</div>
            <div style={{ height: 52, display: "flex", alignItems: "center", ...titulo, fontSize: 50, color: "#D92F2F" }}><span style={{ display: "inline-block", transform: `scale(${1 + 0.35 * Math.exp(-Math.max(0, fresca) / 70)})` }}>{l}</span><span style={{ width: 4, height: 42, marginLeft: 6, background: colors.ink, opacity: Math.floor(t / 420) % 2 ? 0 : 1 }} /></div>
          </div>
        </div>
      </Chapa>
      <div style={{ width: 0, height: 0, marginLeft: 70, marginTop: -2, borderTop: `30px solid ${colors.primary}`, borderRight: "34px solid transparent" }} />
    </div>
  );
};

/* ---------- outros formatos de pergunta ---------- */

/** imagem misteriosa: a foto aparece aos poucos entre `iniMs` e `iniMs + durMs` e se completa em `revelaMs`. "blocos" (as chapas saem uma a uma), "zoom" (começa num detalhe em `foco` e abre) ou "desfoque". `sobra` = quanto continua escondido no fim do timer (0 a 1) */
export const QuizImagem: React.FC<{ t: number; figura: ReactNode; iniMs?: number; durMs?: number; revelaMs?: number; modo?: "blocos" | "zoom" | "desfoque" | "inteira"; foco?: [number, number]; largura?: number; altura?: number; colunas?: number; sobra?: number }> = ({ t, figura, iniMs = 0, durMs = 6000, revelaMs = Infinity, modo = "blocos", foco = [0.5, 0.5], largura = 580, altura = 560, colunas = 6, sobra = 0.35 }) => {
  const k = prog(t, iniMs, iniMs + durMs), abre = inOut(prog(t, revelaMs, revelaMs + 520)), entra = outBack(prog(t, 0, 340), 1.1), achou = t >= revelaMs;
  const linhas = Math.round((altura / largura) * colunas), n = colunas * linhas, w = largura / colunas, h = altura / linhas;
  // ordem sorteada, sempre a mesma; o bloco do foco é dos últimos a sair
  const nota = (i: number) => random(`img-${i}`) + (Math.floor(foco[0] * colunas) === i % colunas && Math.floor(foco[1] * linhas) === Math.floor(i / colunas) ? 2 : 0);
  const ordem = Array.from({ length: n }, (_, i) => i).sort((a, b) => nota(a) - nota(b)), saem = Math.round(n * (1 - sobra));
  const escala = modo === "zoom" ? mix(mix(9, 1 + sobra * 8, 1 - (1 - k) ** 1.6), 1, abre) : 1, borrao = modo === "desfoque" ? mix(mix(46, 46 * sobra, k), 0, abre) : 0;
  return (
    <div style={{ width: largura, height: altura, transform: `scale(${entra * (1 + pulso(t, revelaMs, 360) * 0.03)})` }}>
      <Chapa cor={colors.ink} aresta={achou ? colors.accent : colors.secondary} corte={34} funda={11} style={{ width: "100%", height: "100%" }}>
        <div style={{ position: "absolute", inset: borrao ? -30 : 0, transform: `scale(${escala})`, transformOrigin: `${foco[0] * 100}% ${foco[1] * 100}%`, filter: borrao ? `blur(${borrao}px)` : undefined }}>{figura}</div>
        {modo === "blocos" && ordem.map((i, vez) => {
          const sai = vez < saem ? iniMs + ((vez + 0.4) / saem) * durMs : revelaMs + (vez - saem) * 28, q = outCubic(prog(t, sai, sai + 300));
          return q < 1 && <div key={i} style={{ position: "absolute", left: (i % colunas) * w, top: Math.floor(i / colunas) * h, width: w + 1, height: h + 1, boxSizing: "border-box", background: (i % colunas + Math.floor(i / colunas)) % 2 ? "#1A2230" : "#212B3A", border: "1.5px solid #0D1117", transform: `translateY(${-q * 60}px) scale(${1 - q * 0.6}) rotate(${q * (random(`gi${i}`) - 0.5) * 90}deg)`, opacity: 1 - q, display: "flex", alignItems: "center", justifyContent: "center", ...titulo, fontSize: w * 0.42, color: "rgba(244,239,230,.14)" }}>?</div>;
        })}
      </Chapa>
    </div>
  );
};

/** "que ano foi?": quatro chapas com "?" sobre uma régua de anos (`de` a `ate`) que passeia no timer; de `suspenseMs` a `revelaMs` ela corre, freia e crava no `ano` */
export const QuizAno: React.FC<{ t: number; ano: number; de: number; ate: number; suspenseMs?: number; revelaMs?: number; largura?: number }> = ({ t, ano, de, ate, suspenseMs, revelaMs = Infinity, largura = 580 }) => {
  const ini = suspenseMs ?? revelaMs - 1400, meio = (de + ate) / 2, passeia = (u: number) => meio + Math.sin(u / 900) * (ate - de) * 0.3;
  const correndo = t >= ini && t < revelaMs, achou = t >= revelaMs;
  const valor = achou ? ano : correndo ? mix(passeia(ini), ano, 1 - (1 - prog(t, ini, revelaMs - 120)) ** 3) : passeia(t), px = 15;
  const digitos = String(correndo || achou ? Math.round(valor) : 0).padStart(4, "0"), bate = outBack(prog(t, revelaMs, revelaMs + 320), 4), lado = (largura - 48) / 4;
  return (
    <div style={{ width: largura }}>
      <div style={{ display: "flex", gap: 16, transform: `scale(${achou ? 1 + 0.05 * bate : 1})` }}>
        {[0, 1, 2, 3].map((i) => { const k = outBack(prog(t, i * 80, i * 80 + 320), 1.6); return (
          <div key={i} style={{ transform: `translateY(${(1 - k) * -90}px)`, opacity: prog(t, i * 80, i * 80 + 100) }}>
            <Chapa cor={achou ? colors.accent : correndo ? PAINEL : colors.surface} aresta={achou ? "#8A5606" : correndo ? colors.secondary : colors.primary} corte={24} funda={10} style={{ width: lado, height: lado * 1.35 }}>
              <div style={{ ...titulo, height: "100%", display: "flex", alignItems: "center", justifyContent: "center", fontSize: lado, lineHeight: 1, color: correndo ? colors.surface : colors.ink }}>{correndo || achou ? digitos[i] : "?"}</div>
            </Chapa>
          </div>); })}
      </div>
      <svg width={largura} height={120} style={{ marginTop: 40, opacity: prog(t, 350, 600), WebkitMaskImage: "linear-gradient(90deg,transparent,#000 18%,#000 82%,transparent)", maskImage: "linear-gradient(90deg,transparent,#000 18%,#000 82%,transparent)" }}>
        {Array.from({ length: Math.ceil(largura / px) + 12 }, (_, j) => { const a = Math.floor(valor) - Math.ceil(largura / px / 2) - 6 + j, x = largura / 2 + (a - valor) * px, dez = a % 10 === 0; return <g key={a}><line x1={x} x2={x} y1={0} y2={dez ? 46 : a % 5 ? 20 : 32} stroke={dez ? colors.surface : "#5B6675"} strokeWidth={dez ? 4 : 2.5} />{dez && <text x={x} y={82} textAnchor="middle" style={{ ...mono, fontSize: 27, fill: colors.surface }}>{a}</text>}</g>; })}
        <path d={`M${largura / 2 - 13} 0 H${largura / 2 + 13} L${largura / 2} 24 Z M${largura / 2 - 2} 20 H${largura / 2 + 2} V58 H${largura / 2 - 2} Z`} fill={achou ? colors.accent : colors.primary} />
      </svg>
    </div>
  );
};

/** "quem sou eu?" em pistas: cada pista entra em `em` valendo menos pontos que a anterior; em `revelaMs` a chapa do "?" vira a `resposta` */
export const QuizPistas: React.FC<{ t: number; pistas: string[]; resposta: string; em?: number[]; passoMs?: number; revelaMs?: number; largura?: number; altura?: number; pergunta?: string; valePontos?: boolean }> = ({ t, pistas, resposta, em, passoMs = 2500, revelaMs = Infinity, largura = 580, altura = 124, pergunta = "Quem sou eu?", valePontos = true }) => {
  const vira = prog(t, revelaMs, revelaMs + 420), achou = vira > 0.5, giro = achou ? (1 - vira) * -180 : vira * 180, texto = achou ? resposta : pergunta;
  const atual = pistas.reduce((s, _, i) => (t >= (em?.[i] ?? i * passoMs) ? i : s), -1);
  return (
    <div style={{ width: largura, display: "flex", flexDirection: "column", gap: 22 }}>
      {pistas.map((p, i) => {
        const ini = em?.[i] ?? i * passoMs, k = outBack(prog(t, ini, ini + 340), 1.2), viva = i === atual && t < revelaMs, pontos = valePontos ? pistas.length - i : i + 1;
        if (t < ini) return <div key={i} style={{ height: altura, boxSizing: "border-box", border: "2px dashed #3A4656", opacity: 0.7, ...mono, fontSize: 25, color: APAGADO, display: "flex", alignItems: "center", justifyContent: "center" }}>pista {i + 1}</div>;
        return (
          <div key={i} style={{ height: altura, transform: `translateX(${(1 - k) * -380}px)`, opacity: Math.min(1, k * 3) * (viva || t >= revelaMs ? 1 : 0.72) }}>
            <Chapa aresta={viva ? colors.secondary : "#39424F"} corte={24} style={{ width: "100%", height: "100%" }}>
              <div style={{ height: "100%", display: "flex", alignItems: "center" }}>
                <div style={{ ...titulo, height: "100%", width: 112, flexShrink: 0, background: viva ? colors.surface : "#9BA3AE", color: colors.ink, display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", clipPath: "polygon(0 0,100% 0,84% 100%,0 100%)" }}><span style={{ fontSize: 54, lineHeight: 0.95 }}>{pontos}</span><span style={{ ...mono, fontSize: 19 }}>{!valePontos ? "pista" : pontos > 1 ? "pontos" : "ponto"}</span></div>
                <div style={{ ...titulo, flex: 1, padding: "0 18px", fontSize: p.length > 44 ? 30 : 35, lineHeight: 1.12, color: colors.surface }}>{p}</div>
              </div>
            </Chapa>
          </div>
        );
      })}
      <div style={{ height: altura * 1.05, marginTop: 8, perspective: 900 }}>
        <div style={{ height: "100%", transform: `rotateX(${giro}deg) scale(${1 + pulso(t, revelaMs + 210, 420) * 0.07})` }}>
          <Chapa cor={achou ? colors.accent : colors.surface} aresta={achou ? "#8A5606" : colors.primary} corte={28} funda={10} style={{ width: "100%", height: "100%" }}>
            <div style={{ ...titulo, height: "100%", display: "flex", alignItems: "center", justifyContent: "center", fontSize: Math.min(62, 880 / texto.length), color: colors.ink, whiteSpace: "nowrap" }}>{texto}</div>
          </Chapa>
        </div>
      </div>
    </div>
  );
};

/** verdadeiro ou falso: duas chapas grandes; de `suspenseMs` a `revelaMs` a luz alterna entre elas e para na certa */
export const QuizVF: React.FC<{ t: number; verdade: boolean; suspenseMs?: number; revelaMs?: number; largura?: number; altura?: number; rotulos?: [string, string] }> = ({ t, verdade, suspenseMs, revelaMs = Infinity, largura = 580, altura = 300, rotulos = ["VERDADE", "FALSO"] }) => {
  const certa = verdade ? 0 : 1, luz = suspenseMs !== undefined && Number.isFinite(revelaMs) ? holofote(t, 2, certa, suspenseMs, revelaMs) : -1, w = (largura - 24) / 2;
  return (
    <div style={{ width: largura, display: "flex", gap: 24 }}>
      {rotulos.map((r, i) => {
        const k = outBack(prog(t, i * 130, i * 130 + 360), 1.3), venceu = i === certa && t >= revelaMs, morta = i !== certa ? outCubic(prog(t, revelaMs + 60, revelaMs + 380)) : 0, acesa = luz === i;
        const q = venceu ? outBack(prog(t, revelaMs, revelaMs + 320), 4) : 0, tinta = venceu ? colors.ink : colors.surface;
        return (
          <div key={i} style={{ width: w, height: altura, opacity: Math.min(1, k * 3) * mix(1, 0.32, morta) * (luz >= 0 && !acesa ? 0.62 : 1), transform: `translateX(${(1 - k) * (i ? 320 : -320)}px) scale(${(1 + q * 0.06) * (acesa ? 1.03 : 1) * mix(1, 0.95, morta)})`, zIndex: venceu ? 2 : 1 }}>
            <Chapa cor={venceu ? colors.accent : PAINEL} aresta={venceu ? "#8A5606" : acesa ? colors.accent : morta ? "#2A313B" : colors.secondary} corte={32} funda={11} style={{ width: "100%", height: "100%" }}>
              <div style={{ height: "100%", display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", gap: 14 }}>
                <svg width={130} height={130} viewBox="0 0 40 40">{(i ? ["M9 9 L31 31", "M31 9 L9 31"] : ["M7 21 L17 31 L34 10"]).map((d) => <path key={d} d={d} fill="none" stroke={tinta} strokeWidth={6} strokeLinecap="square" />)}</svg>
                <div style={{ ...titulo, fontSize: Math.min(46, 330 / r.length), color: tinta }}>{r}</div>
              </div>
            </Chapa>
          </div>
        );
      })}
    </div>
  );
};
