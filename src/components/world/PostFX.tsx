import { Bloom, BrightnessContrast, EffectComposer, HueSaturation, N8AO, SMAA, ToneMapping, Vignette } from "@react-three/postprocessing";
import { ToneMappingMode } from "postprocessing";

export interface LookSpec {
  bloom: number;
  ao: boolean;
  saturation: number;
  contrast: number;
  vignette: number;
}

/**
 * Acabamento de imagem das cenas 3D: oclusão de ambiente (contato e profundidade),
 * bloom nas luzes, cor mais viva e vinheta. Tone mapping "Neutral" preserva as cores
 * chapadas dos personagens Stick-Bean.
 */
export const PostFX: React.FC<{ look: LookSpec }> = ({ look }) => (
  <EffectComposer multisampling={0} enableNormalPass={false}>
    {look.ao ? <N8AO aoRadius={1.2} distanceFalloff={1} intensity={2.2} quality="low" halfRes /> : <></>}
    <Bloom mipmapBlur intensity={look.bloom} luminanceThreshold={0.82} luminanceSmoothing={0.2} />
    <HueSaturation saturation={look.saturation} />
    <BrightnessContrast contrast={look.contrast} />
    <ToneMapping mode={ToneMappingMode.NEUTRAL} />
    <Vignette offset={0.32} darkness={look.vignette} />
    <SMAA />
  </EffectComposer>
);
