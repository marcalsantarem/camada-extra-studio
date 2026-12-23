/** Amostra da quarta leva de motion graphics (motion5.tsx e motion6.tsx). */
import { AbsoluteFill, Img, staticFile } from "remotion";
import { Centro } from "../components/documental/motion";
import { FotoTeste, Mapa } from "../components/documental/motion3";
import { Brasas, Carregando, Conquista, Duelo, FalaRPG, Falha, FaseConcluida, FaseCorrida, Fita, Lanterna, MapaTesouro, MenuJogo, MuroTexto, Nevoa, Passagem, Recordes, Suspeitos, Tambor, Tarjas, TituloAreia, TituloRetro, TituloTrailer, Tubo, VazaLuz, Vertigem, Visor } from "../components/documental/motion5";
import { AnelHud, Barras3D, BuracoNegro, CascataErros, ChuvaCodigo, ConversaIA, Decifra, DNA, Editor, Fluxo, Neuronios, Placa, ProximaPalavra, RamosGit, RedeNeural, RelevoPontos, Robozinho, Servidores, Terminal, Tunel } from "../components/documental/motion6";
import { colors } from "../theme/tokens";
import { duracao, Mostra, noEscuro, type Peca, Titulo } from "./MotionVitrine3";

const boneco = (v: string, pose: string, alt: number) => <Img src={staticFile(`assets/characters/sprites/${v}/${pose}.png`)} style={{ height: alt, display: "block" }} />;
const cena = (fundo: string, texto: string) => <AbsoluteFill style={{ background: fundo }}><Centro><Titulo corpo={150}>{texto}</Titulo></Centro></AbsoluteFill>;
const c1 = <AbsoluteFill><FotoTeste x={56} y={33} zoom={6} /><Centro><Titulo corpo={150}>CENA 1</Titulo></Centro></AbsoluteFill>, c2 = cena("linear-gradient(130deg,#8E1D1D,#1B0A10)", "CENA 2");
const passagem = (tipo: React.ComponentProps<typeof Passagem>["tipo"], durMs = 700): Peca => ({ nome: `Passagem "${tipo}"`, ms: 1500, ver: (t) => <Passagem t={t - 400} tipo={tipo} durMs={durMs} de={c1} para={c2} /> });
const CODIGO = `// quantos mundos cabem num jogo?\nfunction criarMundo(semente) {\n  const relevo = ruido(semente);\n  for (let x = 0; x < 512; x++) {\n    if (relevo[x] > 0.6) montanha(x);\n    else agua(x);\n  }\n  return "mundo novo";\n}`;
const pecas: Peca[] = [
  { nome: "TituloTrailer + Nevoa + Brasas + Tarjas", ms: 3600, ver: (t) => <Nevoa t={t}><Brasas t={t} /><TituloTrailer t={t - 300} texto="O ENIGMA" sub="UMA HISTÓRIA REAL" saiMs={2700} /><Tarjas t={t} /></Nevoa> },
  { nome: "TituloAreia", ms: 3800, ver: (t) => <AbsoluteFill style={{ background: "radial-gradient(ellipse,#3A2A17,#120C06)" }}><TituloAreia t={t} texto="DESERTO" saiMs={2500} /></AbsoluteFill> },
  { nome: "Lanterna", ms: 3000, ver: (t) => <Lanterna t={t} onde={(u) => [640 + Math.sin(u / 700) * 330, 350 + Math.sin(u / 450) * 90]}><Mapa t={2500} camera={[{ atMs: 0, lon: 31, lat: 27, graus: 34 }]} /></Lanterna> },
  { nome: "Suspeitos", ms: 3200, ver: (t) => <Suspeitos t={t} alvo={3} texto="UM DELES MENTIU" /> },
  { nome: "MapaTesouro", ms: 3800, ver: (t) => <MapaTesouro t={t} /> },
  { nome: "Mapa: ataques", ms: 3200, ver: (t) => <Mapa t={t} camera={[{ atMs: 0, lon: 14, lat: 47, graus: 62 }, { atMs: 1200, lon: 9, lat: 47, graus: 46 }]} territorios={[{ paises: ["Switzerland"], origem: [8.2, 46.8], emMs: 200 }]} ataques={[{ de: [10, 54], ate: [8.6, 48.2], emMs: 900 }, { de: [-1, 48], ate: [6, 47], emMs: 1200 }, { de: [12, 41], ate: [8.8, 45.6], emMs: 1500 }, { de: [20, 48.5], ate: [10.6, 47.2], emMs: 1800 }]} /> },
  { nome: "Vertigem", ms: 3000, ver: (t) => <Vertigem t={t} fundo={<FotoTeste x={52} y={35} zoom={5} />} frente={<AbsoluteFill style={{ alignItems: "center", justifyContent: "flex-end" }}>{boneco("explorador", "parado", 560)}</AbsoluteFill>} /> },
  { nome: "Visor vigilância", ms: 3200, ver: (t) => <Visor t={t} modo="vigilancia" hora="03:14 — CORREDOR B" caixas={[{ x: 0.41, y: 0.2, w: 0.19, h: 0.7, rotulo: "PESSOA 97%", emMs: 900 }, { x: 0.66, y: 0.52, w: 0.13, h: 0.3, rotulo: "OBJETO ?", emMs: 1500, cor: "#FF5A5A" }]}><FotoTeste x={56} y={33} zoom={9} /><AbsoluteFill style={{ alignItems: "center", justifyContent: "flex-end" }}>{boneco("detetive", "andando", 520)}</AbsoluteFill></Visor> },
  { nome: "Fita", ms: 2600, ver: (t) => <Fita t={t} canto="CH 03">{c1}</Fita> },
  { nome: "VazaLuz", ms: 2000, ver: (t) => <><FotoTeste x={56} y={33} zoom={6} /><VazaLuz t={t} /></> },
  { nome: "Falha", ms: 1600, ver: (t) => <Falha t={t} forca={0.7 * Math.max(0, Math.sin(t / 260))}>{c2}</Falha> },
  passagem("chicote"), passagem("zoom"), passagem("giro"), passagem("falha"), passagem("tinta", 1000), passagem("blocos", 800),
  { nome: "Tambor", ms: 3000, ver: (t) => noEscuro(<Tambor t={t} palavras={["ideia", "teste", "erro", "outro erro", "sorte", "descoberta"]} />) },
  { nome: "MuroTexto", ms: 2200, ver: (t) => <MuroTexto t={t} texto="IMPOSSÍVEL" /> },
  { nome: "TituloRetro no Tubo", ms: 3800, ver: (t) => <Tubo t={t} desligaMs={3300}><TituloRetro t={t} texto="ANOS 80" sub="APERTE START" /></Tubo> },
  { nome: "FaseCorrida", ms: 5200, ver: (t) => <FaseCorrida t={t} /> },
  { nome: "Conquista", ms: 3000, ver: (t) => noEscuro(<Conquista t={t} titulo="CONQUISTA" pontos="50 pts" texto="Leu até o fim" saiMs={2300} />) },
  { nome: "FaseConcluida", ms: 3000, ver: (t) => noEscuro(<FaseConcluida t={t} pontos={24000} />) },
  { nome: "MenuJogo", ms: 2800, ver: (t) => <><FotoTeste x={48} y={24} zoom={7} /><AbsoluteFill style={{ background: "rgba(8,10,16,.72)" }} /><MenuJogo t={t} opcoes={["CONTINUAR", "NOVO JOGO", "OPÇÕES", "SAIR"]} escolha={1} /></> },
  { nome: "FalaRPG", ms: 3200, ver: (t) => <AbsoluteFill style={{ background: "#24406B", alignItems: "center", justifyContent: "flex-end", paddingBottom: 90 }}><FalaRPG t={t} nome="VELHO PIRATA" texto="Quem procura esse mapa nunca voltou para contar…" retrato={<div style={{ position: "absolute", left: -22, top: 4 }}>{boneco("pirata", "parado", 270)}</div>} /></AbsoluteFill> },
  { nome: "Duelo", ms: 3600, ver: (t) => <Duelo t={t} a={{ nome: "ROMA", arte: boneco("soldado_romano", "parado", 500) }} b={{ nome: "PIRATAS", arte: boneco("pirata", "parado", 500) }} golpes={[{ emMs: 1500, em: "b", dano: 0.45 }, { emMs: 2200, em: "a", dano: 0.3 }, { emMs: 2800, em: "b", dano: 0.4 }]} /> },
  { nome: "Recordes", ms: 3200, ver: (t) => noEscuro(<Recordes t={t} linhas={[{ nome: "LIA", pontos: 98200 }, { nome: "BETO", pontos: 87450 }, { nome: "NINA", pontos: 71000 }, { nome: "GIL", pontos: 60300 }]} novo={{ nome: "VOCÊ", pontos: 91000 }} />) },
  { nome: "Carregando", ms: 2900, ver: (t) => noEscuro(<Carregando t={t} />) },
  { nome: "Placa", ms: 3400, ver: (t) => <Placa t={t} texto="CPU" /> },
  { nome: "Servidores", ms: 3000, ver: (t) => <Servidores t={t} falha={{ torre: 3, emMs: 1700 }} /> },
  { nome: "RedeNeural", ms: 4400, ver: (t) => noEscuro(<RedeNeural t={t} largura={700} entrada="foto" saida={[{ rotulo: "gato", v: 0.94 }, { rotulo: "cão", v: 0.05 }, { rotulo: "pão", v: 0.01 }]} />) },
  { nome: "ConversaIA", ms: 6200, ver: (t) => noEscuro(<ConversaIA t={t} pergunta="Por que o céu é azul?" resposta="Porque o ar espalha mais a luz azul do que a vermelha. Ela chega aos seus olhos de todos os lados." />) },
  { nome: "Robozinho", ms: 4500, ver: (t) => noEscuro(<Robozinho t={t} estado={(["normal", "pensando", "falando", "feliz", "erro"] as const)[Math.min(4, Math.floor(t / 900))]} />) },
  { nome: "ProximaPalavra", ms: 3400, ver: (t) => noEscuro(<ProximaPalavra t={t} frase="O gato subiu no" opcoes={[{ palavra: "telhado", v: 0.62 }, { palavra: "muro", v: 0.24 }, { palavra: "sofá", v: 0.1 }]} />) },
  { nome: "Editor", ms: 7200, ver: (t) => noEscuro(<Editor t={t} codigo={CODIGO} msLetra={19} erro={{ linha: 5, emMs: 5600, texto: "agua não existe" }} />) },
  { nome: "Terminal", ms: 4600, ver: (t) => noEscuro(<Terminal t={t} linhas={[{ texto: "$ npm run publicar", emMs: 300 }, { texto: "compilando 214 arquivos…", emMs: 1200 }, { texto: "✓ testes: 96 passaram", emMs: 2000 }, { texto: "✕ servidor não respondeu", emMs: 2700 }, { texto: "$ tentar de novo", emMs: 3300 }]} />) },
  { nome: "ChuvaCodigo + Decifra", ms: 3200, ver: (t) => <ChuvaCodigo t={t}><Decifra t={t - 500} texto="ACESSO LIBERADO" /></ChuvaCodigo> },
  { nome: "Fluxo", ms: 4000, ver: (t) => noEscuro(<Fluxo t={t} nos={[{ id: "a", x: 110, y: 250, texto: "Pergunta", emMs: 0, cor: colors.accent }, { id: "b", x: 440, y: 110, texto: "Busca", emMs: 800, cor: colors.secondary }, { id: "c", x: 440, y: 390, texto: "Memória", emMs: 1000, cor: colors.secondary }, { id: "d", x: 740, y: 250, texto: "Modelo", emMs: 1800 }, { id: "e", x: 1010, y: 250, texto: "Resposta", emMs: 2600, cor: "#3DDC84" }]} ligacoes={[["a", "b"], ["a", "c"], ["b", "d"], ["c", "d"], ["d", "e"]]} />) },
  { nome: "RamosGit", ms: 3600, ver: (t) => noEscuro(<RamosGit t={t} />) },
  { nome: "CascataErros", ms: 2600, ver: (t) => <CascataErros t={t} /> },
  { nome: "RelevoPontos", ms: 3000, ver: (t) => <RelevoPontos t={t} /> },
  { nome: "AnelHud", ms: 2400, ver: (t) => noEscuro(<AnelHud t={t} valor="87%" rotulo="SINAL" />) },
  { nome: "Barras3D", ms: 2800, ver: (t) => noEscuro(<Barras3D t={t} dados={[{ v: 18, rotulo: "A" }, { v: 34, rotulo: "B" }, { v: 57, rotulo: "C" }, { v: 90, rotulo: "D" }]} />) },
  { nome: "BuracoNegro", ms: 3600, ver: (t) => <BuracoNegro t={t} /> },
  { nome: "Tunel", ms: 2800, ver: (t) => <Tunel t={t} /> },
  { nome: "DNA", ms: 3200, ver: (t) => noEscuro(<DNA t={t} troca={{ degrau: 13, emMs: 1900 }} />) },
  { nome: "Neuronios", ms: 3600, ver: (t) => <Neuronios t={t} /> },
];
export const VITRINE4 = duracao(pecas);
export const MotionVitrine4: React.FC = () => <Mostra pecas={pecas} />;
