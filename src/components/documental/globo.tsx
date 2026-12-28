import { useMemo } from "react";
import { useVideoConfig } from "remotion";
import * as THREE from "three";
import geo from "../../../assets/globo/geo.json";
import { type Cam, clamp01, globeCamera, inOut, lonLat, mix, prog, project, span, valueAt } from "../../lib/globo";
import type { SceneOf } from "../../schema/documental.types";
import { colors, fonts } from "../../theme/tokens";
import { Aviao } from "./objetos";
import { useHideText, useMs, useTexture, View } from "./palco";

type LL = [number, number];
const D = Math.PI / 180;
type Linhas = number[][][];
const segs = (ls: Linhas, r: number) => { const a: number[] = []; ls.forEach((l) => { for (let i = 1; i < l.length; i++) { a.push(...lonLat(l[i - 1][0], l[i - 1][1], r).toArray(), ...lonLat(l[i][0], l[i][1], r).toArray()); } }); return new THREE.BufferGeometry().setAttribute("position", new THREE.Float32BufferAttribute(a, 3)); };
let G0: { b: THREE.BufferGeometry; r: THREE.BufferGeometry; s: THREE.BufferGeometry } | null = null;
const geos = () => (G0 ??= { b: segs(geo.fronteiras as Linhas, 1.0009), r: segs(geo.rios as Linhas, 1.0011), s: segs(geo.estados as Linhas, 1.001) });
const contorno = (nome: string) => segs((geo.paises as unknown as Record<string, Linhas>)[nome] ?? [], 1.0014);
const VS = "varying vec3 w;varying vec2 u;varying vec3 e;void main(){u=uv;w=normalize(position);vec4 q=modelViewMatrix*vec4(position,1.);e=-q.xyz;gl_Position=projectionMatrix*q;}";
const terraMat = (patch: boolean) => new THREE.ShaderMaterial({ transparent: patch, polygonOffset: patch, polygonOffsetFactor: -1, uniforms: { d: { value: null }, n: { value: null }, k: { value: null }, sun: { value: new THREE.Vector3(1, 0, 0) }, cs: { value: 0 }, g: { value: 1 }, nl: { value: 1 } }, vertexShader: VS,
  fragmentShader: `uniform sampler2D d;uniform sampler2D n;uniform sampler2D k;uniform vec3 sun;uniform float cs;uniform float g;uniform float nl;varying vec3 w;varying vec2 u;varying vec3 e;
  vec2 geo(vec3 p){return vec2(fract(atan(p.z,-p.x)/6.2831853),.5+asin(clamp(p.y,-1.,1.))/3.14159265);}
  void main(){vec4 t=texture2D(d,u);vec2 a=geo(normalize(w));float l=dot(normalize(w),sun);float day=smoothstep(-.10,.22,l);
  vec3 c=pow(t.rgb,vec3(.92))*(.030+2.15*g*max(l,0.)*day+.16*day);float sea=smoothstep(.02,.10,t.b-max(t.r,t.g)*.9);
  vec3 V=normalize(cameraPosition-w),H=normalize(sun+V);c+=vec3(1.,.82,.6)*pow(max(dot(normalize(w),H),0.),42.)*.34*sea*day;
  c=mix(c,c*vec3(1.35,.82,.55),smoothstep(.30,.02,l)*day*.8);
  float sh=textureLod(k,a+vec2(cs+.0016,-.0016),0.).r;c*=1.-.45*sh*day;
  vec3 N=textureLod(n,a,0.).rgb;c+=vec3(1.,.72,.38)*pow(max(N.r-.012,0.),.85)*3.2*nl*(1.-smoothstep(-.12,.06,l));
  c+=vec3(.012,.022,.05)*(1.-day);gl_FragColor=vec4(c,${patch ? "t.a" : "1."});}` });
const Terra: React.FC<{ children?: React.ReactNode; countries: string[]; detail?: number; sun?: [number, number]; nuvem?: number; ganho?: number; luzes?: number }> = ({ children, countries, detail = 1, sun = [-75, 15], nuvem = 0.85, ganho = 1, luzes = 1 }) => {
  const ms = useMs();
  const t = useTexture("assets/globo/terra.webp"), p = useTexture("assets/globo/brasil-relevo.webp"), n = useTexture("assets/globo/noite.webp"), k = useTexture("assets/globo/nuvens.webp"); const g = geos(); const cs0 = useMemo(() => countries.map(contorno), [countries.join()]); const S = lonLat(sun[0], sun[1]); const cs = ms / 1000 * 0.00012;
  const A = useMemo(() => terraMat(false), []), B = useMemo(() => terraMat(true), []);
  if (k) k.wrapS = THREE.RepeatWrapping;
  [A, B].forEach((m, i) => { m.uniforms.d.value = i ? p : t; m.uniforms.n.value = n; m.uniforms.k.value = k; m.uniforms.sun.value.copy(S); m.uniforms.cs.value = cs; m.uniforms.g.value = ganho; m.uniforms.nl.value = luzes; });
  const cl = useMemo(() => new THREE.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: { k: { value: null }, sun: { value: new THREE.Vector3() }, cs: { value: 0 }, o: { value: 1 } }, vertexShader: VS, fragmentShader: "uniform sampler2D k;uniform vec3 sun;uniform float cs;uniform float o;varying vec3 w;varying vec2 u;varying vec3 e;void main(){float a=texture2D(k,u+vec2(cs,0.)).r;float l=dot(normalize(w),sun);float d=smoothstep(-.12,.25,l);vec3 c=mix(vec3(1.,.62,.38),vec3(1.),smoothstep(.02,.35,l))*(.02+1.05*d);gl_FragColor=vec4(c,smoothstep(.10,.85,a)*o);}" }), []);
  cl.uniforms.k.value = k; cl.uniforms.sun.value.copy(S); cl.uniforms.cs.value = cs; cl.uniforms.o.value = nuvem;
  const atm = useMemo(() => new THREE.ShaderMaterial({ transparent: true, side: THREE.BackSide, depthWrite: false, blending: THREE.AdditiveBlending, uniforms: { sun: { value: new THREE.Vector3() } }, vertexShader: "varying vec3 n;varying vec3 v;varying vec3 w;void main(){w=normalize(position);n=normalize(normalMatrix*normal);vec4 m=modelViewMatrix*vec4(position,1.);v=normalize(-m.xyz);gl_Position=projectionMatrix*m;}", fragmentShader: "uniform vec3 sun;varying vec3 n;varying vec3 v;varying vec3 w;void main(){float k=pow(clamp(-dot(n,v)*2.0,0.,1.),3.2);float d=smoothstep(-.35,.45,dot(w,sun));gl_FragColor=vec4(mix(vec3(.05,.12,.35),vec3(.28,.58,1.),d),1.)*k*(.12+1.15*d);}" }), []);
  atm.uniforms.sun.value.copy(S);
  const stars = useMemo(() => { const a: number[] = []; let s = 7; const R = () => (s = (s * 16807) % 2147483647) / 2147483647; for (let i = 0; i < 1100; i++) { const z = R() * 2 - 1, th = R() * 6.283, q = Math.sqrt(1 - z * z); a.push(q * Math.cos(th) * 60, z * 60, q * Math.sin(th) * 60); } return new THREE.BufferGeometry().setAttribute("position", new THREE.Float32BufferAttribute(a, 3)); }, []);
  return (
    <>
      <color attach="background" args={["#020308"]} /><ambientLight intensity={0.5} /><directionalLight position={lonLat(sun[0], sun[1], 5)} intensity={3.4} color="#FFF0DA" />
      <points geometry={stars}><pointsMaterial size={1.3} sizeAttenuation={false} color="#6F7F9C" /></points>
      {t && n && k && <mesh material={A}><sphereGeometry args={[1, 160, 100]} /></mesh>}
      {p && n && k && <mesh material={B} renderOrder={1}><sphereGeometry args={[1.0004, 96, 96, (180 - 66) * D, 28 * D, (90 - 4) * D, 22 * D]} /></mesh>}
      {detail > 0 && <><lineSegments geometry={g.s} renderOrder={2}><lineBasicMaterial color="#C9D3E0" transparent opacity={0.11 * detail} /></lineSegments><lineSegments geometry={g.r} renderOrder={2}><lineBasicMaterial color="#7FB2D6" transparent opacity={0.3 * detail} /></lineSegments></>}
      <lineSegments geometry={g.b} renderOrder={2}><lineBasicMaterial color="#E8E2D6" transparent opacity={0.13} /></lineSegments>
      {cs0.map((c, i) => <lineSegments key={i} geometry={c} renderOrder={3}><lineBasicMaterial color="#FFE9C4" transparent opacity={0.6} /></lineSegments>)}
      {k && nuvem > 0.01 && <mesh material={cl} renderOrder={6}><sphereGeometry args={[1.0075, 128, 80]} /></mesh>}
      <mesh scale={1.075} material={atm}><sphereGeometry args={[1, 96, 64]} /></mesh>
      {children}
    </>
  );
};
/** curva que acompanha a superfície: trechos longos ganham pontos no meio, senão a corda afunda no globo */
const curvaNaTerra = (pts: LL[], raio: number) => {
  const v = pts.map((p) => lonLat(p[0], p[1], 1).normalize());
  const out = [v[0].clone().multiplyScalar(raio)];
  for (let i = 1; i < v.length; i++) {
    const n = Math.max(1, Math.ceil(v[i - 1].angleTo(v[i]) / 0.07));
    for (let j = 1; j <= n; j++) out.push(v[i - 1].clone().lerp(v[i], j / n).normalize().multiplyScalar(raio));
  }
  return new THREE.CatmullRomCurve3(out);
};
const Rota: React.FC<{ pts: LL[]; k: number; r?: number; color: string; lift?: number }> = ({ pts, k, r = 0.0011, color, lift = 0.004 }) => {
  const g = useMemo(() => new THREE.TubeGeometry(curvaNaTerra(pts, 1 + lift), 160, r, 8), [JSON.stringify(pts), r]);
  g.setDrawRange(0, Math.floor(160 * clamp01(k)) * 48);
  return k > 0 ? <mesh geometry={g} renderOrder={5}><meshBasicMaterial color={color} toneMapped={false} /></mesh> : null;
};
const AviaoNaRota: React.FC<{ pts: LL[]; k: number; s: number }> = ({ pts, k, s }) => {
  const c = useMemo(() => curvaNaTerra(pts, 1.011), [JSON.stringify(pts)]);
  const p = c.getPoint(clamp01(k));
  const f = c.getTangent(clamp01(k)).normalize();
  const u = p.clone().normalize();
  const z = f.clone().cross(u).normalize();
  const q = new THREE.Quaternion().setFromRotationMatrix(new THREE.Matrix4().makeBasis(f, z.clone().cross(f), z));
  return <group position={p} quaternion={q} scale={s}><Aviao /></group>;
};

const Pin: React.FC<{ cam: Cam; lon: number; lat: number; text: string; ms: number; at: number; until?: number; color?: string; side?: "l" | "r"; size?: number }> = ({ cam, lon, lat, text, ms, at, until = 1e9, color = colors.surface, side = "r", size = 17 }) => {
  const { width: w, height: h } = useVideoConfig(); const hideText = useHideText(); const q = project(cam, lonLat(lon, lat, 1.004), w, h); const o = prog(ms, at, at + 250) * (1 - prog(ms, until, until + 200));
  if (o <= 0) return null; const pul = (ms % 1400) / 1400;
  return (<div style={{ position: "absolute", left: q.x, top: q.y, opacity: o }}>
    <div style={{ position: "absolute", left: -7, top: -7, width: 11, height: 11, margin: 1.5, borderRadius: 9, background: color, boxShadow: "0 0 0 3px rgba(13,17,23,.75)" }} />
    <div style={{ position: "absolute", left: -7, top: -7, width: 14, height: 14, borderRadius: 20, border: `2px solid ${color}`, transform: `scale(${1 + pul * 2.4})`, opacity: 1 - pul }} />
    {!hideText && <div style={{ position: "absolute", [side === "r" ? "left" : "right"]: 20, top: -size * 0.68, whiteSpace: "nowrap", fontFamily: fonts.heading, fontWeight: 700, fontSize: size, letterSpacing: 1.2, textTransform: "uppercase", color, textShadow: "0 0 10px #000,0 0 4px #000,0 2px 3px #000" }}>{text}</div>}
  </div>);
};


export const GlobeScene: React.FC<{ s: SceneOf<"globe"> }> = ({ s }) => {
  const ms = useMs();
  const cam = globeCamera(s.camera, ms);
  const { a, b, t } = span(s.sun, ms);
  const alt = Math.hypot(...cam.p) - 1; // altura atual: traços e avião acompanham o zoom
  const esc = Math.max(0.35, Math.min(3, alt / 0.25));
  return (
    <>
      <View {...cam} near={0.01} bloom={0.6}>
        <Terra sun={[mix(a.lon, b.lon, t), mix(a.lat, b.lat, t)]} nuvem={valueAt(s.clouds, ms)} ganho={s.exposure} countries={s.countries} detail={s.brazilDetail ? 1 - prog(alt, 0.6, 1.4) : 0}>
          {s.routes.map((r, i) => {
            const k = inOut(prog(ms, r.startMs, r.endMs)) * r.until;
            return ms >= r.startMs ? (
              <group key={i}>
                <Rota pts={r.points} k={k} color={r.color} r={0.0009 * esc} />
                {r.airplane && <AviaoNaRota pts={r.points} k={Math.max(0.02, k)} s={0.0065 * esc} />}
              </group>
            ) : null;
          })}
        </Terra>
      </View>
      {s.pins.map((p, i) => <Pin key={i} cam={cam} lon={p.at[0]} lat={p.at[1]} text={p.text} ms={ms} at={p.atMs} until={p.untilMs} side={p.side === "left" ? "l" : "r"} color={p.color} size={p.size} />)}
    </>
  );
};
