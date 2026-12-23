import { Composition, Still } from "remotion";
import { Thumbnail, ThumbnailProps, calculateThumbnailMetadata } from "./compositions/Thumbnail";
import { CamadaExtraShort, CamadaExtraShortProps, calculateShortMetadata } from "./compositions/CamadaExtraShort";
import { CamadaExtraDocumental, CamadaExtraDocumentalProps, calculateDocumentalMetadata } from "./compositions/CamadaExtraDocumental";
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
