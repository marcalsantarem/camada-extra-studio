import { useEffect, useMemo, useState } from "react";
import { continueRender, delayRender, staticFile } from "remotion";
import type { Group, Mesh, MeshStandardMaterial, Object3D } from "three";
import { GLTFLoader, type GLTF } from "three/examples/jsm/loaders/GLTFLoader.js";
import { MeshoptDecoder } from "three/examples/jsm/libs/meshopt_decoder.module.js";
import { clone as cloneSkinned } from "three/examples/jsm/utils/SkeletonUtils.js";
import { getModel } from "../../lib/modelCatalog";
import { clamp01, easings, lerp3 } from "../../lib/time";

/**
 * Paleta do canal aplicada por nome de material (Kenney usa tons pastel/água que destoam
 * do Camada Extra). Mantém a biblioteca coerente: verdes de folha reais, madeira quente, metal neutro.
 */
export const MATERIAL_PALETTE: Record<string, string> = {
  leafsGreen: "#4E8F2F", leafsDark: "#3B6B27", grass: "#5E9A3A", plant: "#4E8F2F", leafsFall: "#D9822B",
  woodBark: "#6B4A33", woodBarkDark: "#4E3626", wood: "#B5793F", woodDark: "#8A5A30", woodInner: "#E8C99A", woodBirch: "#EFE6D6",
  dirt: "#7A5A3C", stone: "#9C9A93", stoneDark: "#7C7A74", rock: "#8E8A82", rockTrack: "#8E8A82",
  metal: "#C9CDD3", metalDark: "#6B7280", metalMedium: "#9CA3AF", metalLight: "#E5E7EB", metalRed: "#D24B3E",
  carpet: "#C0574F", carpetWhite: "#EDE7DC", carpetDarker: "#8E3B36", carpetBlue: "#4E79B7", colorRed: "#D9443A",
};

const loader = new GLTFLoader().setMeshoptDecoder(MeshoptDecoder);
const cache = new Map<string, Promise<GLTF>>();
const load = (url: string) => {
  if (!cache.has(url)) cache.set(url, loader.loadAsync(url));
  return cache.get(url)!;
};

export interface LibraryModelProps {
  /** id do catálogo, ex.: "lp.taxi", "furn.desk" */
  model: string;
  position: [number, number, number];
  rotationY?: number;
  /** escala uniforme; ignorada se `height` for dado */
  scale?: number;
  /** altura final em metros (escala calculada pelo tamanho real do modelo) */
  height?: number;
  moveTo?: [number, number, number];
  moveFromMs?: number;
  moveToMs?: number;
  ms?: number;
  castShadow?: boolean;
}

/**
 * Modelo da biblioteca CC0 (assets/models). Apoiado no chão (minY → 0) e centrado em x/z.
 * Segura o render (delayRender) até o .glb carregar, então todo quadro sai completo.
 */
export const LibraryModel: React.FC<LibraryModelProps> = ({
  model,
  position,
  rotationY = 0,
  scale,
  height,
  moveTo,
  moveFromMs = 0,
  moveToMs = 0,
  ms = 0,
  castShadow = true,
}) => {
  const entry = getModel(model);
  const [gltf, setGltf] = useState<GLTF | null>(null);
  const [handle] = useState(() => delayRender(`modelo ${model}`));
  useEffect(() => {
    load(staticFile(entry.file))
      .then((g) => {
        setGltf(g);
        continueRender(handle);
      })
      .catch((e) => {
        console.error(e);
        continueRender(handle);
      });
  }, [entry.file, handle]);

  const object = useMemo(() => {
    if (!gltf) return null;
    const o: Object3D = entry.animated ? cloneSkinned(gltf.scene) : gltf.scene.clone(true);
    o.traverse((c) => {
      const m = c as Mesh;
      if (m.isMesh) {
        m.castShadow = castShadow;
        m.receiveShadow = true;
        const mat = m.material as MeshStandardMaterial;
        const tone = mat && MATERIAL_PALETTE[mat.name];
        if (tone && !mat.map) {
          const c = mat.clone();
          c.color.set(tone);
          c.roughness = Math.max(0.55, c.roughness ?? 1);
          c.metalness = Math.min(0.2, c.metalness ?? 0);
          m.material = c;
        }
      }
    });
    return o;
  }, [gltf, entry.animated, castShadow]);

  const s = height ? height / Math.max(0.001, entry.size[1]) : (scale ?? 1);
  const k = moveTo && moveToMs > moveFromMs ? easings.inOut(clamp01((ms - moveFromMs) / (moveToMs - moveFromMs))) : 0;
  const pos = moveTo ? lerp3(position, moveTo, k) : position;
  if (!object) return null;
  return (
    <group position={pos} rotation={[0, rotationY, 0]} scale={s}>
      <primitive object={object as Group} position={[-entry.center[0], -entry.minY, -entry.center[1]]} />
    </group>
  );
};
