/**
 * Biblioteca de motion graphics ligada ao storyboard: nome da peça → componente, e JSON → parâmetros.
 * Peça nova: ponha em TELA_CHEIA ou SOLTAS e rode `npm run schema` (refaz motion.catalogo.json e docs/motion-catalogo.md).
 */
import { type ComponentType, Fragment, type ReactNode } from "react";
import { AbsoluteFill, Img, staticFile, useVideoConfig } from "remotion";
import type { DocumentalSpec, PecaSpec, SceneOf } from "../../schema/documental.types";
import { mix, span } from "../../lib/globo";
import { colors, fonts } from "../../theme/tokens";
import { Credito } from "./fotos";
import * as m1 from "./motion";
import * as m2 from "./motion2";
import * as m3 from "./motion3";
import * as m4 from "./motion4";
import * as m5 from "./motion5";
import * as m6 from "./motion6";
import * as m7 from "./motion7";
import * as m8 from "./motion8";
import * as m9 from "./motion9";
import * as m10 from "./motion10";
import * as m11 from "./motion11";
import * as m12 from "./motion12";
import * as m13 from "./motion13";
import { useMs } from "./palco";

/** ocupam o quadro inteiro */
export const TELA_CHEIA = {
  GraficoPapel: m1.GraficoPapel, GraficoMercado: m1.GraficoMercado, Seta: m1.Seta,
  Cometa: m2.Cometa, Velocidade: m2.Velocidade, Ondas: m2.Ondas, Planetas: m2.Planetas, Equacoes: m2.Equacoes,
  Jornal: m3.Jornal, Trecho: m3.Trecho, Investigacao: m3.Investigacao, Dossie: m3.Dossie, FotoViva: m3.FotoViva, ContagemFilme: m3.ContagemFilme, LinhaDoTempo: m3.LinhaDoTempo, ArcoDoTempo: m3.ArcoDoTempo, AnoGigante: m3.AnoGigante, Mapa: m3.Mapa,
  AntesDepois: m4.AntesDepois, CompararTamanho: m4.CompararTamanho, Lupa: m4.Lupa, Profundidade: m4.Profundidade, SistemaSolar: m4.SistemaSolar, FundoLosangos: m4.FundoLosangos,
  Brasas: m5.Brasas, Nevoa: m5.Nevoa, TituloTrailer: m5.TituloTrailer, TituloAreia: m5.TituloAreia, Lanterna: m5.Lanterna, Suspeitos: m5.Suspeitos, MapaTesouro: m5.MapaTesouro, Vertigem: m5.Vertigem, VazaLuz: m5.VazaLuz, Tarjas: m5.Tarjas, MuroTexto: m5.MuroTexto, TituloRetro: m5.TituloRetro, Falha: m5.Falha, Fita: m5.Fita, Tubo: m5.Tubo, Visor: m5.Visor, FaseCorrida: m5.FaseCorrida, MenuJogo: m5.MenuJogo, Duelo: m5.Duelo,
  ChuvaCodigo: m6.ChuvaCodigo, CascataErros: m6.CascataErros, Placa: m6.Placa, Servidores: m6.Servidores, RelevoPontos: m6.RelevoPontos, BuracoNegro: m6.BuracoNegro, Tunel: m6.Tunel, Neuronios: m6.Neuronios,
  Navios: m7.Navios, Chuva: m7.Chuva, Farol: m7.Farol, Fosforo: m7.Fosforo, Porta: m7.Porta, Invasao: m7.Invasao,
  Plantao: m10.Plantao, Manchete: m10.Manchete, Alvo: m10.Alvo, Citacao: m10.Citacao, Versoes: m10.Versoes,
  Gaveta: m11.Gaveta,
  EscureceFoco: m12.EscureceFoco, FluxoTraco: m12.FluxoTraco, AmassarLixeira: m12.AmassarLixeira, JanelaRasgada: m12.JanelaRasgada, Descasca: m12.Descasca,
  FundoQuiz: m13.FundoQuiz, QuizConfete: m13.QuizConfete, QuizAbertura: m13.QuizAbertura, QuizResposta: m13.QuizResposta,
};
/** têm tamanho próprio; ficam centradas em x, y */
export const SOLTAS = {
  Espera: m1.Espera, Relogio: m1.Relogio, Calendario: m1.Calendario, CartaoData: m1.CartaoData, Contador: m1.Contador, AnelConfirma: m1.AnelConfirma, Chave: m1.Chave, Estouro: m1.Estouro, Celular: m1.Celular, Carrossel: m1.Carrossel,
  GloboDigital: m2.GloboDigital, Radar: m2.Radar, Batimento: m2.Batimento, Olho: m2.Olho, Contagem: m2.Contagem, Rolagem: m2.Rolagem, CartoesNumero: m2.CartoesNumero, AnelBrilho: m2.AnelBrilho, BordaViva: m2.BordaViva, CaboDeLuz: m2.CaboDeLuz, Etapas: m2.Etapas, ListaRiscada: m2.ListaRiscada, Baloes: m2.Baloes, BotaoEnvio: m2.BotaoEnvio, Pilula: m2.Pilula, Faixa: m2.Faixa, Espectro: m2.Espectro,
  Rabisco: m3.Rabisco, Carimbo: m3.Carimbo, FotoImpressa: m3.FotoImpressa, Passos: m3.Passos, Ampulheta: m3.Ampulheta,
  Balanca: m4.Balanca, Gente: m4.Gente, VistaExplodida: m4.VistaExplodida, Arvore: m4.Arvore, TocarPausar: m4.TocarPausar, Capsulas: m4.Capsulas, Busca: m4.Busca, Fios: m4.Fios,
  Tambor: m5.Tambor, Pixel: m5.Pixel, Heroi: m5.Heroi, Conquista: m5.Conquista, FaseConcluida: m5.FaseConcluida, FalaRPG: m5.FalaRPG, Recordes: m5.Recordes, Carregando: m5.Carregando,
  Janela: m6.Janela, Editor: m6.Editor, Terminal: m6.Terminal, Decifra: m6.Decifra, Fluxo: m6.Fluxo, RamosGit: m6.RamosGit, RedeNeural: m6.RedeNeural, ConversaIA: m6.ConversaIA, ProximaPalavra: m6.ProximaPalavra, Robozinho: m6.Robozinho, AnelHud: m6.AnelHud, Barras3D: m6.Barras3D, DNA: m6.DNA,
  Xicara: m7.Xicara, Palacio: m7.Palacio, Coroa: m7.Coroa, CapaChuva: m7.CapaChuva, Provavel: m7.Provavel,
  Engrenagens: m8.Engrenagens, PinoLua: m8.PinoLua, MostradorCeu: m8.MostradorCeu, EspiralMeses: m8.EspiralMeses, MostradorSetores: m8.MostradorSetores,
  Enigma: m9.Enigma, CaminhoEnigma: m9.CaminhoEnigma, ArrastaPalavra: m9.ArrastaPalavra, Eliminacao: m9.Eliminacao,
  FichaFatos: m10.FichaFatos, NumeroNoticia: m10.NumeroNoticia,
  Cheque: m11.Cheque,
  RotuloFio: m12.RotuloFio, Proibido: m12.Proibido,
  QuizTorcida: m13.QuizTorcida, QuizTopo: m13.QuizTopo, QuizPergunta: m13.QuizPergunta, QuizOpcoes: m13.QuizOpcoes, QuizTimer: m13.QuizTimer, QuizPerfil: m13.QuizPerfil, QuizPlacar: m13.QuizPlacar, QuizVotos: m13.QuizVotos, QuizGabarito: m13.QuizGabarito, QuizChamada: m13.QuizChamada, QuizImagem: m13.QuizImagem, QuizAno: m13.QuizAno, QuizPistas: m13.QuizPistas, QuizVF: m13.QuizVF,
};
const TODAS = { ...TELA_CHEIA, ...SOLTAS } as unknown as Record<string, ComponentType<Record<string, unknown>>>;

type Camada = PecaSpec & { fromMs?: number; untilMs?: number };
type Chave = { atMs: number; valor: number | [number, number] };
/** valor que muda no tempo: vira a função (t) => número | [x, y] que a peça espera */
const caminho = (chaves: Chave[]) => (t: number) => {
  const { a, b, t: k } = span(chaves, t);
  return Array.isArray(a.valor) && Array.isArray(b.valor) ? [mix(a.valor[0], b.valor[0], k), mix(a.valor[1], b.valor[1], k)] : mix(a.valor as number, b.valor as number, k);
};

/** troca os objetos com "$" por conteúdo de verdade; o resto passa igual */
function monta(v: unknown, t: number): unknown {
  if (Array.isArray(v)) return v.map((x) => monta(x, t));
  if (!v || typeof v !== "object") return v;
  const o = v as Record<string, any>;
  switch (o.$) {
    case undefined: return Object.fromEntries(Object.entries(o).map(([k, x]) => [k, monta(x, t)]));
    case "caminho": return caminho(o.chaves);
    case "valor": return caminho(o.chaves)(t);
    case "foto": return <Img src={staticFile(o.src)} style={{ position: "absolute", inset: 0, width: "100%", height: "100%", objectFit: "cover", objectPosition: `${(o.x ?? 0.5) * 100}% ${(o.y ?? 0.5) * 100}%`, transform: `scale(${o.zoom ?? 1})`, transformOrigin: `${(o.x ?? 0.5) * 100}% ${(o.y ?? 0.5) * 100}%` }} />;
    case "boneco": return <Img src={staticFile(`assets/characters/sprites/${o.variant ?? "padrao"}/${o.pose ?? "parado"}.png`)} style={{ display: "block", height: o.altura ?? 400, transform: o.flip ? "scaleX(-1)" : undefined }} />;
    case "texto": return <span style={{ fontFamily: fonts.heading, fontWeight: 700, fontSize: o.corpo ?? 48, color: o.cor ?? colors.surface, whiteSpace: "pre", textAlign: "center" }}>{o.texto}</span>;
    case "cor": return <AbsoluteFill style={{ background: o.cor }} />;
    case "camadas": return <Camadas itens={o.itens} t={t} />;
    default: throw new Error(`"$": "${o.$}" não existe (use foto, boneco, texto, cor, camadas, caminho ou valor)`);
  }
}

const Uma: React.FC<{ c: Camada; t: number; idx?: number }> = ({ c, t, idx = 1 }) => {
  const { width: w, height: h } = useVideoConfig(), P = TODAS[c.piece], x = c.x ?? 0.5, y = c.y ?? 0.5, s = c.scale ?? 1;
  const tela = c.piece in TELA_CHEIA;
  const crua = <P {...(monta(c.props ?? {}, t) as Record<string, unknown>)} t={t} />;
  const semente = idx * 17 + c.piece.length * 13 + Math.round(x * 100 + y * 100);
  const peca = c.boil ? <m12.ComBoil t={t} preset={c.boil} semente={semente} telaCheia={tela}>{crua}</m12.ComBoil> : crua;
  if (tela) return <AbsoluteFill style={x !== 0.5 || y !== 0.5 || s !== 1 ? { transform: `translate(${(x - 0.5) * w}px,${(y - 0.5) * h}px) scale(${s})` } : undefined}>{peca}</AbsoluteFill>;
  return <div style={{ position: "absolute", left: x * w, top: y * h, width: "max-content", transform: `translate(-50%,-50%) scale(${s})` }}>{peca}</div>;
};
const Camadas: React.FC<{ itens: Camada[]; t: number }> = ({ itens, t }) => <>{itens.map((c, i) => (t >= (c.fromMs ?? 0) && t < (c.untilMs ?? Infinity) ? <Uma key={i} c={c} t={t - (c.fromMs ?? 0)} idx={i + 1} /> : <Fragment key={i} />))}</>;

/** créditos de todas as fotos usadas dentro das peças */
export const creditosDe = (v: unknown): React.ComponentProps<typeof Credito>["c"][] => {
  if (!v || typeof v !== "object") return [];
  const o = v as Record<string, any>;
  return o.$ === "foto" ? (o.credit ? [o.credit] : []) : Object.values(o).flatMap(creditosDe);
};

const FUNDOS: Record<SceneOf<"motion">["background"], (t: number) => ReactNode> = {
  escuro: () => <m1.FundoEscuro />, papel: () => <m3.FundoPapel />, losangos: (t) => <m4.FundoLosangos t={t} />, nenhum: () => null,
};
export const MotionScene: React.FC<{ s: SceneOf<"motion"> }> = ({ s }) => {
  const t = Math.max(0, useMs() - s.startMs), credito = creditosDe(s.layers)[0];
  return <AbsoluteFill style={{ background: "#05070B", overflow: "hidden" }}>{FUNDOS[s.background](t)}<Camadas itens={s.layers} t={t} />{credito && <Credito c={credito} />}</AbsoluteFill>;
};
/** peças por cima de foto, globo ou maquete */
export const Sobrepostas: React.FC<{ itens: DocumentalSpec["overlays"] }> = ({ itens }) => {
  const ms = useMs();
  return <>{itens.map((o, i) => ms >= o.startMs && ms < o.endMs && <AbsoluteFill key={i} style={{ opacity: Math.min(1, (o.endMs - ms) / 220) }}><Uma c={o} t={ms - o.startMs} idx={i + 101} /></AbsoluteFill>)}</>;
};
