import { Composition, Still } from "remotion";
import { Thumbnail, ThumbnailProps, calculateThumbnailMetadata } from "./compositions/Thumbnail";
import { CamadaExtraShort, CamadaExtraShortProps, calculateShortMetadata } from "./compositions/CamadaExtraShort";
import { CamadaExtraDocumental, CamadaExtraDocumentalProps, calculateDocumentalMetadata } from "./compositions/CamadaExtraDocumental";
import { legendasDe, MotionCabo, MotionMinuto } from "./compositions/MotionVideos";
import { MotionEliza, MotionFarol, MotionInvasores, MotionZanzibar, QUADROS_SHORT } from "./compositions/MotionShorts";
import { MotionVitrine4, VITRINE4 } from "./compositions/MotionVitrine4";
import { MotionVitrine3, VITRINE3 } from "./compositions/MotionVitrine3";
import { QuizCapa, QuizCapaProps } from "./compositions/QuizCapa";
import { MotionVitrineQuiz, MotionVitrineQuizFormatos, VITRINE_QUIZ, VITRINE_QUIZ_FORMATOS } from "./compositions/MotionVitrineQuiz";
import { MotionVitrine, VITRINE } from "./compositions/MotionVitrine";

/**
 * Renderizar um episódio:
 *   npx remotion render src/index.ts CamadaExtraShort out/<slug>.mp4 --props='{"storyboardPath":"episodes/<slug>/storyboard.json"}'
 */
export const RemotionRoot: React.FC = () => (
  <>
  <Composition
    id="CamadaExtraShort"
    component={CamadaExtraShort}
    schema={CamadaExtraShortProps}
    calculateMetadata={calculateShortMetadata}
    defaultProps={{ storyboardPath: "episodes/smoke-test/storyboard.json" }}
    // valores substituídos por calculateMetadata
    durationInFrames={30}
    fps={30}
    width={1080}
    height={1920}
  />
  {/* Capítulo de vídeo longo no estilo documental: npm run render <slug>-cNN (o render.ts escolhe a composição pelo "formato") */}
  <Composition
    id="CamadaExtraDocumental"
    component={CamadaExtraDocumental}
    schema={CamadaExtraDocumentalProps}
    calculateMetadata={calculateDocumentalMetadata}
    defaultProps={{ storyboardPath: "episodes/exemplo-documental/storyboard.json", sharpness: 1 }}
    durationInFrames={30}
    fps={30}
    width={1280}
    height={720}
  />
  {/* Amostra dos motion graphics 2D (docs/motion-graphics.md) */}
  <Composition id="MotionVitrine" component={MotionVitrine} {...VITRINE} />
  <Composition id="MotionVitrine3" component={MotionVitrine3} durationInFrames={VITRINE3} fps={30} width={1280} height={720} />
  <Composition id="MotionVitrine4" component={MotionVitrine4} durationInFrames={VITRINE4} fps={30} width={1280} height={720} />
  <Composition id="MotionVitrine3V" component={MotionVitrine3} durationInFrames={VITRINE3} fps={30} width={720} height={1280} />
  <Composition id="MotionVitrine4V" component={MotionVitrine4} durationInFrames={VITRINE4} fps={30} width={720} height={1280} />
  <Composition id="MotionVitrineQuiz" component={MotionVitrineQuiz} durationInFrames={VITRINE_QUIZ} fps={30} width={720} height={1280} />
  {/* Capa da série CAMADA QUIZ: npx tsx scripts/render_thumbnail.ts <slug>, com "serie": "quiz" no thumbnail.json */}
  <Still id="QuizCapa" component={QuizCapa} schema={QuizCapaProps} defaultProps={{ numero: 1, frase: "Você consegue acertar todas?", estilo: "logo" as const }} width={1080} height={1920} />
  <Composition id="MotionVitrineQuizFormatos" component={MotionVitrineQuizFormatos} durationInFrames={VITRINE_QUIZ_FORMATOS} fps={30} width={720} height={1280} />
  <Composition id="MotionZanzibar" component={MotionZanzibar} calculateMetadata={legendasDe("motion-zanzibar")} durationInFrames={QUADROS_SHORT} fps={30} width={720} height={1280} />
  <Composition id="MotionFarol" component={MotionFarol} calculateMetadata={legendasDe("motion-farol")} durationInFrames={QUADROS_SHORT} fps={30} width={720} height={1280} />
  <Composition id="MotionEliza" component={MotionEliza} calculateMetadata={legendasDe("motion-eliza")} durationInFrames={QUADROS_SHORT} fps={30} width={720} height={1280} />
  <Composition id="MotionInvasores" component={MotionInvasores} calculateMetadata={legendasDe("motion-invasores")} durationInFrames={QUADROS_SHORT} fps={30} width={720} height={1280} />
  <Composition id="MotionMinuto" component={MotionMinuto} calculateMetadata={legendasDe("motion-minuto")} defaultProps={{}} durationInFrames={1800} fps={30} width={720} height={1280} />
  <Composition id="MotionCabo" component={MotionCabo} calculateMetadata={legendasDe("motion-cabo")} defaultProps={{}} durationInFrames={3600} fps={30} width={1280} height={720} />
  {/* Capas: npx tsx scripts/render_thumbnail.ts <slug> */}
  <Still
    id="Thumbnail"
    component={Thumbnail}
    schema={ThumbnailProps}
    calculateMetadata={calculateThumbnailMetadata}
    defaultProps={{ format: "16x9" as const }}
    width={1280}
    height={720}
  />
  </>
);
