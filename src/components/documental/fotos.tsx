import { useMemo } from "react";
import { AbsoluteFill, Img, OffthreadVideo, Sequence, staticFile, useVideoConfig } from "remotion";
import * as THREE from "three";
import { mix, mix3, prog, span, type V3 } from "../../lib/globo";
import { sourceLine } from "../../lib/sourceSite";
import type { SceneOf } from "../../schema/documental.types";
import type { Credit } from "../../schema/storyboard.types";
import { colors, fonts } from "../../theme/tokens";
import { Aviao } from "./objetos";
import { aspectOf, useHideText, useMs, useTexture, useVertical, View } from "./palco";

const PRETO = "#05070B";
/** movimento da cena, com folga para continuar durante a passagem de uma cena para outra */
const useK = (s: { startMs: number; endMs: number }) => prog(useMs(), s.startMs - 300, s.endMs + 300);

/** escurece rodapé e bordas: o texto fica legível sem caixa */
const Sombra: React.FC<{ k: number }> = ({ k }) => useVertical() ? (
  <AbsoluteFill style={{ background: "linear-gradient(to top, rgba(5,7,11,.8) 0%, rgba(5,7,11,.45) 30%, rgba(5,7,11,0) 52%), linear-gradient(to bottom, rgba(5,7,11,.82) 0%, rgba(5,7,11,.55) 18%, rgba(5,7,11,0) 34%)" }} />
) : (
  <>
    <AbsoluteFill style={{ background: "linear-gradient(to top, rgba(5,7,11,.82) 0%, rgba(5,7,11,.34) 24%, rgba(5,7,11,0) 46%), linear-gradient(to bottom, rgba(5,7,11,.5) 0%, rgba(5,7,11,0) 16%)" }} />
    <AbsoluteFill style={{ background: `radial-gradient(ellipse 85% 90% at ${mix(42, 58, k)}% 46%, rgba(5,7,11,0) 40%, rgba(5,7,11,.62) 100%)` }} />
  </>
);
export const Credito: React.FC<{ c: Credit }> = ({ c }) => {
  const vertical = useVertical();
  if (useHideText()) return null;
  return (
    <div style={{ position: "absolute", ...(vertical ? { left: 40, top: 108 } : { left: 28, top: 22 }), fontFamily: fonts.mono, fontWeight: 600, fontSize: 13, color: colors.surface, opacity: 0.6, textShadow: "0 0 5px #000,0 1px 3px #000" }}>{sourceLine(c)}</div>
  );
};

const LOOK: Record<SceneOf<"photo">["look"], { filter: string; grade?: string; blend?: React.CSSProperties["mixBlendMode"] }> = {
  natural: { filter: "saturate(.82) contrast(1.1) brightness(.8)" },
  vivo: { filter: "saturate(1.3) contrast(1.08) brightness(.9)" }, // quando a fala aponta uma cor da foto
  claro: { filter: "saturate(.95) contrast(1.06) brightness(1.14)" }, // padrão dos Shorts tirados de um longo: foto legível no celular
  escuro: { filter: "saturate(.8) contrast(1.18) brightness(.64)" },
  noite: { filter: "brightness(.5) saturate(.55) contrast(1.3)", grade: "linear-gradient(to bottom, rgba(14,18,44,.55), rgba(190,88,40,.28) 75%, rgba(5,7,11,.4))" },
  /** duotone direcionado: sombras em carvão quente, médios em azul da paleta, luzes limpas */
  noite_duotone: {
    filter: "grayscale(1) contrast(1.32) brightness(.78)",
    grade: "linear-gradient(160deg, rgba(18,32,68,.58) 0%, rgba(36,92,164,.36) 48%, rgba(28,22,18,.68) 100%)",
    blend: "color",
  },
  sepia: { filter: "sepia(.25) contrast(1.15) brightness(.72)" },
  contraste: { filter: "contrast(1.75) brightness(.92) saturate(.62) sepia(.18)" },
};

/** foto, ou o filme do inventário tocando desde a entrada da cena */
const Imagem: React.FC<{ s: SceneOf<"photo">; style: React.CSSProperties }> = ({ s, style }) => {
  const { fps } = useVideoConfig();
  if (!s.video) return <Img src={staticFile(s.image)} style={style} />;
  return (
    <Sequence from={Math.max(0, Math.round(((s.startMs - 300) / 1000) * fps))} layout="none">
      <OffthreadVideo src={staticFile(s.video.src)} muted trimBefore={Math.round(s.video.fromSec * fps)} playbackRate={s.video.playbackRate} style={style} />
    </Sequence>
  );
};

export const PhotoScene: React.FC<{ s: SceneOf<"photo"> }> = ({ s }) => {
  const k = useK(s);
  const { filter, grade, blend } = LOOK[s.look];
  const x = mix(s.from.x, s.to.x, k) * 100;
  const y = mix(s.from.y, s.to.y, k) * 100;
  const z = mix(s.from.scale, s.to.scale, k);
  const src = staticFile(s.image);
  const vertical = useVertical();
  return (
    <AbsoluteFill style={{ background: PRETO, overflow: "hidden" }}>
      {s.layout === "full" ? (
        <Imagem s={s} style={{ width: "100%", height: "100%", objectFit: "cover", objectPosition: `${x}% ${y}%`, transform: `scale(${z}) rotate(${mix(s.rotate[0], s.rotate[1], k)}deg)`, transformOrigin: `${x}% ${y}%`, filter }} />
      ) : (
        <>
          <Img src={src} style={{ position: "absolute", width: "100%", height: "100%", objectFit: "cover", transform: `scale(${1.2 + 0.08 * k})`, filter: "blur(26px) brightness(.34) saturate(.7)" }} />
          <div style={{ position: "absolute", display: "flex", alignItems: "center", ...(vertical ? { left: 0, right: 0, top: 270, height: 570, justifyContent: "center" } : { inset: 0, justifyContent: "flex-end", paddingRight: 150 }) }}>
            <Imagem s={s} style={{ ...(vertical ? { maxHeight: 560, maxWidth: 650 } : { height: 590, maxWidth: 620 }), objectFit: "contain", transform: `scale(${mix(1, 1.05, k)}) rotate(${mix(-0.6, 0.4, k)}deg)`, boxShadow: "0 40px 90px rgba(0,0,0,.75)", filter: "contrast(1.08) brightness(.92)" }} />
          </div>
        </>
      )}
      {grade && <AbsoluteFill style={{ background: grade, mixBlendMode: blend }} />}
      <Sombra k={k} />
      <Credito c={s.credit} />
    </AbsoluteFill>
  );
};

/** nome das camadas geradas por scripts/recorte_retrato.py */
export const camadasDoRetrato = (image: string) => {
  const base = image.replace(/\.[a-z]+$/i, "");
  return { frente: `${base}_fg.webp`, fundo: `${base}_bg.jpg` };
};
export const PortraitScene: React.FC<{ s: SceneOf<"portrait"> }> = ({ s }) => {
  const ms = useMs();
  const k = useK(s);
  const vertical = useVertical();
  const hideText = useHideText();
  const { frente, fundo } = camadasDoRetrato(s.image);
  const d = s.side === "right" ? 1 : -1;
  // ombro cortado na borda da foto original não pode virar uma linha reta no meio do quadro
  const borda = vertical ? "linear-gradient(to top, transparent 0%, #000 14%)" : `linear-gradient(to ${s.side}, transparent 0%, #000 16%)`;
  const pc = s.palavraCamada;
  const pcK = pc ? prog(ms, s.startMs + (pc.enterMs ?? 80), s.startMs + (pc.enterMs ?? 80) + 380) : 0;
  return (
    <AbsoluteFill style={{ background: PRETO, overflow: "hidden" }}>
      <Img src={staticFile(fundo)} style={{ position: "absolute", width: "100%", height: "100%", objectFit: "cover", filter: "brightness(.56) contrast(1.1) saturate(.55) blur(6px)", transform: `scale(${mix(1.36, 1.3, k)}) translateX(${d * mix(1.6, -1.2, k)}%)` }} />
      <AbsoluteFill style={{ background: `radial-gradient(circle at ${50 + d * mix(10, 20, k)}% 30%, rgba(255,226,184,.16), rgba(5,7,11,.6) 62%)` }} />
      {/* Palavra-camada: ano ou palavra gigante ENTRE o fundo desfocado e o sujeito recortado */}
      {pc && !hideText && pcK > 0 && (
        <div
          style={{
            position: "absolute",
            left: 0,
            right: 0,
            top: `${(pc.y ?? (vertical ? 0.34 : 0.28)) * 100}%`,
            transform: `translateY(-50%) scale(${mix(0.92, 1.04, k)})`,
            textAlign: "center",
            fontFamily: fonts.heading,
            fontWeight: 700,
            fontSize: pc.size ?? (vertical ? 196 : 240),
            lineHeight: 0.9,
            letterSpacing: -4,
            textTransform: "uppercase",
            color: pc.color ?? colors.accent,
            opacity: (pc.opacity ?? 0.9) * pcK,
            textShadow: "0 18px 46px rgba(0,0,0,.6)",
            whiteSpace: "nowrap",
            userSelect: "none",
          }}
        >
          {pc.text}
        </div>
      )}
      <Img
        src={staticFile(frente)}
        style={
          vertical
            ? { position: "absolute", left: "50%", top: `${mix(24, 21, k)}%`, height: "72%", transform: `translateX(-50%) scale(${mix(1, 1.08, k)})`, transformOrigin: "50% 35%", filter: "contrast(1.14) brightness(.9) drop-shadow(0 0 40px rgba(0,0,0,.78))", maskImage: borda, WebkitMaskImage: borda }
            : { position: "absolute", height: "122%", [s.side]: `${mix(-1, 3.5, k)}%`, top: `${mix(1, -2, k)}%`, filter: "contrast(1.14) brightness(.88) drop-shadow(0 0 40px rgba(0,0,0,.7))", transform: `scale(${mix(1, 1.09, k)})`, transformOrigin: "55% 30%", maskImage: borda, WebkitMaskImage: borda }
        }
      />
      <Sombra k={k} />
      <Credito c={s.credit} />
    </AbsoluteFill>
  );
};

const FOV = 46; // lente suposta da foto original
export const FlyoverScene: React.FC<{ s: SceneOf<"flyover"> }> = ({ s }) => {
  const ms = useMs();
  const k = useK(s);
  const t = useTexture(s.image);
  const dusk = s.look === "entardecer";
  const pr = useMemo(() => {
    if (!t) return null;
    const c = new THREE.PerspectiveCamera(FOV, aspectOf(t), 0.01, 500);
    const pit = Math.atan((1 - 2 * s.horizon) * -Math.tan(((FOV / 2) * Math.PI) / 180));
    c.position.set(0, 1, 0);
    c.rotation.x = pit;
    c.updateMatrixWorld();
    c.updateProjectionMatrix();
    const mat = new THREE.ShaderMaterial({
      side: THREE.DoubleSide,
      uniforms: { t: { value: t }, m: { value: c.projectionMatrix.clone().multiply(c.matrixWorldInverse) }, c: { value: new THREE.Color(dusk ? "#7C7FA6" : "#ffffff") }, g: { value: dusk ? 0.62 : 0.95 } },
      vertexShader: "varying vec4 q;uniform mat4 m;void main(){vec4 a=modelMatrix*vec4(position,1.);q=m*a;gl_Position=projectionMatrix*viewMatrix*a;}",
      fragmentShader: "varying vec4 q;uniform sampler2D t;uniform vec3 c;uniform float g;void main(){vec2 u=q.xy/q.w*.5+.5;gl_FragColor=vec4(texture2D(t,clamp(u,.002,.998)).rgb*c*g,1.);}",
    });
    return { pit, mat };
  }, [t, s.horizon, dusk]);
  const p: V3 = [mix(-s.sideways, s.sideways, k), 1 - 0.12 * k, -s.forward * k - 0.35];
  return (
    <AbsoluteFill style={{ background: PRETO }}>
      {pr && (
        <View p={p} t={[p[0] + mix(0.05, -0.06, k), p[1] + Math.tan(pr.pit + mix(0.005, 0.02, k)), p[2] - 1]} fov={32} near={0.02} bloom={0.25}>
          <mesh material={pr.mat} rotation={[-Math.PI / 2, 0, 0]} position={[0, 0, -30]}><planeGeometry args={[240, 62]} /></mesh>
          <mesh material={pr.mat} position={[0, 20, -60]}><planeGeometry args={[320, 44]} /></mesh>
        </View>
      )}
      <AbsoluteFill style={{ background: dusk ? "linear-gradient(to bottom, rgba(16,20,46,.72) 0%, rgba(214,104,48,.42) 17%, rgba(120,52,44,.20) 32%, rgba(8,10,18,.25) 60%, rgba(5,7,11,.78) 100%)" : "linear-gradient(to top, rgba(5,7,11,.8), rgba(5,7,11,0) 42%)" }} />
      {s.airplane && (
        <View p={[mix(-0.4, 0.5, k), 0.35, 9.4]} t={[mix(-0.15, 0.1, k), 0.3, 0]} fov={30} alpha>
          <hemisphereLight args={["#8593C4", "#141C2C", dusk ? 0.55 : 1.1]} />
          <directionalLight position={dusk ? [-7, 1, -3] : [-4, 6, 4]} intensity={dusk ? 6.5 : 3} color={dusk ? "#FF9D55" : "#FFF3E0"} />
          <directionalLight position={[3, 5, 6]} intensity={0.55} color="#AFC0E8" />
          <group position={[mix(-0.2, 0.9, k), 0.42 + Math.sin(ms / 640) * 0.045 + Math.sin(ms / 171) * 0.008, 0]} rotation={[0.2 + Math.sin(ms / 900) * 0.02, mix(-0.62, -0.4, k), -0.02]}><Aviao blink={ms % 1050 < 110} /></group>
        </View>
      )}
      <Credito c={s.credit} />
    </AbsoluteFill>
  );
};

export const PageScene: React.FC<{ s: SceneOf<"page"> }> = ({ s }) => {
  const ms = useMs();
  const k = useK(s);
  const t = useTexture(s.image);
  const { a, b, t: q } = span(s.camera, ms, (x) => x);
  const T = mix3(a.target, b.target, q);
  return (
    <AbsoluteFill style={{ background: PRETO }}>
      <View p={mix3(a.position, b.position, q)} t={T} fov={30} blur={3.4} focus={T} bloom={0.3}>
        <color attach="background" args={["#090706"]} />
        <hemisphereLight args={["#7F8FB0", "#1A120C", 0.35]} />
        <spotLight position={[(s.light === "left" ? -1 : 1) * 3.4, mix(1.6, 2.6, k), 1.5]} angle={0.62} penumbra={1} decay={0} intensity={6.2} color="#FFD9A6" />
        <mesh position={[0, 0, -0.05]}><planeGeometry args={[30, 30]} /><meshStandardMaterial color="#1B130E" roughness={0.9} /></mesh>
        {t && <mesh><planeGeometry args={[3 * aspectOf(t), 3]} /><meshStandardMaterial map={t} bumpMap={t} bumpScale={1.6} roughness={0.92} /></mesh>}
      </View>
      <Sombra k={k} />
      <Credito c={s.credit} />
    </AbsoluteFill>
  );
};
