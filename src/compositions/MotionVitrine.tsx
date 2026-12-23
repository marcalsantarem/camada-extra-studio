import { AbsoluteFill, Sequence, useCurrentFrame, useVideoConfig } from "remotion";
import { AnelConfirma, Calendario, Carrossel, CartaoData, Celular, Centro, Chave, Contador, Espera, Estouro, FundoEscuro, GraficoMercado, GraficoPapel, Relogio, Seta } from "../components/documental/motion";
import { colors, fonts } from "../theme/tokens";

/** Amostra de cada peça de components/documental/motion.tsx: npx remotion render src/index.ts MotionVitrine out/motion-vitrine.mp4 --scale 1.5 */
const icone = (d: string, cor: string) => <svg width={150} height={150} viewBox="0 0 24 24" fill="none" stroke={cor} strokeWidth={1.5} strokeLinecap="round" strokeLinejoin="round"><path d={d} /></svg>;
const ITENS = [
  { rotulo: "História", conteudo: icone("M3 9 12 3l9 6H3zM5 9v9M10 9v9M14 9v9M19 9v9M3 21h18", colors.accent) },
  { rotulo: "Ciência", conteudo: icone("M9 3h6M10 3v6L4.5 19a1.5 1.5 0 0 0 1.4 2h12.2a1.5 1.5 0 0 0 1.4-2L14 9V3M7.5 15h9", colors.secondary) },
  { rotulo: "Mistérios", conteudo: icone("M10.5 18a7.5 7.5 0 1 0 0-15 7.5 7.5 0 0 0 0 15zM16 16l5 5", colors.surface) },
  { rotulo: "Camada Extra", conteudo: icone("M12 3l9 5-9 5-9-5 9-5zM3 12l9 5 9-5M3 16l9 5 9-5", colors.primary) },
];
const Tela: React.FC = () => (
  <AbsoluteFill style={{ background: "linear-gradient(#2A2036,#0D1117)", alignItems: "center", color: colors.surface, fontFamily: fonts.heading, fontWeight: 700 }}>
    <div style={{ marginTop: 130, fontSize: 92, lineHeight: 1 }}>23:47</div>
    <div style={{ marginTop: 60, width: 312, boxSizing: "border-box", padding: "18px 20px", borderRadius: 24, background: "rgba(244,239,230,.16)", fontSize: 23, lineHeight: 1.25 }}><div style={{ color: colors.accent, fontSize: 17, marginBottom: 6 }}>NOVA MENSAGEM</div>Você viu o que aconteceu?</div>
  </AbsoluteFill>
);

type Peca = { nome: string; ms: number; ver: (t: number) => React.ReactNode };
const noEscuro = (n: React.ReactNode) => <FundoEscuro><Centro>{n}</Centro></FundoEscuro>;
const PECAS: Peca[] = [
  { nome: "Relogio", ms: 4200, ver: (t) => noEscuro(<Relogio t={t} de={595} ate={1000} durMs={3600} />) },
  { nome: "Calendario", ms: 4200, ver: (t) => noEscuro(<Calendario t={t} folhas={Array.from({ length: 31 }, (_, i) => i + 1)} faixa="Dezembro" durMs={3300} />) },
  { nome: "Calendario (anos)", ms: 3600, ver: (t) => noEscuro(<Calendario t={t} folhas={Array.from({ length: 21 }, (_, i) => 1969 + i)} durMs={2800} />) },
  { nome: "CartaoData", ms: 5200, ver: (t) => noEscuro(<CartaoData t={t} semana="Seg" dia="15" mes="Dez" eventos={[{ titulo: "Chegada ao banco", hora: "08:00" }, { titulo: "O cofre é aberto", hora: "09:30", cor: colors.accent }]} />) },
  { nome: "Contador", ms: 4800, ver: (t) => noEscuro(<Contador t={t} valor={1000000} rotulo="visualizações" durMs={3800} secundarios={[{ icone: "curtir", valor: 98520 }, { icone: "comentar", valor: 2574 }]} />) },
  { nome: "GraficoPapel", ms: 4600, ver: (t) => <GraficoPapel t={t} ate={419} durMs={4000} /> },
  { nome: "GraficoMercado", ms: 4600, ver: (t) => <GraficoMercado t={t} /> },
  { nome: "Seta", ms: 2600, ver: (t) => <FundoEscuro><Seta t={t - 200} de={[900, 440]} ate={[380, 300]} curva={-50} saiEmMs={2100} /></FundoEscuro> },
  { nome: "AnelConfirma", ms: 3400, ver: (t) => noEscuro(<AnelConfirma t={t} durMs={1900} />) },
  { nome: "Chave", ms: 3400, ver: (t) => noEscuro(<Chave t={t} trocas={[800, 2200]} />) },
  { nome: "Estouro", ms: 2400, ver: (t) => noEscuro(<Estouro t={t} />) },
  { nome: "Carrossel", ms: 5900, ver: (t) => noEscuro(<Carrossel t={t} itens={ITENS} />) },
  { nome: "Celular", ms: 4000, ver: (t) => noEscuro(<Celular t={t} durMs={4000}><Tela /></Celular>) },
  { nome: "Espera", ms: 2600, ver: (t) => noEscuro(<Espera t={t} />) },
];
const FPS = 30;
const quadros = (ms: number) => Math.round((ms / 1000) * FPS);
export const VITRINE = { fps: FPS, width: 1280, height: 720, durationInFrames: PECAS.reduce((s, p) => s + quadros(p.ms), 0) };

const Uma: React.FC<{ p: Peca }> = ({ p }) => {
  const t = (useCurrentFrame() / useVideoConfig().fps) * 1000;
  return (
    <AbsoluteFill>
      {p.ver(t)}
      <div style={{ position: "absolute", left: 40, bottom: 32, padding: "7px 14px", borderRadius: 8, background: "rgba(13,17,23,.72)", fontFamily: fonts.mono, fontWeight: 600, fontSize: 20, color: colors.surface }}>{p.nome}</div>
    </AbsoluteFill>
  );
};

export const MotionVitrine: React.FC = () => {
  let de = 0;
  return (
    <AbsoluteFill style={{ background: "#05070B" }}>
      {PECAS.map((p) => {
        const from = de;
        de += quadros(p.ms);
        return <Sequence key={p.nome} from={from} durationInFrames={quadros(p.ms)}><Uma p={p} /></Sequence>;
      })}
    </AbsoluteFill>
  );
};
