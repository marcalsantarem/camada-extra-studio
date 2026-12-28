import { useEffect, createContext, useContext, useMemo, useState } from "react";
import { cancelRender, continueRender, delayRender, random, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { ThreeCanvas } from "@remotion/three";
import { useThree } from "@react-three/fiber";
import { Bloom, BrightnessContrast, DepthOfField, EffectComposer, HueSaturation, SMAA, ToneMapping, Vignette } from "@react-three/postprocessing";
import { ToneMappingMode } from "postprocessing";
import * as THREE from "three";
import { fontsReady } from "../../theme/tokens";
import type { Cam, V3 } from "../../lib/globo";

/** nitidez do 3D (pixels por pixel do quadro 1280×720): 1 = rascunho/padrão; 1.5 = 1080p nativo, ~2,5× mais lento. */
export const Sharpness = createContext(1);
/** quando true, oculta todos os textos para medir contraste WCAG e zona segura por diferença de render */
export const HideText = createContext(false);
export const useHideText = () => useContext(HideText);
/** tempo do capítulo em ms */
export const useMs = () => (useCurrentFrame() / useVideoConfig().fps) * 1000;

/** Short derivado (720×1280) */
export const useVertical = () => { const { width, height } = useVideoConfig(); return height > width; };

const cache = new Map<string, Promise<THREE.Texture>>();
export function useTexture(file: string | undefined) {
  const [t, setT] = useState<THREE.Texture | null>(null);
  const [h] = useState(() => (file ? delayRender("textura " + file) : 0));
  useEffect(() => {
    if (!file) return;
    if (!cache.has(file))
      cache.set(file, new THREE.TextureLoader().loadAsync(staticFile(file)).then((x) => {
        x.colorSpace = THREE.SRGBColorSpace;
        x.anisotropy = 8;
        return x;
      }));
    cache.get(file)!.then((x) => { setT(x); continueRender(h); }).catch(() => cancelRender(new Error(`não carregou ${file}`)));
  }, [file, h]);
  return t;
}
export const aspectOf = (t: THREE.Texture) => (t.image as { width: number }).width / (t.image as { height: number }).height;

export function canvasTexture(draw: (g: CanvasRenderingContext2D, w: number, h: number) => void, w: number, h: number) {
  const c = document.createElement("canvas");
  c.width = w;
  c.height = h;
  draw(c.getContext("2d")!, w, h);
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace;
  t.anisotropy = 8;
  return t;
}

/** as fontes precisam estar prontas antes de desenhar texto em canvas */
export function useFonts() {
  const [ok, set] = useState(false);
  const [h] = useState(() => delayRender("fontes"));
  useEffect(() => { fontsReady().then(() => { set(true); continueRender(h); }); }, [h]);
  return ok;
}

const Rig: React.FC<Cam & { near?: number }> = ({ p, t, fov = 32, up = [0, 1, 0], near = 0.1 }) => {
  const cam = useThree((s) => s.camera) as THREE.PerspectiveCamera;
  cam.fov = fov; cam.near = near; cam.far = 200; cam.up.set(...up); cam.position.set(...p); cam.lookAt(...t); cam.updateProjectionMatrix(); cam.updateMatrixWorld();
  return null;
};
/** canvas 3D com acabamento de cinema: foco seletivo, brilho, contraste e vinheta. `alpha` = camada transparente por cima de outra. */
export const View: React.FC<Cam & { children: React.ReactNode; alpha?: boolean; near?: number; bloom?: number; focus?: V3; blur?: number }> = ({ children, alpha, near, bloom = 0.5, focus, blur = 0, ...cam }) => {
  const fd = Math.hypot(cam.p[0] - (focus ?? cam.t)[0], cam.p[1] - (focus ?? cam.t)[1], cam.p[2] - (focus ?? cam.t)[2]);
  const { width, height } = useVideoConfig();
  const dpr = useContext(Sharpness);
  return (
    <ThreeCanvas width={width} height={height} dpr={dpr} shadows={{ type: THREE.PCFShadowMap }} gl={{ antialias: !!alpha, alpha: !!alpha, toneMapping: THREE.NoToneMapping, preserveDrawingBuffer: true }} style={{ position: "absolute", inset: 0 }}>
      <Rig {...cam} near={near} />
      {children}
      {!alpha && (
        <EffectComposer multisampling={0} enableNormalPass={false}>
          {blur > 0 ? <DepthOfField worldFocusDistance={fd} worldFocusRange={fd * 0.34} bokehScale={blur} resolutionScale={0.5} /> : <></>}
          <Bloom mipmapBlur intensity={bloom} luminanceThreshold={0.62} luminanceSmoothing={0.35} />
          <HueSaturation saturation={-0.14} /><BrightnessContrast contrast={0.07} />
          <ToneMapping mode={ToneMappingMode.ACES_FILMIC} /><Vignette offset={0.28} darkness={0.55} /><SMAA />
        </EffectComposer>
      )}
    </ThreeCanvas>
  );
};

/** pedestal de museu: fundo escuro, foco de luz com feixe visível, poeira no ar */
export const Pedestal: React.FC<{ children: React.ReactNode; r?: number; top?: string; box?: V3; key_?: string; keyI?: number; rim?: string; amb?: number; focus?: V3; ang?: number; lr?: number; feixe?: number; fundo?: string; vazio?: boolean }> = ({ vazio = false, children, r = 3.2, top = "#3B4A35", box, key_ = "#FFE2B8", keyI = 1, rim = "#A9BEDC", amb = 0.55, focus = [0, 0.6, 0], ang = 0.52, lr, feixe = 0.16, fundo = "#0E131B" }) => {
  const tgt = useMemo(() => { const o = new THREE.Object3D(); o.position.set(...focus); o.updateMatrixWorld(); return o; }, [focus[0], focus[1], focus[2]]);
  const R = lr ?? (box ? Math.max(box[0], box[2]) / 2 : r);
  return (
    <>
      <color attach="background" args={[fundo]} />
      <fog attach="fog" args={[fundo, R * 2.4 + 6, R * 5 + 13]} />
      <hemisphereLight args={["#8FA6C8", "#1A1410", amb]} />
      <primitive object={tgt} />
      <spotLight target={tgt} position={[focus[0] - R * 1.1, focus[1] + R * 2.6 + 2, focus[2] + R * 1.5]} angle={ang} penumbra={0.85} decay={0} intensity={7.2 * keyI} color={key_} castShadow shadow-mapSize={[2048, 2048]} shadow-bias={-0.0006} shadow-radius={5} />
      <directionalLight position={[focus[0] + R * 1.4, focus[1] + R, focus[2] - R * 2]} intensity={rim === "#A9BEDC" ? 2.0 : 2.6} color={rim} />
      {!vazio && <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, -0.5, 0]} receiveShadow><planeGeometry args={[120, 120]} /><meshLambertMaterial color="#262C36" /></mesh>}
      {vazio ? null : box ? (
        <>
          <mesh position={[0, -0.25, 0]} receiveShadow castShadow><boxGeometry args={[box[0], 0.5, box[2]]} /><meshStandardMaterial color="#333B47" roughness={0.6} /></mesh>
          <mesh position={[0, 0.005, 0]} receiveShadow><boxGeometry args={[box[0] - 0.12, 0.03, box[2] - 0.12]} /><meshStandardMaterial color={top} roughness={0.95} /></mesh>
        </>
      ) : (
        <>
          <mesh position={[0, -0.25, 0]} receiveShadow castShadow><cylinderGeometry args={[r, r + 0.08, 0.5, 72]} /><meshStandardMaterial color="#333B47" roughness={0.6} /></mesh>
          <mesh position={[0, -0.02, 0]}><cylinderGeometry args={[r + 0.012, r + 0.012, 0.03, 72]} /><meshBasicMaterial color="#8E2B2B" /></mesh>
          <mesh position={[0, 0.0, 0]} receiveShadow><cylinderGeometry args={[r - 0.06, r - 0.06, 0.04, 72]} /><meshStandardMaterial color={top} roughness={0.95} /></mesh>
        </>
      )}
      {feixe > 0 && <Feixe from={[focus[0] - R * 1.1, focus[1] + R * 2.6 + 2, focus[2] + R * 0.2]} to={[focus[0], -0.4, focus[2]]} r={R * 1.15} o={feixe * Math.min(1, keyI)} color={key_} />}
      <Poeira c={focus} s={R * 1.5} o={0.5 * Math.min(1, keyI)} />
      {children}
    </>
  );
};
const Feixe: React.FC<{ from: V3; to: V3; r: number; o: number; color: string }> = ({ from, to, r, o, color }) => {
  const m = useMemo(() => new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending, uniforms: { c: { value: new THREE.Color(color) }, o: { value: o } }, vertexShader: "varying vec2 u;varying vec3 n;varying vec3 v;void main(){u=uv;n=normalize(normalMatrix*normal);vec4 q=modelViewMatrix*vec4(position,1.);v=normalize(-q.xyz);gl_Position=projectionMatrix*q;}", fragmentShader: "uniform vec3 c;uniform float o;varying vec2 u;varying vec3 n;varying vec3 v;void main(){float e=pow(abs(dot(n,v)),1.7);gl_FragColor=vec4(c,1.)*o*2.1*e*smoothstep(0.,.35,u.y)*(.35+.65*u.y);}" }), []);
  m.uniforms.o.value = o; m.uniforms.c.value.set(color);
  const a = new THREE.Vector3(...from), b = new THREE.Vector3(...to), d = a.clone().sub(b), q = new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 1, 0), d.clone().normalize());
  return <mesh position={a.clone().add(b).multiplyScalar(0.5)} quaternion={q} material={m} renderOrder={20}><cylinderGeometry args={[r * 0.12, r, d.length(), 64, 1, true]} /></mesh>;
};
const Poeira: React.FC<{ c: V3; s: number; o: number }> = ({ c, s, o }) => {
  const ms = useMs();
  const g = useMemo(() => { const a: number[] = []; for (let i = 0; i < 170; i++) a.push((random("a" + i) - 0.5) * 2, random("b" + i) * 1.5, (random("c" + i) - 0.5) * 2); return new THREE.BufferGeometry().setAttribute("position", new THREE.Float32BufferAttribute(a, 3)); }, []);
  const t = useMemo(() => canvasTexture((x, w) => { const q = x.createRadialGradient(w / 2, w / 2, 0, w / 2, w / 2, w / 2); q.addColorStop(0, "rgba(255,240,215,1)"); q.addColorStop(1, "rgba(255,240,215,0)"); x.fillStyle = q; x.fillRect(0, 0, w, w); }, 32, 32), []);
  return <points geometry={g} position={[c[0] + Math.sin(ms / 5200) * 0.25, c[1] - 0.6 + ms / 42000, c[2] + Math.cos(ms / 6100) * 0.2]} scale={s} rotation={[0, ms / 60000, 0]}><pointsMaterial map={t} size={0.034} transparent opacity={o} depthWrite={false} blending={THREE.AdditiveBlending} /></points>;
};
