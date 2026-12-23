/**
 * Dois vídeos feitos só com a biblioteca de motion graphics (docs/motion-graphics.md):
 *   MotionMinuto (retrato, 60 s) e MotionCabo (paisagem, 120 s). Roteiros em episodes/motion-minuto e motion-cabo (narration.txt).
 * Antes de renderizar: python3 scripts/audio_pipeline.py motion-minuto --duracao 60  (e motion-cabo --duracao 120)
 * A trilha de MotionCabo (episodes/motion-cabo/audio/trilha.mp3) é bgm_mystery.mp3 repetida 7× no ffmpeg com acrossfade=d=1.5.
 */
import type { Caption } from "@remotion/captions";
import type { ReactNode } from "react";
import { AbsoluteFill, Audio, type CalculateMetadataFunction, Img, Sequence, staticFile } from "remotion";
import { GlobeScene } from "../components/documental/globo";
import { AnelConfirma, Calendario, Carrossel, CartaoData, Celular, Centro, Chave, Contador, Espera, Estouro, FundoEscuro, GraficoMercado, GraficoPapel, num, Relogio, Seta, titulo } from "../components/documental/motion";
import { AnelBrilho, Baloes, Batimento, BordaViva, BotaoEnvio, CaboDeLuz, CartoesNumero, Cometa, Contagem, Equacoes, Espectro, Etapas, Faixa, GloboDigital, ListaRiscada, Olho, Ondas, Pilula, Planetas, Radar, Rolagem, TextoFalado, Velocidade } from "../components/documental/motion2";
import { useMs } from "../components/documental/palco";
import { Pilha } from "../components/documental/textos";
import { inOut, mix, outCubic, prog } from "../lib/globo";
import type { SceneOf } from "../schema/documental.types";
import { colors, fonts } from "../theme/tokens";

export type Props = { caps?: Caption[] };
/** `ver` recebe t (ms desde o começo da cena) e ms (tempo do vídeo) */
type Cena = { de: number; ver: (t: number, ms: number) => ReactNode };
export type Som = [arquivo: string, emMs: number, volume?: number];

export const legendasDe = (slug: string): CalculateMetadataFunction<Props> => async () => ({ props: { caps: await fetch(staticFile(`episodes/${slug}/audio/captions.json`)).then((r) => (r.ok ? r.json() : [])) } });

const PASSA = 220;
const Cenas: React.FC<{ cenas: Cena[]; ms: number }> = ({ cenas, ms }) => (
  <>
    {cenas.map((c, i) => {
      const fim = cenas[i + 1]?.de ?? 1e9;
      if (ms < c.de || ms >= fim + PASSA) return null;
      const e = i ? outCubic(prog(ms, c.de, c.de + PASSA)) : 1;
      return <AbsoluteFill key={i} style={{ opacity: e, transform: e < 1 ? `scale(${mix(1.06, 1, e)})` : undefined }}>{c.ver(ms - c.de, ms)}</AbsoluteFill>;
    })}
  </>
);
const Sons: React.FC<{ slug: string; trilha: string; volume: number; sons: Som[]; fimQ: number }> = ({ slug, trilha, volume, sons, fimQ }) => (
  <>
    <Audio src={staticFile(`episodes/${slug}/audio/narration.mp3`)} />
    <Audio src={staticFile(trilha)} volume={(f) => volume * (1 - prog(f, fimQ - 75, fimQ - 5))} />
    {sons.map(([a, em, v = 0.25], i) => <Sequence key={i} from={Math.round((Math.max(0, em) / 1000) * 30)} layout="none"><Audio src={staticFile(`assets/sfx/${a}.mp3`)} volume={v} /></Sequence>)}
  </>
);

type ChaveGlobo = [atMs: number, lon: number, lat: number, alt: number, tilt?: number];
const Terra: React.FC<{ camera: ChaveGlobo[]; sol: [number, number]; rotas?: { points: [number, number][]; startMs: number; endMs: number; color?: string }[]; pins?: { at: [number, number]; text: string; atMs: number; side?: "left" | "right" }[]; tam?: number; nuvens?: number; paises?: string[] }> = ({ camera, sol, rotas = [], pins = [], tam = 24, nuvens = 0.45, paises = [] }) => (
  <GlobeScene s={{ id: "g", sceneType: "globe", startMs: 0, endMs: 0, camera: camera.map(([atMs, lon, lat, alt, tilt = 0]) => ({ atMs, lon, lat, alt, tilt })), sun: [{ atMs: 0, lon: sol[0], lat: sol[1] }], clouds: [{ atMs: 0, value: nuvens }], exposure: 1.2, countries: paises, brazilDetail: false, routes: rotas.map((r) => ({ color: "#FFB46B", airplane: false, until: 1, ...r })), pins: pins.map((p) => ({ side: "right" as const, color: "#F4EFE6", size: tam, ...p })) } as unknown as SceneOf<"globe">} />
);

/** posiciona o bloco: y do centro, em px */
export const Em: React.FC<{ x?: number; y: number; children: ReactNode }> = ({ x, y, children }) => <div style={{ position: "absolute", left: x ?? "50%", top: y, transform: "translate(-50%,-50%)" }}>{children}</div>;
/** número grande com legenda, contando até `ate` */
export const Placar: React.FC<{ t: number; ate: number; durMs: number; rotulo: string; prefixo?: string; sufixo?: string; corpo?: number; cor?: string }> = ({ t, ate, durMs, rotulo, prefixo = "", sufixo = "", corpo = 110, cor = colors.surface }) => (
  <div style={{ textAlign: "center", opacity: prog(t, 0, 250), textShadow: "0 4px 24px rgba(0,0,0,.8)" }}>
    <div style={{ ...titulo, fontSize: corpo, lineHeight: 1, letterSpacing: -2, color: cor, whiteSpace: "nowrap" }}>{prefixo}{num(ate * inOut(prog(t, 0, durMs)))}{sufixo}</div>
    <div style={{ fontFamily: fonts.mono, fontWeight: 600, fontSize: corpo * 0.24, letterSpacing: 1.5, color: colors.surface, opacity: 0.85, marginTop: 12, textTransform: "uppercase", whiteSpace: "nowrap" }}>{rotulo}</div>
  </div>
);
export const Assinatura: React.FC<{ t: number; tamanho: number }> = ({ t, tamanho }) => (
  <Ondas t={t + 900}>
    <Centro>
      <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 34 }}>
        <Pilha lit={[100, 420, 740, 1900]} paid={[1e9, 1e9, 1e9]} ms={t} size={tamanho} />
        <div style={{ ...titulo, fontSize: tamanho * 0.3, color: colors.surface, opacity: prog(t, 150, 500), letterSpacing: mix(14, 1, outCubic(prog(t, 150, 1100))), whiteSpace: "nowrap" }}>CAMADA EXTRA</div>
      </div>
    </Centro>
  </Ondas>
);
export const icone = (d: string, cor: string = colors.surface, tam = 130) => <svg width={tam} height={tam} viewBox="0 0 24 24" fill="none" stroke={cor} strokeWidth={1.6} strokeLinecap="round" strokeLinejoin="round"><path d={d} /></svg>;
const RELOGIO = "M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18zM12 7v5l3.5 2";

/* ================= RETRATO · 60 s ================= */
const RAIOS = Array.from({ length: 26 }, (_, i) => ({ em: [[-60, -3], [25, 0], [-72, 8], [15, -8], [-50, -22], [30, 8], [-80, 28], [5, 9], [-65, -15], [20, 12], [-45, -8], [-95, 32], [12, 3]][i % 13].map((v, j) => v + ((i * 7 + j * 5) % 9) - 4) as [number, number], emMs: 350 + i * 105, somemMs: 420 }));
const SP: [number, number] = [-46.63, -23.55], RIO: [number, number] = [-43.2, -22.9];
const ORB: [number, number][] = [[-95, 10], [-80, 0], [-65, -11], [-54, -18.5], SP];
const MINUTO: Cena[] = [
  { de: 0, ver: (t) => <Ondas t={t + 1400}><Em y={620}><Pilula t={t + 250} icone={icone(RELOGIO, colors.primary, 62)} texto="60 segundos" /></Em></Ondas> },
  { de: 3380, ver: (t, ms) => <FundoEscuro><Em y={640}><Contagem t={ms} numeros={["3", "2", "1", "VALENDO"]} em={[3420, 4040, 4720, 5230]} tamanho={540} /></Em></FundoEscuro> },
  { de: 6430, ver: (t) => <FundoEscuro><Em y={560}><Batimento t={t + 700} largura={640} altura={330} /></Em><Em y={850}><Placar t={t - 1700} ate={70} durMs={900} rotulo="batidas por minuto" corpo={150} /></Em></FundoEscuro> },
  { de: 10330, ver: (t) => <FundoEscuro><Em y={560}><Rolagem t={t} valores={[1, 2, 3, 4, 5]} em={[0, 260, 460, 640, 800]} rotulo="litros de sangue" tamanho={330} /></Em><Em y={905}><BordaViva t={t - 2100} largura={560} altura={130}><span style={{ ...titulo, fontSize: 40, color: colors.surface }}>quase tudo o que você tem</span></BordaViva></Em></FundoEscuro> },
  { de: 14720, ver: (t) => <FundoEscuro><Em y={590}><Olho t={t} pisca={[850, 1500, 3230, 3560, 4150]} tamanho={620} /></Em><Em y={900}><Placar t={t - 900} ate={17} durMs={900} rotulo="piscadas" prefixo="≈ " corpo={120} /></Em></FundoEscuro> },
  { de: 19260, ver: (t) => <FundoEscuro><Em y={575}><Baloes t={t} largura={560} corpo={42} itens={[{ texto: "Buáááá!", lado: "e", emMs: 500 }, { texto: "Nasceu!", lado: "d", emMs: 950 }, { texto: "Buá! Buá!", lado: "e", emMs: 1450 }, { texto: "Mais um!", lado: "d", emMs: 1900 }]} /></Em><Em y={905}><Placar t={t - 1200} ate={250} durMs={1300} rotulo="bebês por minuto" prefixo="≈ " corpo={120} /></Em></FundoEscuro> },
  { de: 22950, ver: (t) => <FundoEscuro><Em y={590}><GloboDigital t={t} tamanho={600} lon={-22} lat={4} giro={7} rede marcas={RAIOS} corMarca="#FFE45C" /></Em><Em y={925}><Placar t={t - 400} ate={2600} durMs={1200} rotulo="raios no planeta" prefixo="+" corpo={120} cor="#FFE45C" /></Em></FundoEscuro> },
  { de: 26280, ver: (t, ms) => <AbsoluteFill><Terra camera={[[26000, -92, 8, 1.5], [28300, -66, -10, 1.0, 0.1], [30900, -47, -22, 0.42], [32300, -45, -23.3, 0.29], [33900, -45, -23.3, 0.27]]} sol={[-60, -10]} rotas={[{ points: ORB, startMs: 26500, endMs: 30700 }, { points: [SP, RIO], startMs: 31950, endMs: 32800, color: "#EF4444" }]} pins={[{ at: SP, text: "SP", atMs: 31950, side: "left" }, { at: RIO, text: "Rio", atMs: 32550 }]} nuvens={0.3} paises={["Brazil"]} /><AbsoluteFill style={{ background: "linear-gradient(transparent 58%, rgba(5,7,11,.7) 72%, rgba(5,7,11,.7) 80%, transparent 96%)" }} /><Em y={930}><Placar t={ms - 28500} ate={460} durMs={1000} rotulo="Estação Espacial · 1 minuto" sufixo=" km" corpo={110} /></Em></AbsoluteFill> },
  { de: 33560, ver: (t) => <FundoEscuro><Velocidade t={t}><Img src={staticFile("assets/characters/sprites/padrao/pulando.png")} style={{ height: 520, marginTop: -40 }} /></Velocidade></FundoEscuro> },
  { de: 35870, ver: (t) => <Planetas t={t} durMs={4600}><Em y={925}><Placar t={t - 1000} ate={1790} durMs={1100} rotulo="em volta do Sol" prefixo="≈ " sufixo=" km" corpo={112} /></Em></Planetas> },
  { de: 40080, ver: (t) => <FundoEscuro><Em y={620}><ListaRiscada t={t} largura={580} itens={[{ texto: "Levantar", emMs: 0, riscaMs: 420 }, { texto: "Sair do sofá", emMs: 180, riscaMs: 850 }, { texto: "Viajar pelo espaço", emMs: 380 }]} /></Em></FundoEscuro> },
  { de: 42300, ver: (t) => <FundoEscuro><Cometa t={t} raio={24} rastroMs={620} onde={(u) => [360 + Math.sin(u / 360) * 235, 600 + Math.sin(u / 180) * 150]} /><Em y={925}><Placar t={t - 1500} ate={18000000} durMs={1300} rotulo="quilômetros de luz" corpo={96} /></Em></FundoEscuro> },
  { de: 46020, ver: (t) => {
    const a: [number, number] = [170, 780], b: [number, number] = [565, 420], v = Math.min(47, Math.floor((t - 500) / 58));
    const u = (x: number) => { const f = ((((x - 500) / 230) % 2) + 2) % 2; return f < 1 ? f : 2 - f; };
    return <FundoEscuro><Em x={a[0]} y={a[1]}><GloboDigital t={t + 800} tamanho={300} lon={-50} /></Em><Em x={b[0]} y={b[1]}><svg width={170} height={170} viewBox="-50 -50 100 100"><defs><radialGradient id="lua" cx="0.35" cy="0.3" r="0.8"><stop offset="0" stopColor="#F4EFE6" /><stop offset="1" stopColor="#5B6675" /></radialGradient></defs><circle r={44} fill="url(#lua)" />{[[-12, -14, 9], [14, 6, 12], [-16, 18, 7], [10, -24, 5]].map(([x, y, r], i) => <circle key={i} cx={x} cy={y} r={r} fill="#000" opacity={0.14} />)}</svg></Em>
      <Cometa t={t} raio={13} rastroMs={170} cor={colors.accent} onde={(x) => [mix(a[0] + 85, b[0] - 55, u(x)), mix(a[1] - 85, b[1] + 55, u(x))]} />
      <Em x={520} y={800}><div style={{ textAlign: "center" }}><div style={{ ...titulo, fontSize: 150, lineHeight: 1, color: colors.accent }}>{Math.max(0, v)}×</div><div style={{ fontFamily: fonts.mono, fontWeight: 600, fontSize: 26, color: colors.surface }}>ATÉ A LUA</div></div></Em></FundoEscuro>;
  } },
  { de: 49420, ver: (t) => <FundoEscuro><Em y={640}><Relogio t={t + 400} de={715} ate={720} durMs={4400} tamanho={600} /></Em><Seta t={t - 900} de={[120, 1000]} ate={[330, 700]} curva={-45} /></FundoEscuro> },
  { de: 53380, ver: (t) => <FundoEscuro><Em y={630}><AnelConfirma t={t + 900} durMs={1500} tamanho={430} /></Em></FundoEscuro> },
  { de: 55500, ver: (t) => <Assinatura t={t} tamanho={250} /> },
];
const SONS_MINUTO: Som[] = [["pop_in", 80], ["whoosh_fast", 250, 0.15], ["cash_tick", 3450, 0.4], ["cash_tick", 4060, 0.4], ["cash_tick", 4740, 0.4], ["stamp_hit", 5230, 0.35], ["sub_bass_drop", 6430, 0.25], ...[10600, 10790, 10970, 11130].map((m): Som => ["pop_in", m, 0.2]), ["whoosh_fast", 14650, 0.15], ["camera_click", 17950, 0.35], ...[19760, 20210, 20710, 21160].map((m): Som => ["pop_out", m, 0.25]), ["whoosh_heavy", 22900, 0.2], ["whoosh_fast", 26200, 0.18], ["ding_idea", 32550, 0.18], ["whoosh_heavy", 33500, 0.25], ["sub_bass_drop", 35870, 0.2], ["stamp_hit", 40900, 0.2], ["ding_idea", 40700, 0.14], ["whoosh_fast", 42250, 0.2], ["whoosh_fast", 45950, 0.18], ["cash_tick", 50200, 0.3], ["cash_tick", 51200, 0.3], ["cash_tick", 52200, 0.3], ["ding_idea", 54300, 0.22], ["pop_in", 55600, 0.2], ["pop_in", 55920, 0.2], ["pop_in", 56240, 0.2], ["stamp_hit", 57400, 0.3]];
const DEST_MINUTO = ["minuto", "três", "dois", "um", "valendo", "setenta", "cinco", "dezessete", "piscou", "duzentos", "cinquenta", "raios", "Estação", "Espacial", "quatrocentos", "sessenta", "você", "viajando", "Sol", "sofá", "luz", "milhões", "Lua", "sete", "acabando", "pouco", "extra", "camada"];

export const MotionMinuto: React.FC<Props> = ({ caps = [] }) => {
  const ms = useMs();
  const corre = prog(ms, 0, 60000), fim = ms > 55500;
  return (
    <AbsoluteFill style={{ background: "#05070B" }}>
      <Cenas cenas={MINUTO} ms={ms} />
      <AbsoluteFill style={{ background: "linear-gradient(rgba(5,7,11,.8), rgba(5,7,11,.45) 24%, transparent 34%)", opacity: fim ? 0 : 1 }} />
      <div style={{ position: "absolute", left: 40, right: 40, top: fim ? 940 : 160, display: "flex", justifyContent: "center", opacity: fim && ms < 57050 ? 0 : 1 }}><TextoFalado ms={ms} caps={caps} destaque={fim ? [] : DEST_MINUTO} corpo={56} max={6} largura={620} /></div>
      {/* o minuto correndo de verdade */}
      <div style={{ position: "absolute", left: 40, right: 40, top: 96, display: "flex", alignItems: "center", gap: 18 }}>
        <div style={{ flex: 1, height: 8, borderRadius: 4, background: "rgba(244,239,230,.22)" }}><div style={{ width: `${corre * 100}%`, height: 8, borderRadius: 4, background: fim ? colors.surface : colors.primary }} /></div>
        <div style={{ ...titulo, fontSize: 30, color: colors.surface, width: 78, textAlign: "right" }}>0:{String(Math.min(59, Math.floor(ms / 1000))).padStart(2, "0")}</div>
      </div>
      <Sons slug="motion-minuto" trilha="assets/bgm/bgm_quirky.mp3" volume={0.09} sons={SONS_MINUTO} fimQ={1800} />
    </AbsoluteFill>
  );
};

/* ================= PAISAGEM · 120 s ================= */
const FOR: [number, number] = [-38.5, -3.7], SINES: [number, number] = [-8.9, 37.95];
const ELLA: [number, number][] = [FOR, [-34, 4], [-27, 15], [-20, 27], [-13, 35], SINES];
const digitando = (t: number, texto: string, de: number, ate: number) => texto.slice(0, Math.floor(prog(t, de, ate) * texto.length));
const TelaMensagem: React.FC<{ t: number }> = ({ t }) => (
  <AbsoluteFill style={{ background: "linear-gradient(#1B222D,#0D1117)", padding: "96px 24px 28px", boxSizing: "border-box", color: colors.surface }}>
    <div style={{ ...titulo, fontSize: 27 }}>Mãe</div><div style={{ fontFamily: fonts.body, fontSize: 18, opacity: 0.6 }}>em Portugal</div>
    <div style={{ marginTop: 26 }}><Baloes t={t + 1500} largura={312} corpo={33} itens={[{ texto: "Já chegou?", lado: "e", emMs: 0 }, { texto: "cheguei", lado: "d", emMs: 3450 }]} /></div>
    <div style={{ position: "absolute", left: 24, right: 24, bottom: 34, padding: "17px 22px", borderRadius: 30, background: "rgba(244,239,230,.13)", ...titulo, fontSize: 25 }}>{t > 1950 ? <span style={{ opacity: 0.4 }}>Mensagem</span> : <>{digitando(t, "cheguei", 450, 1250)}<span style={{ opacity: Math.floor(t / 260) % 2 }}>|</span></>}</div>
  </AbsoluteFill>
);
const Pulso: React.FC<{ t: number }> = ({ t }) => <div style={{ display: "flex", gap: 9, alignItems: "center" }}>{[...("01100011")].map((b, i) => { const a = Math.max(0.25, Math.sin(t / 130 - i * 0.8)); return <div key={i} style={{ width: 17, height: b === "1" ? 84 : 20, borderRadius: 9, background: "#fff", opacity: b === "1" ? a : 0.35, boxShadow: b === "1" ? `0 0 ${24 * a}px ${colors.secondary}, 0 0 8px #fff` : undefined }} />; })}</div>;
const itemCarrossel = [
  { rotulo: "Seu vídeo", conteudo: icone("M3 5h18v14H3zM10 9l5 3-5 3z", colors.primary) },
  { rotulo: "Sua chamada", conteudo: icone("M5 3h4l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 5a2 2 0 0 1 2-2z", colors.secondary) },
  { rotulo: "A bolsa", conteudo: icone("M3 20h18M4 16l5-6 4 4 7-9M20 5h-4M20 5v4", colors.accent) },
];
const CABO: Cena[] = [
  { de: 0, ver: (t) => <FundoEscuro><Em x={390} y={305}><Celular t={t + 600} altura={560} giro={[-14, 8]} durMs={4500}><TelaMensagem t={t} /></Celular></Em><Em x={880} y={310}><BotaoEnvio t={t + 200} clicaMs={2050} fimMs={3150} /></Em></FundoEscuro> },
  { de: 3300, ver: (t) => <FundoEscuro><Em x={640} y={300}><GloboDigital t={t} tamanho={560} lon={-22} lat={16} giro={1.5} rotas={[{ de: FOR, ate: SINES, emMs: 250, durMs: 1200 }]} marcas={[{ em: FOR, emMs: 100 }, { em: SINES, emMs: 1450 }]} /></Em><Em x={215} y={330}><Baloes t={t} largura={320} itens={[{ texto: "cheguei", lado: "d", emMs: 100 }]} /></Em><Em x={1065} y={230}><Baloes t={t} largura={320} itens={[{ texto: "cheguei", lado: "e", emMs: 1500 }, { texto: "Que bom!", lado: "e", emMs: 2700 }]} /></Em></FundoEscuro> },
  { de: 7430, ver: (t) => <FundoEscuro><Em x={370} y={300}><Radar t={t} tamanho={470} alvos={[{ ang: 318, dist: 0.62, rotulo: "SATÉLITE" }, { ang: 205, dist: 0.5 }, { ang: 75, dist: 0.8 }]} /></Em><Em x={900} y={290}><ListaRiscada t={t} largura={480} itens={[{ texto: "Pelo satélite", emMs: 700, riscaMs: 3000 }, { texto: "Pelo ar", emMs: 1100, riscaMs: 3350 }, { texto: "Pelo chão", emMs: 3700 }]} /></Em></FundoEscuro> },
  { de: 12300, ver: (t) => <FundoEscuro><Em x={640} y={290}><AnelBrilho t={t} ate={99} durMs={1500} rotulo="dos dados que cruzam os oceanos" tamanho={430} /></Em></FundoEscuro> },
  { de: 15820, ver: () => <Terra camera={[[15600, -45, 18, 1.6], [19500, -22, 26, 0.95, 0.15]]} sol={[120, 0]} nuvens={0.12} tam={20} rotas={[{ points: ELLA, startMs: 15900, endMs: 17600 }, { points: [[-74, 40.3], [-50, 44], [-25, 47], [-5, 49.5]], startMs: 16100, endMs: 17700, color: "#7FE3F5" }, { points: [[-74, 40.3], [-45, 41], [-20, 42], [-8.9, 38]], startMs: 16400, endMs: 18000, color: "#7FE3F5" }, { points: [FOR, [-45, 6], [-60, 15], [-80, 26]], startMs: 16300, endMs: 18000 }, { points: [SINES, [-18, 28], [-19, 14], [-8, 3], [3, 6]], startMs: 16700, endMs: 18300, color: "#7FE3F5" }]} /> },
  { de: 19230, ver: (t) => <FundoEscuro><Em x={600} y={290}><CaboDeLuz t={t} largura={1080} altura={330} /></Em><Seta t={t - 1500} de={[1130, 90]} ate={[1085, 235]} curva={-30} saiEmMs={2800} /></FundoEscuro> },
  { de: 23650, ver: (t) => <FundoEscuro><Cometa t={t} raio={22} rastroMs={700} cor={colors.secondary} onde={(u) => { const k = u / 620; return [640 + Math.sin(k) * 470, 300 + Math.sin(k * 2) * 165]; }} /></FundoEscuro> },
  { de: 27100, ver: (t, ms) => <FundoEscuro><Em x={640} y={285}><Etapas t={t} titulo="DA LETRA À LUZ" passos={[{ rotulo: "letra", emMs: 1300, conteudo: <span style={{ fontSize: 130, lineHeight: 1 }}>c</span> }, { rotulo: "código", emMs: 2000, conteudo: <span style={{ fontFamily: fonts.mono, fontSize: 42 }}>{digitando(ms, "01100011", 29000, 29900)}</span> }, { rotulo: "luz", emMs: 4300, conteudo: <Pulso t={t} /> }]} /></Em></FundoEscuro> },
  { de: 32950, ver: (t) => <FundoEscuro><Velocidade t={t} cor="#7FE3F5"><div style={{ marginTop: -150 }}><Placar t={t - 900} ate={200000} durMs={900} rotulo="quilômetros por segundo" corpo={170} /></div></Velocidade></FundoEscuro> },
  { de: 36800, ver: (t) => <FundoEscuro><Em x={640} y={290}><GloboDigital t={t} tamanho={500} lon={-30} lat={10} giro={26} orbitas={5} /></Em><Em x={1110} y={290}><Rolagem t={t - 1200} valores={[1, 2, 3, 4, 5]} em={[0, 300, 560, 820, 1080]} tamanho={180} cor="#0E7490" rotulo="voltas/s" /></Em></FundoEscuro> },
  { de: 41850, ver: (t, ms) => <AbsoluteFill><Equacoes t={t + 1500}><Em x={640} y={335}><div style={{ ...titulo, display: "flex", alignItems: "center", gap: 34, color: colors.surface, fontSize: 74, whiteSpace: "nowrap" }}>
      <div style={{ textAlign: "center", opacity: prog(ms, 45400, 45800) }}>6.000 km<div style={{ height: 5, background: colors.surface, margin: "12px 0" }} /><span style={{ opacity: prog(ms, 47000, 47400) }}>200.000 km/s</span></div>
      <span style={{ opacity: prog(ms, 48100, 48400) }}>=</span><span style={{ color: colors.accent, opacity: prog(ms, 49200, 49500), fontSize: 120, transform: `scale(${mix(1.4, 1, outCubic(prog(ms, 49200, 49600)))})` }}>0,03 s</span>
    </div></Em></Equacoes><div style={{ position: "absolute", left: 0, top: 48 }}><Faixa t={ms - 43700} titulo="Fortaleza → Sines" sub="cabo EllaLink · 5.900 km" saiMs={7000} /></div></AbsoluteFill> },
  { de: 51480, ver: (t) => <FundoEscuro><Em x={640} y={290}><Olho t={t} pisca={[620, 1500, 2050]} tamanho={620} cor={colors.accent} /></Em></FundoEscuro> },
  { de: 54350, ver: (t) => <FundoEscuro><Em x={420} y={300}><Relogio t={t + 300} de={1500} ate={700} durMs={3000} tamanho={470} /></Em><Em x={940} y={300}><Espera t={t} tamanho={230} cor={colors.accent} /></Em></FundoEscuro> },
  { de: 56950, ver: (t) => <FundoEscuro><div style={{ position: "absolute", left: 0, right: 0, top: 0, height: 560, overflow: "hidden" }}><Em x={640} y={285}><Calendario t={t} folhas={Array.from({ length: 25 }, (_, i) => 2026 - i * 7)} faixa="Voltando" durMs={3300} tamanho={430} /></Em></div></FundoEscuro> },
  { de: 60850, ver: (t) => <FundoEscuro><Em x={640} y={285}><CartaoData t={t} semana="Seg" dia="16" mes="Ago" abreMs={1950} eventos={[{ titulo: "Primeiros recados oficiais", hora: "1858 · cabo do Atlântico" }, { titulo: "Recado da rainha Vitória", hora: "98 palavras", cor: colors.accent }]} /></Em></FundoEscuro> },
  { de: 66580, ver: (t) => <FundoEscuro><Em x={640} y={225}><Contador t={t} valor={98} rotulo="palavras da rainha" durMs={2300} largura={820} /></Em><Em x={640} y={440}><Espectro t={t} morse largura={820} altura={110} /></Em></FundoEscuro> },
  { de: 70080, ver: (t) => <FundoEscuro><Em x={420} y={300}><Relogio t={t + 200} de={0} ate={960} durMs={3400} tamanho={490} /></Em><Em x={930} y={300}><Placar t={t - 300} ate={16} durMs={2700} rotulo="para um recado" sufixo=" h" corpo={210} cor={colors.accent} /></Em></FundoEscuro> },
  { de: 74380, ver: (t, ms) => <FundoEscuro><Em x={640} y={210}><Batimento t={t + 900} largura={1060} altura={320} cor="#34D399" bpm={82} forca={(q) => 1 - prog(q, 1500, 6700)} /></Em><Em x={640} y={440}><CartoesNumero t={ms} itens={["1", "2", "3"]} em={[79000, 79330, 79660]} largura={120} rotulo="semanas" /></Em></FundoEscuro> },
  { de: 81720, ver: (t) => <FundoEscuro><Em x={640} y={290}><Chave t={t} trocas={[850]} largura={440} /></Em></FundoEscuro> },
  { de: 83850, ver: (t) => <FundoEscuro><Em x={400} y={290}><AnelConfirma t={t} durMs={3000} tamanho={380} cor="#16A34A" /></Em><Em x={900} y={290}><div style={{ ...titulo, fontSize: 210, color: colors.surface, opacity: prog(t, 250, 600), letterSpacing: mix(26, -4, outCubic(prog(t, 250, 1500))) }}>1866</div></Em></FundoEscuro> },
  { de: 88700, ver: (t) => <AbsoluteFill><GraficoPapel t={t} ate={1000000} durMs={2300} sufixo=" km" cor={colors.primary} /></AbsoluteFill> },
  { de: 92600, ver: (t) => <FundoEscuro><Em x={470} y={290}><GloboDigital t={t} tamanho={440} lon={-60} giro={30} orbitas={13} cor={colors.accent} /></Em><Em x={1010} y={290}><Placar t={t - 500} ate={25} durMs={1700} rotulo="voltas na Terra" prefixo="≈ " corpo={170} /></Em></FundoEscuro> },
  { de: 96200, ver: (t) => <FundoEscuro><Em x={640} y={285}><Carrossel t={t} itens={itemCarrossel} pausaMs={720} trocaMs={420} /></Em></FundoEscuro> },
  { de: 98850, ver: (t) => <GraficoMercado t={t + 600} /> },
  { de: 100720, ver: (t) => <FundoEscuro><Em x={640} y={290}><ListaRiscada t={t} largura={640} itens={[{ texto: "Tubarão", emMs: 100, riscaMs: 1350 }, { texto: "Barco de pesca", emMs: 2300 }]} /></Em></FundoEscuro> },
  { de: 103950, ver: (t) => <FundoEscuro><Em x={640} y={295}><Radar t={t + 1200} tamanho={500} cor={colors.secondary} voltaMs={2000} alvos={[{ ang: 55, dist: 0.5, rotulo: "PESCA" }, { ang: 160, dist: 0.45, rotulo: "CABO" }, { ang: 250, dist: 0.7, rotulo: "PESCA" }, { ang: 330, dist: 0.5, rotulo: "PESCA" }]} /></Em></FundoEscuro> },
  { de: 107650, ver: (t) => <FundoEscuro><Em x={430} y={290}><Baloes t={t} largura={520} corpo={50} itens={[{ texto: "cheguei", lado: "d", emMs: 250 }]} /></Em><Em x={890} y={290}><Estouro t={t} tocaMs={1700} forma="M-20 0L-7 14L22 -15L14 -22L-7 -1L-13 -7Z" tamanho={400} /></Em><Em x={890} y={440}><div style={{ ...titulo, fontSize: 40, color: colors.surface, opacity: prog(t, 2200, 2500) }}>Entregue</div></Em></FundoEscuro> },
  { de: 111250, ver: () => <Terra camera={[[111000, -34, 2, 0.75, 0.25], [115400, -12, 34, 0.5, 0.45]]} sol={[-95, 10]} nuvens={0.3} tam={22} rotas={[{ points: ELLA, startMs: 111500, endMs: 114300 }]} pins={[{ at: SINES, text: "Portugal", atMs: 114000 }]} /> },
  { de: 115050, ver: (t) => <Assinatura t={t} tamanho={210} /> },
];
const SONS_CABO: Som[] = [["pop_in", 1950, 0.3], ["ding_idea", 3150, 0.2], ["whoosh_fast", 3300, 0.15], ["pop_out", 4800, 0.3], ["pop_out", 6000, 0.25], ["whoosh_heavy", 7400, 0.18], ["stamp_hit", 10430, 0.3], ["ding_idea", 11150, 0.15], ["whoosh_fast", 12250, 0.18], ["sub_bass_drop", 15820, 0.25], ["whoosh_fast", 19200, 0.18], ["whoosh_heavy", 23600, 0.2], ["pop_in", 28400, 0.25], ["pop_in", 29100, 0.25], ["ding_idea", 31400, 0.2], ["whoosh_heavy", 32900, 0.3], ["whoosh_fast", 36750, 0.18], ...[38300, 38560, 38820, 39080].map((m): Som => ["pop_in", m, 0.18]), ["whoosh_fast", 43700, 0.2], ["ding_idea", 49230, 0.25], ["camera_click", 52100, 0.4], ["tape_rewind", 57000, 0.2], ["stamp_hit", 60300, 0.25], ["whoosh_fast", 61700, 0.16], ["whoosh_fast", 66550, 0.15], ["cash_tick", 70500, 0.3], ["cash_tick", 71500, 0.3], ["cash_tick", 72500, 0.3], ["pop_in", 79000, 0.2], ["pop_in", 79330, 0.2], ["pop_in", 79660, 0.2], ["sub_bass_drop", 80350, 0.35], ["pop_in", 82600, 0.35], ["ding_idea", 87250, 0.25], ["whoosh_fast", 88650, 0.18], ["whoosh_fast", 92550, 0.15], ["whoosh_fast", 96900, 0.15], ["cash_register", 98900, 0.15], ["stamp_hit", 102100, 0.3], ["pop_in", 103050, 0.25], ["pop_out", 107900, 0.25], ["ding_idea", 109750, 0.25], ["whoosh_heavy", 111200, 0.2], ["pop_in", 115150, 0.2], ["pop_in", 115470, 0.2], ["pop_in", 115790, 0.2], ["stamp_hit", 116950, 0.3]];
const DEST_CABO = ["cheguei", "satélite", "nunca", "noventa", "nove", "cabos", "vidro", "luz", "código", "duzentos", "cinco", "Fortaleza", "Portugal", "trinta", "milésimos", "piscar", "tempo", "cinquenta", "agosto", "Vitória", "dezesseis", "horas", "morreu", "ninguém", "vez", "milhão", "vinte", "bolsa", "tubarão", "pesca", "entregue", "chão", "extra", "camada"];

export const MotionCabo: React.FC<Props> = ({ caps = [] }) => {
  const ms = useMs();
  const fim = ms > 115050, claro = ms > 88700 && ms < 92600;
  return (
    <AbsoluteFill style={{ background: "#05070B" }}>
      <Cenas cenas={CABO} ms={ms} />
      <AbsoluteFill style={{ background: "linear-gradient(transparent 70%, rgba(5,7,11,.72) 90%)", opacity: fim || claro ? 0 : 1 }} />
      <div style={{ position: "absolute", left: 0, right: 0, bottom: 48, display: "flex", justifyContent: "center", opacity: fim && ms < 116850 ? 0 : 1 }}><TextoFalado ms={ms} caps={caps} destaque={fim ? [] : DEST_CABO} corpo={46} max={9} largura={1140} claro={claro} /></div>
      <Sons slug="motion-cabo" trilha="episodes/motion-cabo/audio/trilha.mp3" volume={0.16} sons={SONS_CABO} fimQ={3600} />
    </AbsoluteFill>
  );
};
