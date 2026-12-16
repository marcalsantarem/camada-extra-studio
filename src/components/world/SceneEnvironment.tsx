import { useEffect, useState } from "react";
import { useThree } from "@react-three/fiber";
import { continueRender, delayRender, staticFile } from "remotion";
import { EquirectangularReflectionMapping, PMREMGenerator, type Texture } from "three";
import { EXRLoader } from "three/examples/jsm/loaders/EXRLoader.js";

const cache = new Map<string, Promise<Texture>>();

/**
 * Luz de ambiente por HDRI (Poly Haven, CC0, em assets/hdri). Ilumina e reflete nos modelos
 * da biblioteca (materiais PBR); o céu visível continua sendo o StylizedSky.
 */
export const SceneEnvironment: React.FC<{ hdri: string; intensity?: number; rotationY?: number }> = ({ hdri, intensity = 0.55, rotationY = 0 }) => {
  const { gl, scene } = useThree();
  const [handle] = useState(() => delayRender(`hdri ${hdri}`));
  useEffect(() => {
    const url = staticFile(`assets/hdri/${hdri}.exr`);
    if (!cache.has(url)) cache.set(url, new EXRLoader().loadAsync(url));
    let env: Texture | null = null;
    cache
      .get(url)!
      .then((tex) => {
        tex.mapping = EquirectangularReflectionMapping;
        const pm = new PMREMGenerator(gl);
        env = pm.fromEquirectangular(tex).texture;
        pm.dispose();
        scene.environment = env;
        scene.environmentIntensity = intensity;
        scene.environmentRotation.set(0, rotationY, 0);
        continueRender(handle);
      })
      .catch((e) => {
        console.error(e);
        continueRender(handle);
      });
    return () => {
      env?.dispose();
    };
  }, [hdri, gl, scene, handle, intensity, rotationY]);
  return null;
};

/** HDRI padrão por atmosfera/cenário quando a cena não escolhe um. */
export const defaultHdri = (preset: string, setting: string) => {
  if (setting === "workshop") return "workshop";
  if (setting === "stage") return "studio";
  if (preset === "night") return "night";
  if (preset === "sunset") return "sunset";
  if (preset === "storm") return "dawn";
  if (setting === "city_street" || setting === "gas_station") return "city";
  return "park";
};
