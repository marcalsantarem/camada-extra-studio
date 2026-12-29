/** Amostra das peças de quiz (motion13.tsx) que o episodes/exemplo-quiz não usa. */
import type { ReactNode } from "react";
import { AbsoluteFill } from "remotion";
import { Centro } from "../components/documental/motion";
import { FotoTeste } from "../components/documental/motion3";
import { FundoQuiz, QuizConfete, QuizGabarito, QuizOpcoes, QuizPergunta, QuizPlacar, QuizTimer, QuizTopo, QuizVotos } from "../components/documental/motion13";
import { duracao, Mostra, type Peca } from "./MotionVitrine3";

const palco = (t: number, x: ReactNode) => <AbsoluteFill><FundoQuiz t={t} /><Centro>{x}</Centro></AbsoluteFill>;
const em = (y: number, x: ReactNode) => <div style={{ position: "absolute", left: 70, top: y }}>{x}</div>;
const foto = (x: number, y: number) => <FotoTeste x={x} y={y} zoom={6} />;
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
export const VITRINE_QUIZ = duracao(pecas);
export const MotionVitrineQuiz: React.FC = () => <Mostra pecas={pecas} />;
