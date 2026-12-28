import type { Caption } from "@remotion/captions";
import { AbsoluteFill, Audio, type CalculateMetadataFunction, interpolate, Sequence, staticFile } from "remotion";
import { z } from "zod";
import { DynamicCaptions, useCaptions } from "../components/overlay/DynamicCaptions";
import { FlyoverScene, PageScene, PhotoScene, PortraitScene } from "../components/documental/fotos";
import { GlobeScene } from "../components/documental/globo";
import { MotionScene, Sobrepostas } from "../components/documental/biblioteca";
import { TextoFalado } from "../components/documental/motion2";
import { type TipoTransicao, Transicao } from "../components/documental/motion4";
import { Passagem } from "../components/documental/motion5";
import { MaquetteScene } from "../components/documental/MaquetteScene";
import { HideText, Sharpness, useMs } from "../components/documental/palco";
import { Camadas, Grao, Ilustracao, SheetScene, Textos, TitleCardScene } from "../components/documental/textos";
import { msToFrames } from "../lib/time";
import { type DocSceneSpec, Documental, type DocumentalSpec, quadro } from "../schema/documental.types";

/**
 * Vídeo longo no estilo documental (capítulo). Quadro de trabalho 1280×720; o render.ts sai em 1920×1080 (--scale 1.5).
 * Tudo se cruza em 560 ms; textos, camadas e grão ficam por cima das cenas.
 */
export const CamadaExtraDocumentalProps = z.object({
  storyboardPath: z.string().optional(),
  storyboard: z.any().optional(),
  /** nitidez do 3D: 1 (padrão) ou 1.5 (1080p nativo, bem mais lento sem GPU) */
  sharpness: z.number().min(0.5).max(2).default(1),
  /** oculta textos (títulos, legendas, créditos, rótulos e textos internos de motion) para QA de contraste/zona segura */
  hideText: z.boolean().default(false),
});
type Props = z.input<typeof CamadaExtraDocumentalProps>;

export const calculateDocumentalMetadata: CalculateMetadataFunction<Props> = async ({ props }) => {
  let raw = props.storyboard;
  if (!raw && props.storyboardPath) raw = await fetch(staticFile(props.storyboardPath)).then((r) => r.json());
  if (!raw) throw new Error("Informe storyboardPath ou storyboard.");
  const sb = Documental.parse(raw);
  return { durationInFrames: msToFrames(sb.durationMs, sb.fps), fps: sb.fps, ...quadro(sb), props: { ...props, storyboard: sb } };
};

export const PASSAGEM_MS = 560;
/** no Short a troca é mais seca */
const PASSAGEM_SHORT_MS = 240;

const Cena: React.FC<{ s: DocSceneSpec; badge: DocumentalSpec["badge"] }> = ({ s, badge }) => {
  switch (s.sceneType) {
    case "photo": return <PhotoScene s={s} />;
    case "portrait": return <PortraitScene s={s} />;
    case "flyover": return <FlyoverScene s={s} />;
    case "page": return <PageScene s={s} />;
    case "globe": return <GlobeScene s={s} />;
    case "maquette": return <MaquetteScene s={s} />;
    case "sheet": return <SheetScene s={s} />;
    case "title_card": return <TitleCardScene s={s} badge={badge} />;
    case "motion": return <MotionScene s={s} />;
  }
};

const Legendas: React.FC<{ sb: DocumentalSpec }> = ({ sb }) => {
  const captions: Caption[] | null = useCaptions(sb.audio.captions);
  const ms = useMs();
  if (!captions) return null;
  if (sb.captionStyle === "padrao") return <DynamicCaptions captions={captions} emphasis={sb.emphasis} />;
  const vertical = sb.format === "vertical";
  return (
    <AbsoluteFill style={{ background: `linear-gradient(rgba(5,7,11,.86), rgba(5,7,11,.62) ${vertical ? 21 : 18}%, transparent ${vertical ? 33 : 34}%)` }}>
      <div style={{ position: "absolute", left: 40, right: 40, top: vertical ? 150 : 48, display: "flex", justifyContent: "center" }}>
        <TextoFalado ms={ms} caps={captions} destaque={sb.emphasis.map((e) => e.word)} corpo={vertical ? 58 : 50} max={vertical ? 6 : 9} largura={vertical ? 640 : 1100} />
      </div>
    </AbsoluteFill>
  );
};

const Quadro: React.FC<{ s: DocSceneSpec; badge: DocumentalSpec["badge"]; hideText: boolean }> = ({ s, badge, hideText }) => <AbsoluteFill><Cena s={s} badge={badge} />{s.reconstruction && !hideText && <Ilustracao />}</AbsoluteFill>;
export const duracaoEntrada = (e: NonNullable<DocSceneSpec["enter"]>) => e.durationMs ?? (e.type.startsWith("cobre:") ? 960 : 520);

/** cenas em sequência: cruzamento padrão, ou a passagem pedida em `enter` */
const Cenas: React.FC<{ sb: DocumentalSpec; ms: number; X: number; hideText: boolean }> = ({ sb, ms, X, hideText }) => {
  const j = sb.scenes.findIndex((s, i) => i > 0 && s.enter && Math.abs(ms - s.startMs) < duracaoEntrada(s.enter) / 2);
  const passa = j > 0 ? { s: sb.scenes[j], e: sb.scenes[j].enter!, d: duracaoEntrada(sb.scenes[j].enter!), t: ms - sb.scenes[j].startMs + duracaoEntrada(sb.scenes[j].enter!) / 2 } : null;
  if (passa && !passa.e.type.startsWith("cobre:"))
    return <Passagem t={passa.t} durMs={passa.d} tipo={passa.e.type as React.ComponentProps<typeof Passagem>["tipo"]} de={<Quadro s={sb.scenes[j - 1]} badge={sb.badge} hideText={hideText} />} para={<Quadro s={passa.s} badge={sb.badge} hideText={hideText} />} />;
  return (
    <>
      {sb.scenes.map((s, i) => {
        const prox = sb.scenes[i + 1];
        if (ms < s.startMs - (s.enter ? 0 : X) || (prox && ms >= s.endMs + (prox.enter ? 0 : X))) return null;
        const o = i === 0 || s.enter ? 1 : interpolate(ms, [s.startMs - X, s.startMs + X], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
        return <AbsoluteFill key={s.id} style={{ opacity: o }}><Quadro s={s} badge={sb.badge} hideText={hideText} /></AbsoluteFill>;
      })}
      {passa && <Transicao t={passa.t} durMs={passa.d} tipo={passa.e.type.slice(6) as TipoTransicao} cores={passa.e.colors} />}
    </>
  );
};

export const CamadaExtraDocumental: React.FC<Props> = ({ storyboard, sharpness = 1, hideText = false }) => {
  const sb = storyboard as DocumentalSpec;
  const ms = useMs();
  const short = sb.format === "vertical";
  const X = (short ? PASSAGEM_SHORT_MS : PASSAGEM_MS) / 2;
  return (
    <Sharpness.Provider value={sharpness}>
      <HideText.Provider value={hideText}>
        <AbsoluteFill data-hide-text={hideText ? "1" : undefined} style={{ background: "#05070B" }}>
          {hideText && (
            <style>{`[data-hide-text="1"] *:not([data-decorative="1"]) { color: transparent !important; text-shadow: none !important; -webkit-text-stroke-color: transparent !important; } [data-hide-text="1"] svg text:not([data-decorative="1"]) { fill: transparent !important; stroke: transparent !important; }`}</style>
          )}
          <Cenas sb={sb} ms={ms} X={X} hideText={hideText} />
          <Sobrepostas itens={sb.overlays.filter((o) => o.piece !== "Plantao")} />
          <Textos texts={sb.texts} />
          <Sobrepostas itens={sb.overlays.filter((o) => o.piece === "Plantao")} />
          <Camadas layers={sb.layers} scenes={sb.scenes} />
          <Grao />
          {/* capítulos entram e saem do preto: a junção fica invisível (o Short não: começa e emenda na imagem) */}
          {!short && <AbsoluteFill style={{ background: "#000", opacity: Math.max(interpolate(ms, [0, 260], [0.7, 0], { extrapolateRight: "clamp" }), interpolate(ms, [sb.durationMs - 420, sb.durationMs - 40], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" })) }} />}
          <Sequence from={msToFrames(sb.audio.delayMs, sb.fps)} layout="none">
            <Audio src={staticFile(sb.audio.narration)} />
            {sb.burnedCaptions && !hideText && <Legendas sb={sb} />}
          </Sequence>
          {sb.sfx.map((x, i) => <Sequence key={i} from={msToFrames(x.atMs, sb.fps)} layout="none"><Audio src={staticFile(`assets/sfx/${x.file}.mp3`)} volume={x.volume} /></Sequence>)}
          {sb.audio.ambience && <Audio src={staticFile(sb.audio.ambience)} />}
        </AbsoluteFill>
      </HideText.Provider>
    </Sharpness.Provider>
  );
};
