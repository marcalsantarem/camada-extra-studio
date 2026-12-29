/** Amostra das peças de quiz (motion13.tsx) que o episodes/exemplo-quiz não usa. */
import type { ReactNode } from "react";
import { AbsoluteFill } from "remotion";
import { Centro } from "../components/documental/motion";
import { FotoTeste } from "../components/documental/motion3";
import { FundoQuiz, QuizAno, QuizConfete, QuizImagem, QuizPistas, QuizVF, QuizGabarito, QuizOpcoes, QuizPergunta, QuizPlacar, QuizTimer, QuizTopo, QuizVotos } from "../components/documental/motion13";
import { duracao, Mostra, type Peca } from "./MotionVitrine3";

const palco = (t: number, x: ReactNode) => <AbsoluteFill><FundoQuiz t={t} /><Centro>{x}</Centro></AbsoluteFill>;
const em = (y: number, x: ReactNode) => <div style={{ position: "absolute", left: 70, top: y }}>{x}</div>;
const foto = (x: number, y: number) => <FotoTeste x={x} y={y} zoom={6} />;
/** formato completo: fundo, selo, pergunta, timer em barra e a peça */
const rodada = (t: number, pergunta: string, destaque: string[], fim: number, revela: number, x: ReactNode, y = 500) => (
  <AbsoluteFill>
    <FundoQuiz t={t} tensao={[800, fim]} acertoMs={revela} />
    {em(140, <QuizTopo t={t} nivel="MÉDIO" />)}
    {em(195, <QuizPergunta t={t} texto={pergunta} destaque={destaque} altura={180} />)}
    {em(412, <QuizTimer t={t} segundos={(fim - 800) / 1000} iniMs={800} formato="barra" tamanho={580} />)}
    {em(y, x)}
    <QuizConfete t={t - revela} y={0.6} />
  </AbsoluteFill>
);
const formatos: Peca[] = [
  { nome: "QuizAno", ms: 7600, ver: (t) => rodada(t, "Em que ano o homem pisou na Lua?", ["ano"], 4800, 6300, <QuizAno t={t} ano={1969} de={1940} ate={2000} suspenseMs={4900} revelaMs={6300} />, 560) },
  { nome: 'QuizImagem "blocos"', ms: 7000, ver: (t) => rodada(t, "Que continente é este?", ["continente"], 4800, 5400, <QuizImagem t={t} figura={<FotoTeste x={56} y={45} zoom={2.6} />} iniMs={800} durMs={4000} revelaMs={5400} altura={540} />) },
  { nome: 'QuizImagem "zoom"', ms: 5200, ver: (t) => rodada(t, "E este continente aqui?", ["continente"], 3800, 4200, <QuizImagem t={t} modo="zoom" foco={[0.34, 0.48]} figura={<FotoTeste x={10} y={62} zoom={2.6} />} iniMs={800} durMs={3000} revelaMs={4200} altura={540} />) },
  { nome: "QuizPistas", ms: 7600, ver: (t) => <AbsoluteFill><FundoQuiz t={t} acertoMs={6200} />{em(140, <QuizTopo t={t} nivel="FÁCIL" />)}{em(215, <QuizPistas t={t} em={[300, 2100, 3900]} revelaMs={6200} pistas={["Nasci em Minas Gerais", "Contornei a Torre Eiffel num dirigível", "Voei com o 14-Bis em 1906"]} resposta="Santos Dumont" />)}<QuizConfete t={t - 6200} y={0.6} /></AbsoluteFill> },
  { nome: "QuizVF", ms: 6200, ver: (t) => rodada(t, "Dá para ver a Muralha da China da Lua, a olho nu?", ["Muralha"], 3800, 5000, <QuizVF t={t} verdade={false} suspenseMs={3900} revelaMs={5000} rotulos={["DÁ", "NÃO DÁ"]} />, 560) },
];
const pecas: Peca[] = [
  { nome: "QuizOpcoes grade + QuizTimer barra + dica", ms: 6800, ver: (t) => (
    <AbsoluteFill>
      <FundoQuiz t={t} tensao={[1000, 5000]} acertoMs={6000} />
      {em(140, <QuizTopo t={t} atual={3} total={5} nivel="DIFÍCIL" />)}
      {em(195, <QuizPergunta t={t} texto="Qual destes lugares é o Egito?" destaque={["Egito"]} altura={180} />)}
      {em(420, <QuizTimer t={t} segundos={4} iniMs={1000} formato="barra" tamanho={580} />)}
      {em(520, <QuizOpcoes t={t} formato="grade" certa={1} suspenseMs={5000} revelaMs={6000} apagaMs={[{ opcao: 2, emMs: 3000 }]} opcoes={[{ texto: "Lugar 1", figura: foto(30, 30) }, { texto: "Lugar 2", figura: foto(56, 33) }, { texto: "Lugar 3", figura: foto(75, 40) }, { texto: "Lugar 4", figura: foto(48, 24) }]} />)}
      <QuizConfete t={t - 6000} y={0.6} />
    </AbsoluteFill>
  ) },
  { nome: "QuizTimer camadas", ms: 5800, ver: (t) => palco(t, <QuizTimer t={t} segundos={5} formato="camadas" tamanho={300} />) },
  { nome: "QuizPlacar", ms: 4200, ver: (t) => palco(t, <QuizPlacar t={t} total={5} faixas={[{ de: 0, ate: 1, titulo: "Turista" }, { de: 2, ate: 3, titulo: "Curioso" }, { de: 4, ate: 4, titulo: "Pesquisador" }, { de: 5, ate: 5, titulo: "Camada extra" }]} />) },
  { nome: "QuizGabarito", ms: 3400, ver: (t) => palco(t, <QuizGabarito t={t} linhas={[{ pergunta: "Pergunta 1", resposta: "Resposta certa" }, { pergunta: "Pergunta 2", resposta: "Outra resposta" }, { pergunta: "Pergunta 3", resposta: "Mais uma" }]} />) },
  { nome: "QuizVotos (números de exemplo)", ms: 3200, ver: (t) => palco(t, <QuizVotos t={t} certa={1} fonte="exemplo: use a enquete do canal" votos={[{ texto: "Opção", pct: 18 }, { texto: "Certa", pct: 46 }, { texto: "Opção", pct: 25 }, { texto: "Opção", pct: 11 }]} />) },
];
export const VITRINE_QUIZ_FORMATOS = duracao(formatos);
export const MotionVitrineQuizFormatos: React.FC = () => <Mostra pecas={formatos} />;
export const VITRINE_QUIZ = duracao(pecas);
export const MotionVitrineQuiz: React.FC = () => <Mostra pecas={pecas} />;
