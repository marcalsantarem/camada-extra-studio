import { Composition } from "remotion";
import { CamadaExtraShort, CamadaExtraShortProps, calculateShortMetadata } from "./compositions/CamadaExtraShort";

/**
 * Renderizar um episódio:
 *   npx remotion render src/index.ts CamadaExtraShort out/<slug>.mp4 --props='{"storyboardPath":"episodes/<slug>/storyboard.json"}'
 */
export const RemotionRoot: React.FC = () => (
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
);
