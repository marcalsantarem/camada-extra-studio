/**
 * Capa da série CAMADA QUIZ (9:16, 1080×1920). Não segue a receita de capa do canal (foto + personagem): é uma capa de série,
 * igual em todo episódio, em que só mudam o número e a frase. A ideia vem do logo: as duas placas se abrem e, na camada
 * escondida entre elas, está a pergunta. Uso: thumbnail.json com "serie": "quiz" e scripts/render_thumbnail.ts <slug>. Guia: docs/quiz.md.
 */
import type { CSSProperties, ReactNode } from "react";
import { AbsoluteFill } from "remotion";
import { z } from "zod";
import { colors, fonts } from "../theme/tokens";

export const QuizCapaProps = z.object({
  numero: z.number().int().min(1).nullable().optional(),
  frase: z.string().default("Você consegue acertar todas?"),
  estilo: z.enum(["logo", "pilha", "placas"]).default("logo"),
});
type Props = z.infer<typeof QuizCapaProps>;

const W = 1080, H = 1920, INCL = 30, SOMBRA = { primary: "#8E1D1D", surface: "#A79F90", secondary: "#0B5563", accent: "#8A5606" };
const forte: CSSProperties = { fontFamily: fonts.heading, fontWeight: 700, lineHeight: 0.86, whiteSpace: "nowrap" };
type P2 = [number, number];
const pts = (p: P2[]) => p.map((q) => q.join(",")).join(" ");

// ---- o logo oficial (assets/brand/logo-principal.jpg) em vetor; centro em (688, 810)
const VERMELHA: P2[] = [[91, 521], [892, 60], [892, 585], [358, 893], [358, 1270], [91, 1423]];
const VERMELHA_DOBRA: P2[] = [[581, 765], [581, 798], [389, 909], [389, 1112], [358, 1129], [358, 893]];
const VERMELHA_AMBAR: P2[] = [[640, 731], [892, 585], [892, 619], [674, 745]];
const BRANCA: P2[] = [[1017, 348], [1285, 195], [1285, 1097], [484, 1560], [484, 1035], [1017, 727]];
const BRANCA_CIANO: P2[] = [[1017, 490], [1017, 727], [795, 855], [795, 822], [987, 711], [987, 507]];
const BRANCA_AMBAR: P2[] = [[484, 1035], [484, 1001], [703, 875], [737, 889]];

const Volume: React.FC<{ p: P2[]; cor: string; lado: string; funda?: number }> = ({ p, cor, lado, funda = 46 }) => (
  <g>{Array.from({ length: funda / 2 }, (_, i) => <polygon key={i} points={pts(p)} fill={lado} transform={`translate(${(funda - i * 2) * 0.35} ${funda - i * 2})`} />)}<polygon points={pts(p)} fill={cor} /></g>
);
const Regua: React.FC<{ cor: string }> = ({ cor }) => (
  <g stroke={cor} strokeWidth={6} fill="none" transform="rotate(180 688 810)">
    <path d="M942 197 V682 L716 813 M942 277 H981" />
    {Array.from({ length: 6 }, (_, i) => <path key={i} d={`M942 ${393 + i * 17} H967`} />)}
    {Array.from({ length: 7 }, (_, i) => { const x = 784 + i * 15.5, y = 773 - i * 9, l = i % 6 ? 15 : 34; return <path key={i} d={`M${x} ${y} l${-l * 0.5} ${-l * 0.87}`} />; })}
  </g>
);

const Fundo: React.FC<{ centro?: number; luz?: string }> = ({ centro = 0.36, luz = "#22344A" }) => (
  <AbsoluteFill style={{ background: `radial-gradient(ellipse 90% 48% at 50% ${centro * 100}%, ${luz} 0%, #121923 52%, #090C11 100%)` }}>
    <svg width={W} height={H} style={{ position: "absolute" }}>
      {Array.from({ length: 34 }, (_, i) => <g key={i} stroke="#F4EFE6" strokeWidth={1.5} opacity={0.045}><path d={`M0 ${i * 90 - 60} L${W} ${i * 90 - 60 - W * 0.577}`} /><path d={`M0 ${i * 90 - 680} L${W} ${i * 90 - 680 + W * 0.577}`} /></g>)}
    </svg>
  </AbsoluteFill>
);
const Grao: React.FC = () => (
  <svg width={W} height={H} style={{ position: "absolute", mixBlendMode: "overlay", opacity: 0.22 }}><filter id="grao"><feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="2" seed="7" /><feColorMatrix type="saturate" values="0" /></filter><rect width={W} height={H} filter="url(#grao)" /></svg>
);

/** selo do número: paralelogramo do logo */
const Numero: React.FC<{ n: number; tam: number; cor?: string; tinta?: string; lado?: string; style?: CSSProperties }> = ({ n, tam, cor = colors.accent, tinta = colors.ink, lado = SOMBRA.accent, style }) => (
  <div style={{ position: "absolute", transform: `skewY(-${INCL}deg)`, ...style }}>
    <div style={{ ...forte, fontSize: tam, lineHeight: 1, padding: `${tam * 0.1}px ${tam * 0.24}px ${tam * 0.14}px`, background: cor, color: tinta, letterSpacing: -tam * 0.03, boxShadow: `${Array.from({ length: 12 }, (_, i) => `${(i + 1) * 0.5}px ${(i + 1) * 1.6}px 0 ${lado}`).join(",")}, 0 40px 50px rgba(0,0,0,.5)` }}>#{n}</div>
  </div>
);

const Assinatura: React.FC<{ frase: string; topo: number }> = ({ frase, topo }) => (
  <div style={{ ...forte, position: "absolute", left: 80, top: topo, lineHeight: 1.1, fontSize: Math.min(84, 1840 / frase.length), color: colors.surface, letterSpacing: -1 }}>{frase}</div>
);

/** CAMADA + QUIZ #n na mesma largura, com as cores do logo (branco + vermelho) */
const Nome: React.FC<{ topo: number; numero?: number | null }> = ({ topo, numero }) => (
  <div style={{ position: "absolute", left: 80, top: topo, width: 920 }}>
    <div style={{ ...forte, fontSize: 243, letterSpacing: -7, color: colors.surface, marginLeft: -10 }}>CAMADA</div>
    <div style={{ ...forte, fontSize: numero == null ? 360 : 316, letterSpacing: -6, color: colors.primary, marginLeft: numero == null ? 0 : -13, marginTop: 14, textAlign: numero == null ? "center" : undefined }}>QUIZ</div>
    {numero != null && <Numero n={numero} tam={numero > 9 ? 106 : 146} style={{ right: 0, top: numero > 9 ? 262 : 252 }} />}
  </div>
);

/** A: o logo aberto, com o "?" na camada do meio (na frente da placa vermelha e atrás da branca) */
const Logo: React.FC<Props> = ({ numero, frase }) => {
  const e = 0.66, camada = (dx: number, dy: number, x: ReactNode) => <svg width={W} height={H} style={{ position: "absolute", filter: "drop-shadow(0 26px 30px rgba(0,0,0,.5))" }}><g transform={`translate(${540 + dx} ${590 + dy}) scale(${e}) translate(-688 -810)`}>{x}</g></svg>;
  return (
    <AbsoluteFill>
      <Fundo centro={0.3} />
      {camada(-88, -40, <><Volume p={VERMELHA} cor={colors.primary} lado={SOMBRA.primary} /><polygon points={pts(VERMELHA_DOBRA)} fill="#B83232" /></>)}
      {camada(0, 0, <Regua cor={colors.accent} />)}
      <div style={{ position: "absolute", left: 0, width: W, top: 195, height: 800, display: "flex", alignItems: "center", justifyContent: "center", transform: `skewY(-${INCL}deg)` }}>
        <div style={{ ...forte, fontSize: 900, lineHeight: 0.8, color: colors.accent, textShadow: `${Array.from({ length: 18 }, (_, i) => `${(i + 1) * 0.7}px ${(i + 1) * 1.9}px 0 ${SOMBRA.accent}`).join(",")}, 0 0 120px rgba(245,158,11,.55)` }}>?</div>
      </div>
      {camada(88, 40, <><Volume p={BRANCA} cor={colors.surface} lado={SOMBRA.surface} /><polygon points={pts(BRANCA_CIANO)} fill={colors.secondary} /><polygon points={pts(BRANCA_AMBAR)} fill={colors.accent} /></>)}
      <Nome topo={1150} numero={numero} />
      <Assinatura frase={frase} topo={1705} />
      <Grao />
    </AbsoluteFill>
  );
};

/** B: pilha isométrica de quatro camadas; a de cima guarda a pergunta */
const Pilha: React.FC<Props> = ({ numero, frase }) => {
  const L = 400, A = L * 0.577, esp = 62;
  const laje = (y: number, cor: string, esq: string, dir: string, x?: ReactNode) => (
    <g transform={`translate(540 ${y})`}>
      <ellipse cx={0} cy={A + esp + 40} rx={L * 0.8} ry={70} fill="#000" opacity={0.35} style={{ filter: "blur(24px)" }} />
      <polygon points={pts([[-L, 0], [0, A], [0, A + esp], [-L, esp]])} fill={esq} /><polygon points={pts([[L, 0], [0, A], [0, A + esp], [L, esp]])} fill={dir} />
      <polygon points={pts([[0, -A], [L, 0], [0, A], [-L, 0]])} fill={cor} />{x}
    </g>
  );
  return (
    <AbsoluteFill>
      <Fundo centro={0.3} />
      <svg width={W} height={H} style={{ position: "absolute" }}>
        {laje(800, colors.primary, "#A82A2A", "#7C1919")}
        {laje(660, colors.surface, "#CFC8BA", "#A79F90")}
        {laje(520, colors.secondary, "#07829A", "#0B5563")}
        {laje(380, colors.accent, "#BD7806", "#8A5606", <g transform="matrix(.866 .5 -.866 .5 0 0)"><text x={0} y={132} textAnchor="middle" fontFamily={fonts.heading} fontWeight={700} fontSize={380} fill={colors.ink}>?</text></g>)}
      </svg>
      <Nome topo={1150} numero={numero} />
      <Assinatura frase={frase} topo={1705} />
      <Grao />
    </AbsoluteFill>
  );
};

/** C: as placas do logo tomam o quadro inteiro e o nome é escrito nelas, na mesma inclinação */
const Placas: React.FC<Props> = ({ numero, frase }) => {
  const metade = frase.length / 2, meio = [...frase].reduce((m, c, i) => (c === " " && Math.abs(i - metade) < Math.abs(m - metade) ? i : m), 0); // quebra a frase no espaço mais central
  const s = 0.57735, linha = (y: number) => (x: number): P2 => [x, y - (x - 540) * s], a = linha(850), b = linha(1010);
  const cima: P2[] = [[-20, -20], [W + 20, -20], a(W + 20), a(250), [250, a(250)[1] + 420], [-20, a(250)[1] + 420 + 270 * s]];
  const baixo: P2[] = [b(350), b(830), [830, b(830)[1] - 190], [W + 20, b(830)[1] - 190 - 270 * s], [W + 20, H + 20], [350, H + 20]];
  const escrito = (texto: string, tam: number, cor: string, x: number, y: number, espaco: number) => <div style={{ ...forte, position: "absolute", left: x, top: y, fontSize: tam, color: cor, letterSpacing: espaco, transform: `skewY(-${INCL}deg)`, transformOrigin: "0 0" }}>{texto}</div>;
  return (
    <AbsoluteFill>
      <Fundo centro={0.5} />
      <svg width={W} height={H} style={{ position: "absolute" }}>
        <g style={{ filter: "drop-shadow(0 30px 30px rgba(0,0,0,.5))" }}><Volume p={cima} cor={colors.primary} lado={SOMBRA.primary} funda={40} /></g>
        <g style={{ filter: "drop-shadow(0 -14px 30px rgba(0,0,0,.5))" }}><polygon points={pts(baixo)} fill={colors.surface} /></g>
        <polygon points={pts([b(350), b(600), [570, b(570)[1] - 30], [350, b(350)[1] - 30]])} fill={colors.accent} />
      </svg>
      {escrito("CAMADA", 232, colors.surface, 70, 735, -7)}
      {escrito("QUIZ", 306, colors.ink, 385, 1185, -8)}
      {escrito(frase.slice(0, meio), 74, colors.ink, 400, 1600, -1)}
      {escrito(frase.slice(meio + 1), 74, "#D92F2F", 400, 1690, -1)}
      {numero != null && <Numero n={numero} tam={numero > 9 ? 130 : 170} style={{ left: 60, top: 1500 }} />}
      <Grao />
    </AbsoluteFill>
  );
};

export const QuizCapa: React.FC<Props> = (p) => (p.estilo === "logo" ? <Logo {...p} /> : p.estilo === "pilha" ? <Pilha {...p} /> : <Placas {...p} />);
