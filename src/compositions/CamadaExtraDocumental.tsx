import type { Caption } from "@remotion/captions";
import { AbsoluteFill, Audio, type CalculateMetadataFunction, interpolate, Sequence, staticFile } from "remotion";
import { z } from "zod";
import { DynamicCaptions, useCaptions } from "../components/overlay/DynamicCaptions";
import { FlyoverScene, PageScene, PhotoScene, PortraitScene } from "../components/documental/fotos";
import { GlobeScene } from "../components/documental/globo";
import { MaquetteScene } from "../components/documental/MaquetteScene";
import { Sharpness, useMs } from "../components/documental/palco";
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
  }
};

const Legendas: React.FC<{ path: string; emphasis: DocumentalSpec["emphasis"] }> = ({ path, emphasis }) => {
  const captions: Caption[] | null = useCaptions(path);
  return captions ? <DynamicCaptions captions={captions} emphasis={emphasis} /> : null;
};

export const CamadaExtraDocumental: React.FC<Props> = ({ storyboard, sharpness = 1 }) => {
  const sb = storyboard as DocumentalSpec;
  const ms = useMs();
  const short = sb.format === "vertical";
  const X = (short ? PASSAGEM_SHORT_MS : PASSAGEM_MS) / 2;
  return (
    <Sharpness.Provider value={sharpness}>
      <AbsoluteFill style={{ background: "#05070B" }}>
        {sb.scenes.map((s, i) => {
          const ultima = i === sb.scenes.length - 1;
          if (ms < s.startMs - X || (!ultima && ms >= s.endMs + X)) return null;
          const o = i === 0 ? 1 : interpolate(ms, [s.startMs - X, s.startMs + X], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
          return <AbsoluteFill key={s.id} style={{ opacity: o }}><Cena s={s} badge={sb.badge} />{s.reconstruction && <Ilustracao />}</AbsoluteFill>;
        })}
        <Textos texts={sb.texts} />
        <Camadas layers={sb.layers} scenes={sb.scenes} />
        <Grao />
        {/* capítulos entram e saem do preto: a junção fica invisível (o Short não: começa e emenda na imagem) */}
        {!short && <AbsoluteFill style={{ background: "#000", opacity: Math.max(interpolate(ms, [0, 260], [0.7, 0], { extrapolateRight: "clamp" }), interpolate(ms, [sb.durationMs - 420, sb.durationMs - 40], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" })) }} />}
        <Sequence from={msToFrames(sb.audio.delayMs, sb.fps)} layout="none">
          <Audio src={staticFile(sb.audio.narration)} />
          {sb.burnedCaptions && <Legendas path={sb.audio.captions} emphasis={sb.emphasis} />}
        </Sequence>
        {sb.audio.ambience && <Audio src={staticFile(sb.audio.ambience)} />}
      </AbsoluteFill>
    </Sharpness.Provider>
  );
};
