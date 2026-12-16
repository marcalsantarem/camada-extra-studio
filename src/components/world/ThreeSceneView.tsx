import { ThreeCanvas } from "@remotion/three";
import { useCurrentFrame, useVideoConfig } from "remotion";
import { NoToneMapping, PCFShadowMap } from "three";
import type { HostVariant, SfxCue, ThreeSceneSpec } from "../../schema/storyboard.types";
import { framesToMs } from "../../lib/time";
import { resolveColor } from "../../lib/color";
import { HostCharacter3D } from "../characters/HostSprite";
import { StickBeanCharacter } from "../characters/StickBeanCharacter";
import { PropWithFace } from "../characters/PropWithFace";
import { LandmarkObject, ShapeObject } from "./ShapeKit";
import { CameraRig, cameraAt, shakeAt } from "./CameraRig";
import { GagSign } from "./GagSign";
import { ParticleBurst } from "./ParticleBurst";
import { skyAt, StylizedSky } from "./StylizedSky";
import { StylizedSet } from "./StylizedSet";
import { SetDressing } from "./SetDressing";
import { LibraryModel } from "./LibraryModel";
import { TextPanel } from "./TextPanel";
import { SceneEnvironment, defaultHdri } from "./SceneEnvironment";
import { PostFX } from "./PostFX";

const IMPACT_SFX = new Set(["crash_car", "wood_splinter", "cannon_boom", "metal_clang", "vine_boom_soft", "sub_bass_drop"]);

/**
 * Cena 3D completa (sceneType "three_3d"). Deve ficar dentro de uma <Sequence from={startFrame}>.
 * Todos os keyframes do spec usam ms ABSOLUTOS do vídeo.
 */
export const ThreeSceneView: React.FC<{ scene: ThreeSceneSpec; sfx: SfxCue[]; defaultHostVariant?: HostVariant }> = ({
  scene,
  sfx,
  defaultHostVariant = "padrao",
}) => {
  const frame = useCurrentFrame();
  const { width, height, fps } = useVideoConfig();
  const ms = scene.startMs + framesToMs(frame, fps);
  const sky = skyAt(scene.sky, ms);
  const impacts = sfx.filter((c) => IMPACT_SFX.has(c.id) && c.atMs >= scene.startMs && c.atMs < scene.endMs).map((c) => c.atMs);
  const cam = cameraAt(scene.camera, ms, shakeAt(impacts, ms));

  return (
    <ThreeCanvas
      width={width}
      height={height}
      shadows={{ type: PCFShadowMap }}
      gl={{ antialias: false, toneMapping: NoToneMapping, preserveDrawingBuffer: true }}
      camera={{ fov: cam.fov, position: cam.position, near: 0.1, far: 400 }}
    >
      <CameraRig keys={scene.camera} ms={ms} impactsMs={impacts} />
      <StylizedSky state={sky} ms={ms} />
      <SceneEnvironment hdri={scene.hdri ?? defaultHdri(scene.sky[scene.sky.length - 1].preset, scene.setting)} />
      <StylizedSet setting={scene.setting} seed={scene.id} />
      {scene.dressing && <SetDressing setting={scene.setting} seed={scene.id} ms={ms} />}
      {scene.models.map((m) => (
        <LibraryModel key={m.id} model={m.model} position={m.position} rotationY={m.rotationY} scale={m.scale} height={m.height} moveTo={m.moveTo} moveFromMs={m.moveFromMs} moveToMs={m.moveToMs} ms={ms} />
      ))}
      {scene.labels.map((l, i) => (
        <TextPanel key={`label${i}`} {...l} />
      ))}
      {scene.props.map((p) => {
        if (p.type === "sign") return <GagSign key={p.id} spec={p} ms={ms} />;
        if (p.type === "face_prop") return <PropWithFace key={p.id} spec={p} ms={ms} />;
        if (p.type === "shape") return <ShapeObject key={p.id} spec={p} ms={ms} />;
        if (p.type === "landmark") return <LandmarkObject key={p.id} spec={p} ms={ms} />;
        return (
          <mesh key={p.id} position={p.position} rotation={[0, p.rotationY, 0]} castShadow receiveShadow>
            {p.shape === "box" && <boxGeometry args={p.size} />}
            {p.shape === "cylinder" && <cylinderGeometry args={[p.size[0] / 2, p.size[0] / 2, p.size[1], 24]} />}
            {p.shape === "cone" && <coneGeometry args={[p.size[0] / 2, p.size[1], 24]} />}
            {p.shape === "sphere" && <sphereGeometry args={[p.size[0] / 2, 24, 16]} />}
            <meshToonMaterial color={resolveColor(p.color)} />
          </mesh>
        );
      })}
      {scene.characters.map((c) =>
        c.species === "host" || c.hostVariant !== undefined ? (
          <HostCharacter3D
            key={c.id}
            spec={c}
            defaultVariant={defaultHostVariant}
            ms={ms}
            sceneStartMs={scene.startMs}
            sceneEndMs={scene.endMs}
            cameraPosition={cam.position}
          />
        ) : (
          <StickBeanCharacter key={c.id} spec={c} ms={ms} sceneStartMs={scene.startMs} sceneEndMs={scene.endMs} cameraPosition={cam.position} />
        ),
      )}
      {scene.particles.map((p, i) => (
        <ParticleBurst key={i} kind={p.kind} atMs={p.atMs} ms={ms} position={p.position} count={p.count} scale={p.scale} seed={`${scene.id}-${i}`} />
      ))}
      <PostFX look={scene.look} />
    </ThreeCanvas>
  );
};
