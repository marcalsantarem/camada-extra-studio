import { useEffect, useMemo, useState } from "react";
import { cancelRender, continueRender, delayRender, random, staticFile } from "remotion";
import * as THREE from "three";
import { GLTFLoader } from "three/examples/jsm/loaders/GLTFLoader.js";
import { MeshoptDecoder } from "three/examples/jsm/libs/meshopt_decoder.module.js";
import { clamp01, mix3, outCubic, prog, span, type V3, valueAt } from "../../lib/globo";
import { getModel } from "../../lib/modelCatalog";
import type { MaquetteObjectSpec } from "../../schema/documental.types";
import { fonts } from "../../theme/tokens";
import { LibraryModel } from "../world/LibraryModel";
import { aspectOf, canvasTexture, useFonts, useMs, useTexture } from "./palco";

type Of<T extends MaquetteObjectSpec["type"]> = Extract<MaquetteObjectSpec, { type: T }>;

/* ---------- avião de linha dos anos 80 (sem marca) ---------- */
const PECAS: { kind: "box" | "sphere" | "cyl"; a: number[]; at?: V3; rot?: V3; color?: string }[] = [
  { kind: "cyl", a: [0.22, 0.22, 3.0], rot: [0, 0, 1.5708] },
  { kind: "sphere", a: [0.22], at: [1.5, 0, 0] },
  { kind: "cyl", a: [0.05, 0.22, 0.6], at: [-1.8, 0.04, 0], rot: [0, 0, 1.5708] },
  { kind: "box", a: [3.0, 0.07, 0.46], at: [0, 0.03, 0], color: "#1F3F8F" },
  { kind: "box", a: [0.18, 0.08, 0.46], at: [1.2, 0.1, 0], color: "#0F172A" },
  { kind: "box", a: [0.7, 0.05, 1.7], at: [0.05, -0.1, 0.9], rot: [0, -0.5, 0] },
  { kind: "box", a: [0.7, 0.05, 1.7], at: [0.05, -0.1, -0.9], rot: [0, 0.5, 0] },
  { kind: "cyl", a: [0.1, 0.1, 0.5], at: [0.35, -0.24, 0.7], rot: [0, 0, 1.5708], color: "#9CA3AF" },
  { kind: "cyl", a: [0.1, 0.1, 0.5], at: [0.35, -0.24, -0.7], rot: [0, 0, 1.5708], color: "#9CA3AF" },
  { kind: "box", a: [0.6, 0.75, 0.05], at: [-1.65, 0.45, 0], rot: [0, 0, 0.5], color: "#1F3F8F" },
  { kind: "box", a: [0.35, 0.04, 1.2], at: [-1.8, 0.08, 0] },
];
export const Aviao: React.FC<{ wheels?: boolean; blink?: boolean }> = ({ wheels, blink }) => (
  <group>
    {PECAS.map((p, i) => (
      <mesh key={i} position={p.at} rotation={p.rot} castShadow receiveShadow>
        {p.kind === "box" ? <boxGeometry args={p.a as V3} /> : p.kind === "sphere" ? <sphereGeometry args={[p.a[0], 28, 18]} /> : <cylinderGeometry args={[p.a[0], p.a[1], p.a[2], 32]} />}
        <meshStandardMaterial color={p.color ?? "#E9E4DA"} roughness={0.5} metalness={0.12} />
      </mesh>
    ))}
    {Array.from({ length: 18 }, (_, i) => [-1, 1].map((d) => (
      <mesh key={i * 2 + d} position={[-1.2 + i * 0.125, 0.085, d * 0.206]}><boxGeometry args={[0.045, 0.05, 0.02]} /><meshStandardMaterial color="#1B2430" emissive="#FFD9A0" emissiveIntensity={0.55} /></mesh>
    )))}
    {wheels && ([[-0.4, 0.25], [-0.4, -0.25], [1.2, 0]] as const).map(([x, z], i) => (
      <mesh key={i} position={[x, -0.42, z]} rotation={[Math.PI / 2, 0, 0]} castShadow><cylinderGeometry args={[0.11, 0.11, 0.08, 20]} /><meshStandardMaterial color="#111418" /></mesh>
    ))}
    <mesh position={[0, 0.27, 0]}><sphereGeometry args={[blink ? 0.05 : 0.03, 12, 8]} /><meshBasicMaterial color={blink ? "#FF6A5A" : "#4A1512"} /></mesh>
  </group>
);

/* ---------- personagem: recebe a luz da cena e projeta sombra ---------- */
const HostObject: React.FC<{ o: Of<"host">; at: V3; cam: V3 }> = ({ o, at, cam }) => {
  const ms = useMs();
  let i = 0;
  o.poses.forEach((p, k) => { if (ms >= p.atMs) i = k; });
  // todas as poses ficam carregadas; só a atual aparece
  return <>{o.poses.map((p, k) => <Pose key={k} on={k === i} first={k === 0} since={ms - p.atMs} file={`assets/characters/sprites/${o.variant}/${p.pose}.png`} {...{ o, at, cam, ms }} />)}</>;
};
const Pose: React.FC<{ on: boolean; first: boolean; since: number; file: string; o: Of<"host">; at: V3; cam: V3; ms: number }> = ({ on, first, since, file, o, at, cam, ms }) => {
  const t = useTexture(file);
  if (!t || !on) return null;
  const s = o.scale;
  const pop = first ? 1 : 1 + 0.06 * Math.sin(Math.PI * clamp01(since / 260));
  const b = Math.sin(ms / 420) * 0.012;
  return (
    <mesh position={[at[0], at[1] + 0.995 * s + b, at[2]]} rotation={[0, Math.atan2(cam[0] - at[0], cam[2] - at[2]), 0]} scale={[(o.flip ? -s : s) * (2 - pop), s * pop * (1 + b), s]} castShadow>
      <planeGeometry args={[1.72, 2.15]} />
      <meshStandardMaterial map={t} alphaTest={0.35} transparent roughness={1} emissive="#fff" emissiveMap={t} emissiveIntensity={o.lit} side={THREE.DoubleSide} />
    </mesh>
  );
};

/* ---------- placa, foto emoldurada, livro, radar ---------- */
const PanelObject: React.FC<{ o: Of<"panel"> }> = ({ o }) => {
  const ok = useFonts();
  const t = useMemo(() => canvasTexture((g, w, h) => {
    g.fillStyle = o.background; g.fillRect(0, 0, w, h);
    if (o.border) { g.strokeStyle = o.color; g.lineWidth = 12; g.strokeRect(12, 12, w - 24, h - 24); }
    g.fillStyle = o.color; g.font = `700 ${o.px}px ${fonts.heading}`; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(o.text, w / 2, h / 2 + o.px * 0.05);
  }, Math.round(o.width * 256), Math.round(o.height * 256)), [ok, o.text, o.width, o.height, o.px, o.background, o.color, o.border]);
  const y = o.post ? 1.4 : o.height / 2;
  return (
    <>
      {o.post && <mesh position={[0, 0.7, -0.05]} castShadow><cylinderGeometry args={[0.03, 0.03, 1.4]} /><meshStandardMaterial color="#7F8894" /></mesh>}
      <mesh position={[0, y, 0]} castShadow><planeGeometry args={[o.width, o.height]} /><meshStandardMaterial map={t} emissive="#fff" emissiveMap={t} emissiveIntensity={o.glow} side={THREE.DoubleSide} /></mesh>
    </>
  );
};
const ImageObject: React.FC<{ o: Of<"image"> }> = ({ o }) => {
  const t = useTexture(o.image);
  if (!t) return null;
  const w = o.height * aspectOf(t);
  if (o.cutout)
    return (
      <mesh position={[0, o.height / 2, 0]} rotation={[-o.lean, 0, 0]} castShadow>
        <planeGeometry args={[w, o.height]} />
        <meshStandardMaterial map={t} emissive="#fff" emissiveMap={t} emissiveIntensity={0.45} alphaTest={0.4} side={THREE.DoubleSide} roughness={0.6} />
      </mesh>
    );
  return (
    <group position={[0, (o.height / 2) * Math.cos(o.lean) + 0.06, 0]} rotation={[-o.lean, 0, 0]}>
      <mesh position={[0, 0, -0.04]} castShadow><boxGeometry args={[w + 0.14, o.height + 0.14, 0.07]} /><meshStandardMaterial color="#1B2129" roughness={0.5} /></mesh>
      <mesh receiveShadow><planeGeometry args={[w, o.height]} /><meshStandardMaterial map={t} roughness={0.9} /></mesh>
    </group>
  );
};
const pagina = (lado: 1 | -1) => {
  const g = new THREE.PlaneGeometry(1.5, 2, 24, 1);
  const p = g.attributes.position as THREE.BufferAttribute;
  for (let i = 0; i < p.count; i++) {
    const x = p.getX(i) + 0.75;
    p.setXYZ(i, lado * x, p.getY(i), 0.2 * Math.sin(Math.min(1, x / 0.5) * Math.PI * 0.5) - 0.06 * x);
    if (lado < 0) (g.attributes.uv as THREE.BufferAttribute).setX(i, 1 - g.attributes.uv.getX(i));
  }
  g.computeVertexNormals();
  return g;
};
/** livro aberto num atril, com as duas páginas verdadeiras */
const BookObject: React.FC<{ o: Of<"book"> }> = ({ o }) => {
  const l = useTexture(o.left);
  const r = useTexture(o.right);
  const L = useMemo(() => pagina(-1), []);
  const R = useMemo(() => pagina(1), []);
  return (
    <>
      <mesh position={[0, 0.45, -0.1]} castShadow receiveShadow><cylinderGeometry args={[0.28, 0.5, 0.9, 40]} /><meshStandardMaterial color="#20262E" roughness={0.5} /></mesh>
      <group position={[0, 1.35, 0]} rotation={[o.lean, 0, 0]} scale={o.scale}>
        <mesh position={[0, 0, -0.05]} castShadow receiveShadow><boxGeometry args={[3.16, 2.14, 0.06]} /><meshStandardMaterial color="#6B4A2C" roughness={0.8} /></mesh>
        {[-1, 1].map((d) => <mesh key={d} position={[d * 0.77, 0, -0.01]} castShadow><boxGeometry args={[1.5, 1.98, 0.05]} /><meshStandardMaterial color="#CDBB97" roughness={1} /></mesh>)}
        {l && <mesh geometry={L} castShadow receiveShadow><meshStandardMaterial map={l} side={THREE.DoubleSide} roughness={0.95} /></mesh>}
        {r && <mesh geometry={R} castShadow receiveShadow><meshStandardMaterial map={r} side={THREE.DoubleSide} roughness={0.95} /></mesh>}
      </group>
    </>
  );
};
/** ventilador de coluna virado para +x; a força muda no tempo e as pás desaceleram junto */
const FanObject: React.FC<{ o: Of<"fan"> }> = ({ o }) => {
  const ms = useMs();
  let giro = 0; // integra a velocidade: o ângulo não salta quando a força muda
  for (let t = 0; t < ms; t += 40) giro += valueAt(o.power, t) * 0.55;
  const aro = (r: number, x: number) => <mesh position={[x, 0, 0]} rotation={[0, Math.PI / 2, 0]} castShadow><torusGeometry args={[r, 0.022, 10, 48]} /><meshStandardMaterial color="#D8D2C6" roughness={0.4} metalness={0.3} /></mesh>;
  return (
    <group scale={o.scale}>
      <mesh position={[0, 0.05, 0]} castShadow><cylinderGeometry args={[0.36, 0.42, 0.1, 32]} /><meshStandardMaterial color="#D8D2C6" roughness={0.5} /></mesh>
      <mesh position={[0, 0.65, 0]} castShadow><cylinderGeometry args={[0.04, 0.05, 1.2]} /><meshStandardMaterial color="#8D949E" /></mesh>
      <group position={[0, 1.45, 0]}>
        <mesh position={[-0.14, 0, 0]} rotation={[0, 0, Math.PI / 2]} castShadow><cylinderGeometry args={[0.13, 0.16, 0.3, 24]} /><meshStandardMaterial color="#D8D2C6" roughness={0.5} /></mesh>
        {aro(0.62, 0.02)}{aro(0.62, 0.16)}{aro(0.32, 0.18)}
        {Array.from({ length: 12 }, (_, i) => <mesh key={i} position={[0.18, 0, 0]} rotation={[(i * Math.PI) / 12, 0, 0]}><boxGeometry args={[0.01, 1.24, 0.01]} /><meshStandardMaterial color="#B9B5AB" /></mesh>)}
        <group position={[0.08, 0, 0]} rotation={[giro, 0, 0]}>
          <mesh rotation={[0, 0, Math.PI / 2]}><cylinderGeometry args={[0.09, 0.09, 0.08, 20]} /><meshStandardMaterial color="#EF4444" /></mesh>
          {[0, 1, 2].map((i) => <group key={i} rotation={[(i * Math.PI * 2) / 3, 0, 0]}><mesh position={[0, 0.32, 0]} rotation={[0, 0.5, 0]} castShadow><boxGeometry args={[0.02, 0.46, 0.24]} /><meshStandardMaterial color="#EF4444" roughness={0.5} /></mesh></group>)}
        </group>
      </group>
    </group>
  );
};
/** mesa com tela de radar girando */
const RadarObject: React.FC = () => {
  const ms = useMs();
  const t = useMemo(() => canvasTexture(() => {}, 512, 512), []);
  const g = (t.image as HTMLCanvasElement).getContext("2d")!;
  g.fillStyle = "#02100C"; g.fillRect(0, 0, 512, 512);
  g.strokeStyle = "#17664D"; g.lineWidth = 2;
  for (const r of [70, 140, 210]) { g.beginPath(); g.arc(256, 256, r, 0, 7); g.stroke(); }
  g.beginPath(); g.moveTo(46, 256); g.lineTo(466, 256); g.moveTo(256, 46); g.lineTo(256, 466); g.stroke();
  const a = ms / 420;
  for (let i = 0; i < 34; i++) { g.fillStyle = `rgba(80,255,185,${0.42 * (1 - i / 34) ** 1.6})`; g.beginPath(); g.moveTo(256, 256); g.arc(256, 256, 210, a - (i + 1) * 0.045, a - i * 0.045); g.fill(); }
  t.needsUpdate = true;
  return (
    <>
      <LibraryModel model="furn.desk" position={[0, 0, 0]} height={0.95} />
      <mesh position={[0, 1.7, -0.05]} rotation={[-0.08, -0.12, 0]} castShadow><boxGeometry args={[1.62, 1.5, 0.28]} /><meshStandardMaterial color="#1B2129" roughness={0.45} /></mesh>
      <mesh position={[-0.015, 1.7, 0.11]} rotation={[-0.08, -0.12, 0]}><circleGeometry args={[0.64, 48]} /><meshBasicMaterial map={t} toneMapped={false} /></mesh>
      <pointLight position={[-0.4, 1.68, 1.15]} color="#46F0AA" intensity={11} distance={5} />
    </>
  );
};

/* ---------- multidão: muitos modelos iguais, que podem aparecer um a um ---------- */
const VERDE = new THREE.Color("#7E7A5C");
const tomNatural = (m: THREE.Material | THREE.Material[]): THREE.Material | THREE.Material[] => {
  if (Array.isArray(m)) return m.map((x) => tomNatural(x) as THREE.Material);
  const c = m.clone() as THREE.MeshStandardMaterial;
  if (c.map) { c.color.multiply(VERDE); return c; }
  const h = { h: 0, s: 0, l: 0 };
  c.color.getHSL(h);
  if (h.h > 0.18 && h.h < 0.52) c.color.setHSL(h.h > 0.4 ? 0.32 : 0.29, 0.42, 0.085 + h.l * 0.05);
  else c.color.setHSL(0.07, 0.3, 0.16);
  c.roughness = 1;
  c.metalness = 0;
  return c;
};
const loader = new GLTFLoader().setMeshoptDecoder(MeshoptDecoder);
type Item = { p: V3; s: number; r: number };
const Many: React.FC<{ model: string; h: number; items: Item[]; n: number; natural: boolean }> = ({ model, h, items, n, natural }) => {
  const e = getModel(model);
  const [parts, set] = useState<{ g: THREE.BufferGeometry; m: THREE.Material | THREE.Material[]; w: THREE.Matrix4 }[] | null>(null);
  const [hd] = useState(() => delayRender("multidão " + model));
  useEffect(() => {
    loader.loadAsync(staticFile(e.file)).then((g) => {
      const a: { g: THREE.BufferGeometry; m: THREE.Material | THREE.Material[]; w: THREE.Matrix4 }[] = [];
      g.scene.updateMatrixWorld(true);
      g.scene.traverse((o) => { const m = o as THREE.Mesh; if (m.isMesh) a.push({ g: m.geometry, m: m.material, w: m.matrixWorld.clone() }); });
      set(a);
      continueRender(hd);
    }).catch((err) => cancelRender(err));
  }, []);
  const meshes = useMemo(() => parts?.map((q) => {
    const im = new THREE.InstancedMesh(q.g, natural ? tomNatural(q.m) : q.m, items.length);
    im.castShadow = im.receiveShadow = true;
    im.frustumCulled = false;
    items.forEach((it, i) => {
      const k = (h / e.size[1]) * it.s;
      const M = new THREE.Matrix4().compose(new THREE.Vector3(...it.p), new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 1, 0), it.r), new THREE.Vector3(k, k, k));
      im.setMatrixAt(i, M.multiply(new THREE.Matrix4().makeTranslation(-e.center[0], -e.minY, -e.center[1])).multiply(q.w));
    });
    return im;
  }), [parts, items]);
  meshes?.forEach((m) => { m.count = Math.max(0, Math.min(items.length, Math.round(n))); });
  return <>{meshes?.map((m, i) => <primitive key={i} object={m} />)}</>;
};
const CrowdObject: React.FC<{ o: Of<"crowd"> }> = ({ o }) => {
  const ms = useMs();
  const grupos = useMemo(() => {
    const [w, d] = o.area;
    const pts: V3[] = [];
    if (o.round) {
      const ouro = Math.PI * (3 - Math.sqrt(5)); // espiral de girassol: cobre o disco por igual, do centro para fora
      for (let i = 0; pts.length < o.max; i++) {
        const r = Math.sqrt(((i + 0.5) / o.max) * ((w / 2) ** 2 - o.clear ** 2) + o.clear ** 2);
        pts.push([Math.cos(i * ouro) * r, 0, Math.sin(i * ouro) * r]);
      }
    } else {
      const cols = Math.max(1, Math.round(Math.sqrt((o.max * w) / d)));
      const rows = Math.ceil(o.max / cols);
      for (let i = 0; i < o.max; i++) pts.push([((i % cols) + 0.5) / cols * w - w / 2 + (random(`x${i}`) - 0.5) * (w / cols) * 0.6, 0, (Math.floor(i / cols) + 0.5) / rows * d - d / 2 + (random(`z${i}`) - 0.5) * (d / rows) * 0.6]);
      for (let i = pts.length - 1; i > 0; i--) { const j = Math.floor(random(`s${i}`) * (i + 1)); [pts[i], pts[j]] = [pts[j], pts[i]]; }
    }
    const g: Item[][] = o.models.map(() => []);
    pts.filter((p) => o.round || Math.hypot(p[0], p[2]) >= o.clear).forEach((p, i) => g[i % o.models.length].push({ p, s: 0.8 + random(`h${i}`) * 0.45, r: random(`r${i}`) * 6.28 }));
    return g;
  }, [JSON.stringify([o.area, o.round, o.max, o.clear, o.models])]);
  const n = (o.count ? valueAt(o.count, ms) : o.max) / o.models.length;
  return <>{o.models.map((m, i) => <Many key={m} model={m} h={o.height} items={grupos[i]} n={n} natural={o.natural} />)}</>;
};

/* ---------- despacho ---------- */
export const Objeto: React.FC<{ o: MaquetteObjectSpec; cam: V3 }> = ({ o, cam }) => {
  const ms = useMs();
  if ((o.fromMs !== undefined && ms < o.fromMs) || (o.untilMs !== undefined && ms >= o.untilMs)) return null;
  let at = o.position as V3;
  if (o.moves.length) {
    const { a, b, t } = span(o.moves, ms);
    at = mix3(a.position, b.position, t);
  }
  if (o.type === "host") return <HostObject o={o} at={at} cam={cam} />;
  const surge = o.fromMs !== undefined ? 0.6 + 0.4 * outCubic(prog(ms, o.fromMs, o.fromMs + 260)) : 1;
  return (
    <group position={at} rotation={[0, o.rotationY, o.tilt ? valueAt(o.tilt, ms) : 0]} scale={surge}>
      {o.type === "model" && <LibraryModel model={o.model} position={[0, 0, 0]} height={o.height} />}
      {o.type === "panel" && <PanelObject o={o} />}
      {o.type === "airplane" && <group scale={o.scale}><Aviao wheels={o.wheels} blink={ms % 1050 < 120} /></group>}
      {o.type === "image" && <ImageObject o={o} />}
      {o.type === "book" && <BookObject o={o} />}
      {o.type === "radar" && <RadarObject />}
      {o.type === "fan" && <FanObject o={o} />}
      {o.type === "crowd" && <CrowdObject o={o} />}
      {o.type === "light" && <pointLight color={o.color} intensity={o.intensity} distance={o.distance} />}
      {o.type === "block" && Array.from({ length: o.repeat?.count ?? 1 }, (_, i) => (
        <mesh key={i} position={(o.repeat?.step ?? [0, 0, 0]).map((x) => x * i) as V3} castShadow={!o.glow} receiveShadow>
          {o.shape === "box" ? <boxGeometry args={o.size as V3} /> : o.shape === "cylinder" ? <cylinderGeometry args={[o.size[0], o.size[2], o.size[1], 40]} /> : <sphereGeometry args={[o.size[0], 28, 18]} />}
          {o.glow > 0 ? <meshBasicMaterial color={new THREE.Color(o.color).multiplyScalar(o.glow)} toneMapped={false} /> : <meshStandardMaterial color={o.color} roughness={0.7} />}
        </mesh>
      ))}
    </group>
  );
};

