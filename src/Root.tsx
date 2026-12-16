import { Composition, Still } from "remotion";
import { Thumbnail, ThumbnailProps, calculateThumbnailMetadata } from "./compositions/Thumbnail";
import { CamadaExtraShort, CamadaExtraShortProps, calculateShortMetadata } from "./compositions/CamadaExtraShort";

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
  {/* Capas: npx tsx scripts/render_thumbnail.ts <slug> */}
  <Still
    id="Thumbnail"
    component={Thumbnail}
    schema={ThumbnailProps}
    calculateMetadata={calculateThumbnailMetadata}
    defaultProps={{ thumbPath: "episodes/projeto-pombo-25s/thumbnail.json", format: "16x9" as const }}
    width={1280}
    height={720}
  />
  </>
);
