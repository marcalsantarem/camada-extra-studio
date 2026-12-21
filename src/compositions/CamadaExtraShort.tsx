import type { Caption } from "@remotion/captions";
import { useMemo } from "react";
import { AbsoluteFill, Audio, type CalculateMetadataFunction, Sequence, staticFile, useVideoConfig } from "remotion";
import { z } from "zod";
import { Storyboard, type StoryboardSpec } from "../schema/storyboard.types";
import { formats } from "../theme/safeZones";
import { colors } from "../theme/tokens";
import { msToFrames } from "../lib/time";
import { ThreeSceneView } from "../components/world/ThreeSceneView";
import { ArchivalBRollScene } from "../components/broll/ArchivalBRollScene";
import { LayerWipeTransition, WhipTransition } from "../components/broll/LayerWipeTransition";
import { FlashTransition, RewindTransition, SceneEdge, ZoomTransition, transitionFrames } from "../components/broll/EdgeTransitions";
import { MotionGraphics } from "../components/overlay/MotionGraphics";
import { DynamicCaptions, useCaptions } from "../components/overlay/DynamicCaptions";
import { EditorialBadge } from "../components/overlay/EditorialBadge";
import { BrandOutroCard, BrandWatermark } from "../components/overlay/BrandSignature";
import { ScoreboardHUD } from "../components/overlay/ScoreboardHUD";
import { StampOverlay } from "../components/overlay/StampOverlay";
import { LayoutDebugOverlay, SafeZoneDebugOverlay } from "../components/overlay/SafeZoneDebugOverlay";
import { resolveLayout } from "../layout/occupancy";
import { assignBiomes } from "../components/world/biomes";

export const CamadaExtraShortProps = z.object({
  /** Caminho do storyboard.json relativo a public/ (ex.: episodes/<slug>/storyboard.json). */
  storyboardPath: z.string().optional(),
  /** Ou o storyboard inline (preenchido por calculateMetadata a partir do path). */
  storyboard: z.any().optional(),
});
export type CamadaExtraShortProps = z.infer<typeof CamadaExtraShortProps>;

export const calculateShortMetadata: CalculateMetadataFunction<CamadaExtraShortProps> = async ({ props }) => {
  let raw = props.storyboard;
  if (!raw && props.storyboardPath) raw = await fetch(staticFile(props.storyboardPath)).then((r) => r.json());
  if (!raw) throw new Error("Informe storyboardPath ou storyboard.");
  const parsed = Storyboard.parse(raw);
  // cenas abertas sem bioma: o motor escolhe pelo assunto (nota, fala da cena, título, marcos)
  let caps: Caption[] = [];
  try {
    caps = await fetch(staticFile(parsed.audio.captions)).then((r) => r.json());
  } catch {
    caps = [];
  }
  const sb = assignBiomes(parsed, caps).storyboard;
  const dims = formats[sb.format];
  return {
    durationInFrames: msToFrames(sb.durationMs, sb.fps),
    fps: sb.fps,
    width: dims.width,
    height: dims.height,
    props: { ...props, storyboard: sb },
  };
};

/** Intervalos com fala (para abaixar a trilha sob a voz — ducking). */
function speechIntervals(captions: Caption[], gapMs = 350) {
  const out: [number, number][] = [];
  for (const c of captions) {
    const last = out[out.length - 1];
    if (last && c.startMs - last[1] <= gapMs) last[1] = Math.max(last[1], c.endMs);
    else out.push([c.startMs, c.endMs]);
  }
  return out;
}

const Bgm: React.FC<{ sb: StoryboardSpec; captions: Caption[] }> = ({ sb, captions }) => {
  const { fps } = useVideoConfig();
  const intervals = useMemo(() => speechIntervals(captions), [captions]);
  if (!sb.audio.bgm) return null;
  const base = sb.audio.bgm.volume;
  return (
    <Audio
      src={staticFile(`assets/bgm/${sb.audio.bgm.id}.mp3`)}
      loop
      volume={(f) => {
        const ms = (f / fps) * 1000;
        // distância até a fala mais próxima → rampa de 250ms
        let d = Infinity;
        for (const [a, b] of intervals) {
          if (ms >= a && ms <= b) {
            d = 0;
            break;
          }
          d = Math.min(d, Math.abs(ms - a), Math.abs(ms - b));
        }
        const duck = 0.35 + 0.65 * Math.min(1, d / 250);
        const fadeOut = Math.min(1, (sb.durationMs - ms) / 800);
        const fadeIn = Math.min(1, ms / 300);
        return base * duck * Math.max(0, fadeOut) * fadeIn;
      }}
    />
  );
};

export const CamadaExtraShort: React.FC<CamadaExtraShortProps> = ({ storyboard }) => {
  const sb = storyboard as StoryboardSpec;
  const { fps } = useVideoConfig();
  const captions = useCaptions(sb.audio.captions);
  // gráficos, carimbos e legenda desviam dos personagens e uns dos outros (ver src/layout/occupancy.ts)
  const layout = useMemo(
    () =>
      sb.autoLayout
        ? resolveLayout(sb)
        : { ...resolveLayout(sb), graphics: sb.graphics, stamps: sb.stamps, captionSlots: [], hostHide: [], topHide: [] },
    [sb],
  );

  return (
    <AbsoluteFill style={{ backgroundColor: colors.background }}>
      {sb.scenes.map((scene, i) => {
        const from = msToFrames(scene.startMs, fps);
        const dur = msToFrames(scene.endMs, fps) - from;
        const next = sb.scenes[i + 1];
        return (
          <Sequence key={scene.id} from={from} durationInFrames={dur} name={`${scene.sceneType}:${scene.id}`}>
            <SceneEdge inKind={i > 0 ? scene.transitionIn : undefined} outKind={next?.transitionIn} durationInFrames={dur}>
              {scene.sceneType === "three_3d" ? (
                <ThreeSceneView scene={scene} sfx={sb.sfx} defaultHostVariant={sb.hostVariant} />
              ) : (
                <ArchivalBRollScene
                  scene={scene}
                  hostHide={layout.hostHide.filter((h) => h.sceneId === scene.id)}
                  labelHide={layout.topHide.filter((h) => h.what === "label" && h.sceneId === scene.id)}
                />
              )}
            </SceneEdge>
          </Sequence>
        );
      })}

      {/* transições centradas no ponto de troca */}
      {sb.scenes.map((scene, i) => {
        if (i === 0 || scene.transitionIn === "cut") return null;
        const kind = scene.transitionIn;
        const n = transitionFrames[kind];
        const at = msToFrames(scene.startMs, fps);
        return (
          <Sequence key={`tr-${scene.id}`} from={at - Math.floor(n / 2)} durationInFrames={n} name={`transição:${kind}`}>
            {kind === "layer_wipe" ? (
              <LayerWipeTransition durationInFrames={n} />
            ) : kind === "rewind" ? (
              <RewindTransition durationInFrames={n} label={scene.transitionLabel} />
            ) : kind === "zoom" ? (
              <ZoomTransition durationInFrames={n} />
            ) : kind === "flash" ? (
              <FlashTransition durationInFrames={n} />
            ) : (
              <WhipTransition durationInFrames={n} />
            )}
          </Sequence>
        );
      })}

      {sb.badgeVisible && <EditorialBadge badge={sb.badge} hide={layout.topHide.filter((h) => h.what === "badge")} />}
      {sb.brandWatermark && <BrandWatermark />}
      {layout.stamps.length > 0 && <StampOverlay stamps={layout.stamps} sceneEnds={sb.scenes.map((s) => s.endMs)} />}
      {sb.scoreboard && <ScoreboardHUD spec={sb.scoreboard} />}
      {layout.graphics.length > 0 && <MotionGraphics graphics={layout.graphics} />}
      {captions && <DynamicCaptions captions={captions} emphasis={sb.emphasis} slots={layout.captionSlots} />}
      {sb.brandOutro && (
        <BrandOutroCard totalDurationMs={sb.durationMs} durationMs={sb.brandOutro.durationMs} tagline={sb.brandOutro.tagline} />
      )}
      {sb.debugSafeZones && <SafeZoneDebugOverlay />}
      {sb.debugSafeZones && <LayoutDebugOverlay boxes={layout.debug} />}

      {/* áudio */}
      <Audio src={staticFile(sb.audio.narration)} />
      {captions && <Bgm sb={sb} captions={captions} />}
      {sb.sfx.map((cue, i) => (
        <Sequence key={`sfx-${i}`} from={msToFrames(cue.atMs, fps)} name={`sfx:${cue.id}`} layout="none">
          <Audio src={staticFile(`assets/sfx/${cue.id}.mp3`)} volume={cue.volume} />
        </Sequence>
      ))}
    </AbsoluteFill>
  );
};
