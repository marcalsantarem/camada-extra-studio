import { useMemo } from "react";
import { random } from "remotion";
import { AdditiveBlending, BufferGeometry, CanvasTexture, Color, DoubleSide, Float32BufferAttribute, RepeatWrapping, SRGBColorSpace } from "three";
import { LibraryModel } from "./LibraryModel";
import { speckle, StylizedSet } from "./StylizedSet";
import { SetDressing } from "./SetDressing";
import { getModel } from "../../lib/modelCatalog";
import { RECIPES, type Backdrop, type Biome, type Dress, type EnvRecipe, type Feature, type Room, type WindowView } from "./biomes";

/**
 * Desenha um ambiente do catálogo (biomes.ts): chão, relevo, horizonte, objetos, clima e,
 * nos interiores, a sala inteira (piso, paredes, janelas com vista, luminárias, mobília).
 * Tudo procedural ou da biblioteca CC0. A área central (|x| < 3,5 e z > -4 ao ar livre)
 * fica livre para os personagens.
 */

type V3 = [number, number, number];
type Item = { model: string; position: V3; rotationY?: number; height?: number; scale?: number };

/** escala única dos móveis Kenney dentro das salas (proporcional ao apresentador de 2,15 m) */
const FURN = 2.4;

const rr = (seed: string) => (k: string) => random(`${seed}-${k}`);
const shade = (hex: string, k: number) => `#${new Color(hex).lerp(new Color(k > 0 ? "#FFFFFF" : "#000000"), Math.abs(k)).getHexString()}`;

/** posição espalhada fora da área dos personagens */
const scatter = (r: (k: string) => number, k: string, xMin: number, xMax: number, zMin: number, zMax: number): V3 => {
  const side = r(`${k}s`) > 0.5 ? 1 : -1;
  return [side * (xMin + r(`${k}x`) * (xMax - xMin)), 0, -(zMin + r(`${k}z`) * (zMax - zMin))];
};

/**
 * Posição dentro do que a câmera vertical (9:16) enxerga: escolhe a profundidade e sorteia x
 * dentro do cone visível (meia-largura ≈ 0,3 × distância). Perto da câmera, não invade a faixa
 * central dos personagens.
 */
const inFrame = (r: (k: string) => number, k: string, zMin: number, zMax: number): V3 => {
  const z = -(zMin + r(`${k}z`) * (zMax - zMin));
  const half = 0.3 * (7.5 - z) + 1.5;
  let x = (r(`${k}x`) * 2 - 1) * half;
  if (z > -7 && Math.abs(x) < 3) x = (x < 0 ? -1 : 1) * (3 + r(`${k}p`) * 2.5);
  return [x, 0, z];
};

// ── Texturas desenhadas ────────────────────────────────────────────────────────

const texCache = new Map<string, CanvasTexture>();
const canvasTex = (key: string, w: number, h: number, draw: (c: CanvasRenderingContext2D, w: number, h: number) => void, repeat: [number, number] = [1, 1]) => {
  const k = `${key}|${repeat.join("x")}`;
  const hit = texCache.get(k);
  if (hit) return hit;
  const cv = document.createElement("canvas");
  cv.width = w;
  cv.height = h;
  const ctx = cv.getContext("2d")!;
  draw(ctx, w, h);
  const t = new CanvasTexture(cv);
  t.colorSpace = SRGBColorSpace;
  t.wrapS = t.wrapT = RepeatWrapping;
  t.repeat.set(repeat[0], repeat[1]);
  t.anisotropy = 8;
  texCache.set(k, t);
  return t;
};

const noise = (c: CanvasRenderingContext2D, w: number, h: number, seed: string, n = 500, a = 0.06) => {
  for (let i = 0; i < n; i++) {
    const v = random(`${seed}n${i}`);
    c.fillStyle = v > 0.5 ? `rgba(255,255,255,${a})` : `rgba(0,0,0,${a})`;
    c.fillRect(random(`${seed}x${i}`) * w, random(`${seed}y${i}`) * h, 2 + v * 4, 1 + v * 2);
  }
};

const floorTex = (style: Room["floor"]["style"], color: string, rep: [number, number]) =>
  canvasTex(`floor-${style}-${color}`, 256, 256, (c, w, h) => {
    c.fillStyle = color;
    c.fillRect(0, 0, w, h);
    if (style === "tabuas") {
      for (let i = 0; i < 8; i++) {
        c.fillStyle = shade(color, (random(`pl${i}`) - 0.5) * 0.18);
        c.fillRect(0, i * 32, w, 31);
        c.fillStyle = shade(color, -0.35);
        c.fillRect(0, i * 32 + 31, w, 1.5);
        const off = random(`po${i}`) * w;
        c.fillRect(off, i * 32, 1.5, 32);
      }
    } else if (style === "ladrilho" || style === "xadrez") {
      const n = style === "xadrez" ? 4 : 4;
      const s = w / n;
      for (let i = 0; i < n; i++)
        for (let j = 0; j < n; j++) {
          c.fillStyle = style === "xadrez" ? ((i + j) % 2 ? "#2B2F36" : color) : shade(color, (random(`t${i}${j}`) - 0.5) * 0.06);
          c.fillRect(i * s, j * s, s, s);
          c.strokeStyle = shade(color, -0.25);
          c.lineWidth = 2;
          c.strokeRect(i * s, j * s, s, s);
        }
    } else if (style === "metal") {
      noise(c, w, h, "mt", 300, 0.05);
      c.strokeStyle = shade(color, 0.18);
      c.lineWidth = 3;
      for (let i = 0; i < 8; i++)
        for (let j = 0; j < 8; j++) {
          const x = i * 32 + (j % 2) * 16;
          const y = j * 32;
          c.beginPath();
          c.moveTo(x + 6, y + 10);
          c.lineTo(x + 16, y + 20);
          c.stroke();
        }
      c.strokeStyle = shade(color, -0.4);
      c.strokeRect(0, 0, w, h);
    } else {
      noise(c, w, h, style, style === "carpete" ? 1600 : 700, style === "carpete" ? 0.08 : 0.06);
    }
  }, rep);

const wallTex = (style: Room["wall"]["style"], color: string, rep: [number, number]) =>
  canvasTex(`wall-${style}-${color}`, 256, 256, (c, w, h) => {
    c.fillStyle = color;
    c.fillRect(0, 0, w, h);
    switch (style) {
      case "listras":
        for (let i = 0; i < 8; i++) {
          c.fillStyle = shade(color, i % 2 ? 0.12 : -0.04);
          c.fillRect(i * 32, 0, 18, h);
        }
        break;
      case "tijolo":
        for (let j = 0; j < 16; j++)
          for (let i = -1; i < 5; i++) {
            c.fillStyle = shade(color, (random(`b${i}${j}`) - 0.5) * 0.16);
            c.fillRect(i * 64 + (j % 2) * 32 + 2, j * 16 + 2, 60, 12);
          }
        break;
      case "azulejo":
        for (let i = 0; i < 8; i++)
          for (let j = 0; j < 8; j++) {
            c.fillStyle = shade(color, (random(`az${i}${j}`) - 0.5) * 0.06);
            c.fillRect(i * 32 + 1.5, j * 32 + 1.5, 29, 29);
          }
        c.globalCompositeOperation = "destination-over";
        c.fillStyle = shade(color, -0.2);
        c.fillRect(0, 0, w, h);
        c.globalCompositeOperation = "source-over";
        break;
      case "madeira":
        for (let i = 0; i < 6; i++) {
          c.fillStyle = shade(color, (random(`md${i}`) - 0.5) * 0.2);
          c.fillRect(i * 43, 0, 42, h);
          c.fillStyle = shade(color, -0.3);
          c.fillRect(i * 43 + 42, 0, 1.5, h);
        }
        break;
      case "metal":
        c.strokeStyle = shade(color, -0.3);
        c.lineWidth = 3;
        c.strokeRect(2, 2, w - 4, h - 4);
        c.strokeRect(2, 2, w - 4, h / 2);
        c.fillStyle = shade(color, 0.25);
        for (const [x, y] of [[12, 12], [w - 12, 12], [12, h / 2 - 10], [w - 12, h / 2 - 10], [12, h / 2 + 12], [w - 12, h / 2 + 12], [12, h - 12], [w - 12, h - 12]]) {
          c.beginPath();
          c.arc(x, y, 4, 0, Math.PI * 2);
          c.fill();
        }
        break;
      case "painel":
      case "liso":
      default:
        noise(c, w, h, "wl", 400, 0.03);
    }
  }, rep);

/** Vistas das janelas (repetem na horizontal para rolar quando o veículo anda). */
const viewTex = (view: WindowView) =>
  canvasTex(`view-${view}`, 1024, 512, (c, w, h) => {
    const sky = (a: string, b: string) => {
      const g = c.createLinearGradient(0, 0, 0, h);
      g.addColorStop(0, a);
      g.addColorStop(1, b);
      c.fillStyle = g;
      c.fillRect(0, 0, w, h);
    };
    const wrapDraw = (x: number, f: (x: number) => void) => {
      f(x);
      if (x > w - 160) f(x - w);
      if (x < 160) f(x + w);
    };
    const cloud = (x: number, y: number, s: number, col = "rgba(255,255,255,0.95)") =>
      wrapDraw(x, (xx) => {
        c.fillStyle = col;
        for (let k = 0; k < 4; k++) {
          c.beginPath();
          c.ellipse(xx + (k - 1.5) * 26 * s, y - (k % 2) * 12 * s, 30 * s, 20 * s, 0, 0, Math.PI * 2);
          c.fill();
        }
      });
    const stars = (n: number) => {
      for (let i = 0; i < n; i++) {
        c.fillStyle = `rgba(255,255,255,${0.4 + random(`vs${i}`) * 0.6})`;
        const s = 1 + random(`vz${i}`) * 2.5;
        c.fillRect(random(`vx${i}`) * w, random(`vy${i}`) * h, s, s);
      }
    };
    const hills = (y: number, col: string, amp: number, f: number, ph: number) => {
      c.fillStyle = col;
      c.beginPath();
      c.moveTo(0, h);
      for (let x = 0; x <= w; x += 8) c.lineTo(x, y - amp * (0.5 + 0.5 * Math.sin((x / w) * Math.PI * 2 * f + ph)));
      c.lineTo(w, h);
      c.fill();
    };
    switch (view) {
      case "ceu":
        sky("#7EC3EE", "#E3F4FB");
        cloud(220, 120, 1.2);
        cloud(700, 90, 0.9);
        hills(400, "#8DBE6A", 50, 2, 0.4);
        hills(440, "#6FA34B", 40, 3, 1.3);
        break;
      case "cidade":
        sky("#8CC3E8", "#EAF4FA");
        cloud(300, 90, 0.8);
        for (let i = 0; i < 30; i++) {
          const bw = 40 + random(`cb${i}`) * 60;
          const bh = 120 + random(`ch${i}`) * 300;
          const x = (i / 30) * w + random(`cx${i}`) * 20;
          c.fillStyle = shade("#7D8CA3", (random(`cc${i}`) - 0.5) * 0.3);
          c.fillRect(x, h - bh, bw, bh);
          c.fillStyle = "rgba(255,236,170,0.75)";
          for (let yy = h - bh + 10; yy < h - 10; yy += 18) for (let xx = x + 6; xx < x + bw - 8; xx += 12) if (random(`cw${i}${xx}${yy}`) > 0.55) c.fillRect(xx, yy, 6, 9);
        }
        break;
      case "estrelas":
        sky("#02030A", "#0A1030");
        stars(500);
        c.fillStyle = "#3B82C4";
        c.beginPath();
        c.arc(760, 560, 260, 0, Math.PI * 2);
        c.fill();
        c.fillStyle = "#5DAA5A";
        c.beginPath();
        c.ellipse(700, 360, 70, 40, 0.4, 0, Math.PI * 2);
        c.fill();
        break;
      case "noite":
        sky("#0B1433", "#2A3A6B");
        stars(220);
        c.fillStyle = "#F4F1DE";
        c.beginPath();
        c.arc(780, 110, 42, 0, Math.PI * 2);
        c.fill();
        hills(430, "#141C36", 50, 2, 0.2);
        break;
      case "mar":
        sky("#7EC3EE", "#E3F4FB");
        cloud(400, 110, 1);
        c.fillStyle = "#2F86B8";
        c.fillRect(0, 300, w, h - 300);
        c.fillStyle = "#F4F1DE";
        c.beginPath();
        c.moveTo(620, 300);
        c.lineTo(660, 210);
        c.lineTo(670, 300);
        c.fill();
        break;
      case "nuvens":
        sky("#4F9BE0", "#BFE2F7");
        for (let i = 0; i < 8; i++) cloud(random(`nx${i}`) * w, 80 + random(`ny${i}`) * 160, 0.7 + random(`ns${i}`) * 0.8);
        c.fillStyle = "#FFFFFF";
        for (let i = 0; i < 40; i++) {
          c.beginPath();
          c.ellipse((i / 40) * w, 470 + random(`nb${i}`) * 20, 60, 45, 0, 0, Math.PI * 2);
          c.fill();
        }
        break;
      case "paisagem":
      default:
        sky("#7EC3EE", "#E3F4FB");
        cloud(180, 100, 1);
        cloud(720, 80, 0.8);
        hills(330, "#9DBF86", 70, 2, 0.6);
        hills(380, "#7FAE5E", 50, 3, 1.9);
        for (let i = 0; i < 14; i++) {
          const x = (i / 14) * w + random(`tx${i}`) * 30;
          wrapDraw(x, (xx) => {
            c.fillStyle = "#5C3D24";
            c.fillRect(xx - 4, 330, 8, 70);
            c.fillStyle = random(`tc${i}`) > 0.5 ? "#3F7A2E" : "#4E8F38";
            c.beginPath();
            c.arc(xx, 320, 32 + random(`tr${i}`) * 16, 0, Math.PI * 2);
            c.fill();
          });
        }
        c.fillStyle = "#6B7280";
        c.fillRect(0, 430, w, 82);
        c.fillStyle = "#FFFFFF";
        for (let x = 0; x < w; x += 90) c.fillRect(x, 468, 45, 6);
    }
  });

const textTex = (text: string, color: string, bg: string) =>
  canvasTex(`txt-${text}-${color}-${bg}`, 1024, 256, (c, w, h) => {
    c.fillStyle = bg;
    c.fillRect(0, 0, w, h);
    c.font = "900 150px Arial, Helvetica, sans-serif";
    c.textAlign = "center";
    c.textBaseline = "middle";
    c.shadowColor = color;
    c.shadowBlur = 30;
    c.fillStyle = color;
    c.fillText(text, w / 2, h / 2 + 6);
  });

// ── Peças ao ar livre ──────────────────────────────────────────────────────────

const GroundPlane: React.FC<{ color: string; seed: string }> = ({ color, seed }) => {
  const map = useMemo(() => speckle(color, seed, 90), [color, seed]);
  return (
    <mesh rotation={[-Math.PI / 2, 0, 0]} receiveShadow>
      <planeGeometry args={[400, 400]} />
      <meshStandardMaterial map={map} roughness={0.95} />
    </mesh>
  );
};

const waterTex = (deep: string) =>
  canvasTex(`water-${deep}`, 256, 256, (c, w, h) => {
    c.fillStyle = deep;
    c.fillRect(0, 0, w, h);
    for (let i = 0; i < 140; i++) {
      const x = random(`wx${i}`) * w;
      const y = random(`wy${i}`) * h;
      c.strokeStyle = "#E8F6FF";
      c.globalAlpha = 0.25 + random(`wa${i}`) * 0.35;
      c.lineWidth = 2;
      c.beginPath();
      c.moveTo(x, y);
      c.quadraticCurveTo(x + 8, y - 3, x + 16 + random(`wl${i}`) * 14, y);
      c.stroke();
    }
    c.globalAlpha = 1;
  }, [40, 40]);

/** Água animada (ondinhas que deslizam) de zFrom até o horizonte. */
const Water: React.FC<{ ms: number; zFrom?: number; color?: string }> = ({ ms, zFrom = 400, color = "#2A7DB0" }) => {
  const map = waterTex(color);
  map.offset.set(ms * 0.000004, ms * 0.000012);
  const full = zFrom >= 200;
  return (
    <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.02, full ? 0 : zFrom - 200]} receiveShadow>
      <planeGeometry args={[400, 400]} />
      <meshStandardMaterial map={map} roughness={0.35} metalness={0.05} />
    </mesh>
  );
};

const Foam: React.FC<{ z: number; ms: number }> = ({ z, ms }) => (
  <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.03, z + Math.sin(ms / 900) * 0.35]}>
    <planeGeometry args={[400, 0.5]} />
    <meshBasicMaterial color="#F4FBFF" transparent opacity={0.85} toneMapped={false} />
  </mesh>
);

const Mound: React.FC<{ position: V3; r: number; h: number; color: string; stretch?: number }> = ({ position, r, h, color, stretch = 1.6 }) => (
  <mesh position={position} scale={[r * stretch, h, r]} receiveShadow castShadow>
    <sphereGeometry args={[1, 20, 10, 0, Math.PI * 2, 0, Math.PI / 2]} />
    <meshToonMaterial color={color} />
  </mesh>
);

const Patch: React.FC<{ position: V3; r: number; color: string; opacity?: number }> = ({ position, r, color, opacity = 1 }) => (
  <mesh rotation={[-Math.PI / 2, 0, 0]} position={[position[0], 0.012, position[2]]}>
    <circleGeometry args={[r, 20]} />
    <meshBasicMaterial color={color} transparent={opacity < 1} opacity={opacity} toneMapped={false} />
  </mesh>
);

const Crater: React.FC<{ position: V3; r: number; rim: string; floor: string }> = ({ position, r, rim, floor }) => (
  <group position={[position[0], 0, position[2]]}>
    <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.015, 0]}>
      <circleGeometry args={[r, 24]} />
      <meshToonMaterial color={floor} />
    </mesh>
    <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.06, 0]}>
      <torusGeometry args={[r, r * 0.16, 6, 28]} />
      <meshToonMaterial color={rim} />
    </mesh>
  </group>
);

const IceChunk: React.FC<{ position: V3; s: number; seed: string }> = ({ position, s, seed }) => (
  <mesh position={[position[0], s * 0.35, position[2]]} rotation={[random(`${seed}a`) * 0.6, random(`${seed}b`) * 6, 0]} scale={[s, s * 0.8, s * 0.9]} castShadow>
    <icosahedronGeometry args={[1, 0]} />
    <meshToonMaterial color={random(`${seed}c`) > 0.5 ? "#D6ECF7" : "#F4FAFD"} />
  </mesh>
);

const SnowyPine: React.FC<{ position: V3; h: number; ms: number; seed: string }> = ({ position, h, ms, seed }) => (
  <group>
    <LibraryModel model="lp.tree_pine" position={position} rotationY={random(seed) * 6} height={h} ms={ms} />
    <mesh position={[position[0], h * 0.86, position[2]]} castShadow>
      <coneGeometry args={[h * 0.16, h * 0.22, 7]} />
      <meshToonMaterial color="#F4FAFD" />
    </mesh>
  </group>
);

const Sandbags: React.FC<{ position: V3; rotationY: number }> = ({ position, rotationY }) => (
  <group position={position} rotation={[0, rotationY, 0]}>
    {[0, 1].map((row) =>
      Array.from({ length: 4 - row }, (_, i) => (
        <mesh key={`${row}-${i}`} position={[(i - (3 - row) / 2) * 0.62, 0.16 + row * 0.28, 0]} scale={[0.32, 0.15, 0.22]} castShadow>
          <sphereGeometry args={[1, 10, 8]} />
          <meshToonMaterial color={(i + row) % 2 ? "#B9A57A" : "#C8B488"} />
        </mesh>
      )),
    )}
  </group>
);

const BarbedWire: React.FC<{ x0: number; x1: number; z: number }> = ({ x0, x1, z }) => {
  const posts = Math.max(2, Math.round((x1 - x0) / 2.2));
  return (
    <group>
      {Array.from({ length: posts }, (_, i) => (
        <mesh key={i} position={[x0 + ((x1 - x0) * i) / (posts - 1), 0.55, z]} rotation={[0, 0, (i % 2 ? 1 : -1) * 0.12]} castShadow>
          <cylinderGeometry args={[0.05, 0.06, 1.1, 6]} />
          <meshToonMaterial color="#4B3A28" />
        </mesh>
      ))}
      {[0.35, 0.75].map((y) => (
        <mesh key={y} position={[(x0 + x1) / 2, y, z]} rotation={[0, 0, Math.PI / 2]}>
          <cylinderGeometry args={[0.012, 0.012, x1 - x0, 4]} />
          <meshBasicMaterial color="#2B2B2B" />
        </mesh>
      ))}
      {Array.from({ length: Math.round((x1 - x0) * 1.6) }, (_, i) => (
        <mesh key={`c${i}`} position={[x0 + i / 1.6, 0.55, z]} rotation={[0, Math.PI / 2, 0]}>
          <torusGeometry args={[0.28, 0.012, 4, 12]} />
          <meshBasicMaterial color="#3A3A3A" />
        </mesh>
      ))}
    </group>
  );
};

const PavingTiles: React.FC<{ seed: string; colors: [string, string, string] }> = ({ seed, colors }) => (
  <group>
    {Array.from({ length: 12 * 9 }, (_, i) => {
      const x = (i % 12) - 6;
      const z = Math.floor(i / 12) - 7;
      const v = random(`${seed}pv${i}`);
      if (v < 0.18) return null;
      return (
        <mesh key={i} rotation={[-Math.PI / 2, 0, 0]} position={[x * 1.5, 0.01 + v * 0.01, z * 1.5]} receiveShadow>
          <planeGeometry args={[1.42, 1.42]} />
          <meshToonMaterial color={v > 0.6 ? colors[0] : v > 0.35 ? colors[1] : colors[2]} />
        </mesh>
      );
    })}
  </group>
);

const Road: React.FC<{ color: string }> = ({ color }) => (
  <group>
    <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.012, -60]} receiveShadow>
      <planeGeometry args={[6, 200]} />
      <meshToonMaterial color={color} />
    </mesh>
    {Array.from({ length: 40 }, (_, i) => (
      <mesh key={i} rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.02, 8 - i * 5]}>
        <planeGeometry args={[0.16, 2.2]} />
        <meshBasicMaterial color="#F4F1DE" toneMapped={false} />
      </mesh>
    ))}
  </group>
);

const House: React.FC<{ position: V3; rotY: number; color: string; roof: string; s: number }> = ({ position, rotY, color, roof, s }) => (
  <group position={position} rotation={[0, rotY, 0]} scale={s}>
    <mesh position={[0, 1.3, 0]} castShadow receiveShadow>
      <boxGeometry args={[3.2, 2.6, 3]} />
      <meshToonMaterial color={color} />
    </mesh>
    <mesh position={[0, 3.25, 0]} rotation={[0, Math.PI / 4, 0]} castShadow>
      <coneGeometry args={[2.6, 1.4, 4]} />
      <meshToonMaterial color={roof} />
    </mesh>
    <mesh position={[0, 0.75, 1.51]}>
      <planeGeometry args={[0.7, 1.5]} />
      <meshToonMaterial color="#6B4A33" />
    </mesh>
    {[-1, 1].map((k) => (
      <mesh key={k} position={[k * 1, 1.6, 1.51]}>
        <planeGeometry args={[0.7, 0.7]} />
        <meshBasicMaterial color="#BFE3F2" toneMapped={false} />
      </mesh>
    ))}
  </group>
);

const Kelp: React.FC<{ position: V3; h: number; ms: number; i: number }> = ({ position, h, ms, i }) => {
  const seg = 6;
  const sway = Math.sin(ms / 900 + i) * 0.12;
  let node: React.ReactNode = null;
  for (let k = seg - 1; k >= 0; k--)
    node = (
      <group position={[0, k === 0 ? 0 : h / seg, 0]} rotation={[0, 0, sway]}>
        <mesh position={[0, h / seg / 2, 0]} castShadow>
          <boxGeometry args={[0.22, h / seg, 0.06]} />
          <meshToonMaterial color={i % 2 ? "#2F8F4E" : "#3FA34D"} />
        </mesh>
        {node}
      </group>
    );
  return <group position={position}>{node}</group>;
};

const CORAL = ["#FF7F50", "#FF5D8F", "#FFC857", "#B388EB", "#FF9F1C"];
const Coral: React.FC<{ position: V3; seed: string }> = ({ position, seed }) => {
  const r = rr(seed);
  const col = CORAL[Math.floor(r("c") * CORAL.length)];
  return (
    <group position={position}>
      {Array.from({ length: 5 }, (_, k) =>
        r(`t${k}`) > 0.5 ? (
          <mesh key={k} position={[(r(`x${k}`) - 0.5) * 0.8, 0.4 + r(`y${k}`) * 0.3, (r(`z${k}`) - 0.5) * 0.8]} rotation={[(r(`a${k}`) - 0.5) * 0.8, 0, (r(`b${k}`) - 0.5) * 0.8]}>
            <cylinderGeometry args={[0.05, 0.12, 0.8 + r(`h${k}`) * 0.6, 6]} />
            <meshToonMaterial color={col} />
          </mesh>
        ) : (
          <mesh key={k} position={[(r(`x${k}`) - 0.5) * 0.8, 0.25, (r(`z${k}`) - 0.5) * 0.8]} scale={[1, 0.7, 1]}>
            <sphereGeometry args={[0.25 + r(`h${k}`) * 0.2, 10, 8]} />
            <meshToonMaterial color={shade(col, 0.15)} />
          </mesh>
        ),
      )}
    </group>
  );
};

const Stars: React.FC<{ n: number; milky?: boolean; seed: string }> = ({ n, milky, seed }) => {
  const geo = useMemo(() => {
    const pts: number[] = [];
    const total = n + (milky ? n : 0);
    for (let i = 0; i < total; i++) {
      let a: number;
      let e: number;
      if (milky && i >= n) {
        // faixa da Via Láctea: arco inclinado
        const t = random(`${seed}m${i}`) * Math.PI - Math.PI / 2;
        a = t;
        e = 0.35 + Math.sin(t + 0.6) * 0.35 + (random(`${seed}mj${i}`) - 0.5) * 0.18;
      } else {
        a = random(`${seed}a${i}`) * Math.PI * 1.4 - Math.PI * 0.7;
        e = 0.04 + random(`${seed}e${i}`) * 1.4;
      }
      const d = 260;
      pts.push(Math.sin(a) * Math.cos(e) * d, Math.sin(e) * d, -Math.cos(a) * Math.cos(e) * d);
    }
    const g = new BufferGeometry();
    g.setAttribute("position", new Float32BufferAttribute(pts, 3));
    return g;
  }, [n, milky, seed]);
  return (
    <points geometry={geo}>
      <pointsMaterial color="#FFFFFF" size={4.5} sizeAttenuation={false} toneMapped={false} fog={false} />
    </points>
  );
};

const Planet: React.FC<{ color: string; ring?: boolean; pos: V3; r: number }> = ({ color, ring, pos, r }) => (
  <group position={pos}>
    <mesh>
      <sphereGeometry args={[r, 48, 32]} />
      <meshLambertMaterial color={color} emissive={color} emissiveIntensity={color === "#F4F1DE" ? 1 : 0.35} fog={false} />
    </mesh>
    {color === "#3B82C4" && (
      <mesh position={[-r * 0.25, r * 0.35, r * 0.85]} scale={[1, 0.6, 0.3]}>
        <sphereGeometry args={[r * 0.35, 16, 12]} />
        <meshLambertMaterial color="#5DAA5A" emissive="#5DAA5A" emissiveIntensity={0.3} fog={false} />
      </mesh>
    )}
    {ring && (
      <mesh rotation={[1.2, 0.2, 0]}>
        <ringGeometry args={[r * 1.4, r * 2.1, 64]} />
        <meshBasicMaterial color={shade(color, 0.3)} side={DoubleSide} transparent opacity={0.8} toneMapped={false} fog={false} />
      </mesh>
    )}
  </group>
);

const Flame: React.FC<{ position: V3; ms: number; s?: number }> = ({ position, ms, s = 1 }) => {
  const f = 1 + Math.sin(ms / 70) * 0.08 + Math.sin(ms / 130) * 0.06;
  return (
    <group position={position} scale={s}>
      {[0, 1, 2].map((k) => (
        <mesh key={k} rotation={[0, (k * Math.PI) / 3, Math.PI / 2]} position={[0, 0.08, 0]}>
          <cylinderGeometry args={[0.07, 0.07, 1, 6]} />
          <meshToonMaterial color="#5C3D24" />
        </mesh>
      ))}
      <mesh position={[0, 0.5 * f, 0]} scale={[1, f, 1]}>
        <coneGeometry args={[0.32, 1, 8]} />
        <meshBasicMaterial color="#FF8A1F" toneMapped={false} />
      </mesh>
      <mesh position={[0, 0.38 * f, 0]} scale={[1, f * 0.9, 1]}>
        <coneGeometry args={[0.18, 0.7, 8]} />
        <meshBasicMaterial color="#FFE066" toneMapped={false} />
      </mesh>
      <pointLight position={[0, 1, 0]} color="#FF9A3C" intensity={14 * f} distance={14} decay={1.4} />
    </group>
  );
};

// ── Horizonte ──────────────────────────────────────────────────────────────────

const BackdropRing: React.FC<{ kind: Backdrop; color: string; seed: string; ms: number }> = ({ kind, color, seed, ms }) => {
  const r = rr(seed);
  if (kind === "nenhum") return null;
  const special: React.ReactNode[] = [];
  if (kind === "piramides")
    [
      [-28, -120, 46],
      [16, -150, 62],
      [52, -125, 32],
    ].forEach(([x, z, s], i) =>
      special.push(
        <mesh key={`p${i}`} position={[x, (s * 0.64) / 2, z]} rotation={[0, Math.PI / 4, 0]}>
          <coneGeometry args={[s * 0.72, s * 0.64, 4]} />
          <meshToonMaterial color={shade(color, 0.08)} />
        </mesh>,
      ),
    );
  if (kind === "vulcao") {
    special.push(
      <group key="v" position={[8, 0, -150]}>
        <mesh position={[0, 30, 0]}>
          <cylinderGeometry args={[9, 70, 60, 14]} />
          <meshToonMaterial color={color} />
        </mesh>
        <mesh position={[0, 60.2, 0]} rotation={[-Math.PI / 2, 0, 0]}>
          <circleGeometry args={[8.5, 20]} />
          <meshBasicMaterial color="#FF6A00" toneMapped={false} />
        </mesh>
        {Array.from({ length: 7 }, (_, k) => {
          const t = ((ms / 6000 + k / 7) % 1) * 1;
          return (
            <mesh key={k} position={[Math.sin(k * 2.1) * 4 + t * 12, 64 + t * 40, 0]} scale={4 + t * 14}>
              <sphereGeometry args={[1, 10, 8]} />
              <meshToonMaterial color="#5B5552" transparent opacity={0.85 - t * 0.6} />
            </mesh>
          );
        })}
      </group>,
    );
  }
  if (kind === "muralha") {
    special.push(
      <group key="m" position={[0, 0, -42]}>
        <mesh position={[0, 4, 0]}>
          <boxGeometry args={[70, 8, 3]} />
          <meshToonMaterial color={color} />
        </mesh>
        {Array.from({ length: 30 }, (_, k) => (
          <mesh key={k} position={[-34 + k * 2.4, 8.6, 0]}>
            <boxGeometry args={[1.2, 1.2, 3]} />
            <meshToonMaterial color={color} />
          </mesh>
        ))}
        {[-24, -6, 10, 26].map((x, k) => (
          <group key={`t${k}`} position={[x, 0, 1]}>
            <mesh position={[0, 7, 0]}>
              <cylinderGeometry args={[3, 3.3, 14, 12]} />
              <meshToonMaterial color={shade(color, -0.06)} />
            </mesh>
            <mesh position={[0, 16.5, 0]}>
              <coneGeometry args={[3.8, 5, 12]} />
              <meshToonMaterial color="#5B6E9C" />
            </mesh>
            <mesh position={[0, 20, 0]}>
              <planeGeometry args={[1.6, 1]} />
              <meshBasicMaterial color={k % 2 ? "#C0392B" : "#F2C94C"} side={DoubleSide} toneMapped={false} />
            </mesh>
          </group>
        ))}
      </group>,
    );
  }
  if (kind === "arquibancada") {
    const crowd = canvasTex("crowd", 512, 256, (c, w, h) => {
      c.fillStyle = "#2C3550";
      c.fillRect(0, 0, w, h);
      const cols = ["#F2C94C", "#2F80ED", "#EB5757", "#FFFFFF", "#27AE60", "#F2994A"];
      for (let i = 0; i < 2400; i++) {
        c.fillStyle = cols[Math.floor(random(`cr${i}`) * cols.length)];
        c.beginPath();
        c.arc(random(`cx${i}`) * w, random(`cy${i}`) * h, 2.5, 0, Math.PI * 2);
        c.fill();
      }
    });
    crowd.repeat.set(6, 1);
    special.push(
      <group key="a">
        {[0, 1, 2, 3].map((k) => (
          <mesh key={k} position={[0, 2 + k * 3.4, -36 - k * 4]} rotation={[-0.75, 0, 0]}>
            <planeGeometry args={[110, 5.5]} />
            <meshBasicMaterial map={crowd} toneMapped={false} />
          </mesh>
        ))}
        <mesh position={[0, 17, -52]}>
          <boxGeometry args={[110, 4, 1]} />
          <meshToonMaterial color="#9CA3AF" />
        </mesh>
        {[-30, 30].map((x) => (
          <group key={x} position={[x, 0, -48]}>
            <mesh position={[0, 14, 0]}>
              <cylinderGeometry args={[0.4, 0.5, 28, 8]} />
              <meshToonMaterial color="#9CA3AF" />
            </mesh>
            <mesh position={[0, 28.5, 0.5]}>
              <boxGeometry args={[6, 3, 0.5]} />
              <meshBasicMaterial color="#FFFBEA" toneMapped={false} />
            </mesh>
          </group>
        ))}
      </group>,
    );
    return <group>{special}</group>;
  }
  if (kind === "morro") {
    special.push(<Mound key="mh" position={[0, 0, -95]} r={60} h={38} color="#6E8B4A" stretch={1.6} />);
    for (let k = 0; k < 140; k++) {
      const x = (r(`mx${k}`) - 0.5) * 150;
      const z = -95 + 36 + r(`mz${k}`) * 10 - Math.abs(x) * 0.05;
      const hh = 38 * Math.sqrt(Math.max(0, 1 - (x / 96) ** 2 - ((z + 95) / 60) ** 2));
      if (hh < 2) continue;
      const cols = ["#E9C46A", "#F4A261", "#E76F51", "#8ECAE6", "#D9D9D9", "#B5523B", "#F2E8CF"];
      special.push(
        <mesh key={`b${k}`} position={[x, hh - 0.5 + 1.2, z - r(`mzz${k}`) * 20]}>
          <boxGeometry args={[2.6 + r(`mw${k}`) * 2, 2.4, 2.6]} />
          <meshToonMaterial color={cols[Math.floor(r(`mc${k}`) * cols.length)]} />
        </mesh>,
      );
    }
  }
  if (kind === "casinhas") {
    for (let k = 0; k < 18; k++) {
      const a = -1.2 + (2.4 * k) / 18;
      const dd = 70 + r(`hd${k}`) * 20;
      special.push(<House key={`h${k}`} position={[Math.sin(a) * dd, 0, -Math.cos(a) * dd]} rotY={-a} color={["#F4EFE6", "#F2C46D", "#8ECAE6", "#E9A1A1"][k % 4]} roof="#B5523B" s={1.6} />);
    }
    special.push(
      <group key="ch" position={[14, 0, -80]}>
        <mesh position={[0, 6, 0]}>
          <boxGeometry args={[4, 12, 4]} />
          <meshToonMaterial color="#F4EFE6" />
        </mesh>
        <mesh position={[0, 14, 0]} rotation={[0, Math.PI / 4, 0]}>
          <coneGeometry args={[3, 4, 4]} />
          <meshToonMaterial color="#B5523B" />
        </mesh>
      </group>,
    );
  }
  const n = kind === "skyline" ? 26 : 16;
  return (
    <group>
      {special}
      {Array.from({ length: n }, (_, i) => {
        const a = -1.45 + (2.9 * (i + r(`a${i}`) * 0.6)) / n;
        const dd = 120 + r(`d${i}`) * 60;
        const x = Math.sin(a) * dd;
        const z = -Math.cos(a) * dd;
        const s = 0.7 + r(`s${i}`) * 0.7;
        switch (kind) {
          case "dunas":
          case "piramides":
            return <Mound key={i} position={[x, 0, z]} r={18 * s} h={6 * s} color={color} stretch={2.4} />;
          case "colinas":
          case "casinhas":
          case "morro":
          case "muralha":
            return <Mound key={i} position={[x, 0, z]} r={22 * s} h={9 * s} color={kind === "colinas" ? color : "#6C8F4A"} stretch={1.8} />;
          case "copas":
            return (
              <group key={i}>
                <Mound position={[x, 0, z]} r={20 * s} h={12 * s} color={color} stretch={1.5} />
                {[0, 1, 2].map((k) => (
                  <mesh key={k} position={[x + (k - 1) * 9 * s, 9 * s + r(`ch${i}${k}`) * 4, z + 2]}>
                    <icosahedronGeometry args={[7 * s, 0]} />
                    <meshToonMaterial color={color} />
                  </mesh>
                ))}
              </group>
            );
          case "mar":
            return i % 4 === 0 ? <Mound key={i} position={[x, 0, z]} r={10 * s} h={5 * s} color="#5E8F55" stretch={2.2} /> : null;
          case "skyline":
            return (
              <mesh key={i} position={[x, (14 + r(`h${i}`) * 26) / 2, z]}>
                <boxGeometry args={[8 + r(`w${i}`) * 8, 14 + r(`h${i}`) * 26, 8]} />
                <meshToonMaterial color={color} />
              </mesh>
            );
          case "crateras":
            return <Mound key={i} position={[x, 0, z]} r={16 * s} h={4 * s} color={color} stretch={2.6} />;
          case "mesas": {
            const h = 18 + r(`mh${i}`) * 26;
            return (
              <group key={i} position={[x, 0, z]}>
                <mesh position={[0, h / 2, 0]}>
                  <cylinderGeometry args={[12 * s, 15 * s, h, 7]} />
                  <meshToonMaterial color={color} />
                </mesh>
                <mesh position={[0, h * 0.55, 0]}>
                  <cylinderGeometry args={[13.1 * s, 13.6 * s, h * 0.12, 7]} />
                  <meshToonMaterial color={shade(color, 0.15)} />
                </mesh>
              </group>
            );
          }
          case "vulcao":
            return <Mound key={i} position={[x, 0, z]} r={18 * s} h={8 * s} color={color} stretch={1.8} />;
          default: {
            const h = (kind === "icebergs" ? 14 : 34) * s + r(`ph${i}`) * 14;
            const base = kind === "icebergs" ? 14 * s : 22 * s;
            const snowCap = kind === "montanhas_neve" || kind === "picos";
            return (
              <group key={i} position={[x, 0, z]}>
                <mesh position={[0, h / 2, 0]} rotation={[0, r(`pr${i}`) * 3, 0]}>
                  <coneGeometry args={[base, h, kind === "icebergs" ? 5 : 6]} />
                  <meshToonMaterial color={color} />
                </mesh>
                {snowCap && (
                  <mesh position={[0, h * 0.82, 0]} rotation={[0, r(`pr${i}`) * 3, 0]}>
                    <coneGeometry args={[base * 0.36, h * 0.36, 6]} />
                    <meshToonMaterial color="#F4FAFD" />
                  </mesh>
                )}
              </group>
            );
          }
        }
      })}
    </group>
  );
};

// ── Clima ──────────────────────────────────────────────────────────────────────

const Weather: React.FC<{ kind: NonNullable<EnvRecipe["weather"]>; ms: number; seed: string }> = ({ kind, ms, seed }) => {
  const r = rr(seed);
  const t = ms / 1000;
  const n = { neve: 220, poeira: 90, cinzas: 140, folhas: 40, vagalumes: 50 }[kind];
  return (
    <group>
      {Array.from({ length: n }, (_, i) => {
        const span = 9;
        const fall = { neve: 0.6 + r(`v${i}`) * 0.6, poeira: 0.15 + r(`v${i}`) * 0.2, cinzas: 0.3 + r(`v${i}`) * 0.3, folhas: 0.5 + r(`v${i}`) * 0.4, vagalumes: 0 }[kind];
        const ember = kind === "cinzas" && i % 5 === 0;
        let y = ember ? (r(`y${i}`) * span + t * 0.8) % span : span - ((r(`y${i}`) * span + t * fall) % span);
        if (kind === "vagalumes") y = 0.4 + r(`y${i}`) * 2.6 + Math.sin(t * 1.3 + i) * 0.25;
        const drift = Math.sin(t * 0.8 + i) * (kind === "folhas" ? 0.9 : 0.4) + (kind === "poeira" ? t * 0.6 : 0);
        const x = ((((r(`x${i}`) - 0.5) * 24 + drift) % 24) + 24) % 24 - 12;
        const z = 4 - r(`z${i}`) * 22;
        if (kind === "folhas")
          return (
            <mesh key={i} position={[x, y, z]} rotation={[t * 2 + i, t * 1.5 + i, 0]}>
              <planeGeometry args={[0.16, 0.1]} />
              <meshBasicMaterial color={i % 3 ? "#D9822B" : "#B5523B"} side={DoubleSide} toneMapped={false} />
            </mesh>
          );
        const col = { neve: "#FFFFFF", poeira: "#E9D9B4", cinzas: ember ? "#FF8A1F" : "#8A8682", vagalumes: "#FFF27A", folhas: "" }[kind];
        const blink = kind === "vagalumes" ? 0.35 + 0.65 * Math.max(0, Math.sin(t * 3 + i * 1.7)) : 1;
        return (
          <mesh key={i} position={[x, y, z]}>
            <sphereGeometry args={[kind === "neve" ? 0.05 + r(`s${i}`) * 0.04 : kind === "vagalumes" ? 0.05 : 0.035, 6, 4]} />
            <meshBasicMaterial color={col} transparent opacity={(kind === "poeira" ? 0.45 : 0.9) * blink} toneMapped={false} />
          </mesh>
        );
      })}
    </group>
  );
};

// ── Salas ──────────────────────────────────────────────────────────────────────

const Window: React.FC<{ x: number; y: number; z: number; w: number; h: number; view: WindowView; frame: string; oval?: boolean; cross?: boolean }> = ({ x, y, z, w, h, view, frame, oval, cross }) => {
  const map = viewTex(view);
  const fw = 0.12;
  return (
    <group position={[x, y, z]}>
      {oval ? (
        <>
          <mesh scale={[w / 2, h / 2, 1]} position={[0, 0, 0.01]}>
            <circleGeometry args={[1, 32]} />
            <meshBasicMaterial map={map} toneMapped={false} />
          </mesh>
          <mesh scale={[w / 2, h / 2, 1]} position={[0, 0, 0.03]}>
            <ringGeometry args={[0.92, 1.18, 32]} />
            <meshToonMaterial color={frame} />
          </mesh>
        </>
      ) : (
        <>
          <mesh position={[0, 0, 0.01]}>
            <planeGeometry args={[w, h]} />
            <meshBasicMaterial map={map} toneMapped={false} />
          </mesh>
          {[
            [0, h / 2, w + fw, fw],
            [0, -h / 2, w + fw * 2.2, fw * 1.6],
            [-w / 2, 0, fw, h],
            [w / 2, 0, fw, h],
            ...(cross ? [[0, 0, fw * 0.6, h] as number[], [0, 0, w, fw * 0.6] as number[]] : []),
          ].map(([px, py, sx, sy], k) => (
            <mesh key={k} position={[px, py, 0.05]}>
              <boxGeometry args={[sx, sy, 0.1]} />
              <meshToonMaterial color={frame} />
            </mesh>
          ))}
        </>
      )}
    </group>
  );
};

/** x das janelas/quadros na parede do fundo, dentro da parte que a câmera vertical enxerga */
const slots = (n: number, span: number) => (n === 1 ? [span * 0.62] : Array.from({ length: n }, (_, i) => -span + (2 * span * i) / (n - 1)));

const RoomShell: React.FC<{ room: Room; ms: number; vehicle: boolean }> = ({ room, ms, vehicle }) => {
  const { w: W, back: B, h: H } = room;
  const front = 14;
  const len = B + front;
  const zc = (front - B) / 2;
  const floorMap = floorTex(room.floor.style, room.floor.color, [W / 2, len / 2]);
  const wallMap = wallTex(room.wall.style, room.wall.color, [W / 2, H / 2]);
  const sideMap = wallTex(room.wall.style, room.wall.color, [len / 2, H / 2]);
  const ceil = shade(room.wall.color, room.wall.style === "metal" ? -0.15 : 0.12);
  const view = room.windows?.view;
  if (room.windows?.scroll && view) {
    const speed = { paisagem: 0.35, cidade: 0.22, nuvens: 0.02, estrelas: 0.015, ceu: 0.1, noite: 0.1, mar: 0.05 }[view];
    viewTex(view).offset.x = (ms / 1000) * speed;
  }
  const span = Math.min(W / 2 - 1.6, 3.4);
  return (
    <group>
      <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0, zc]} receiveShadow>
        <planeGeometry args={[W, len]} />
        <meshStandardMaterial map={floorMap} roughness={room.floor.style === "metal" ? 0.5 : 0.85} metalness={room.floor.style === "metal" ? 0.3 : 0} />
      </mesh>
      <mesh position={[0, H / 2, -B]} receiveShadow>
        <planeGeometry args={[W, H]} />
        <meshStandardMaterial map={wallMap} roughness={0.9} />
      </mesh>
      {[-1, 1].map((s) => (
        <mesh key={s} position={[s * (W / 2), H / 2, zc]} rotation={[0, -s * (Math.PI / 2), 0]} receiveShadow>
          <planeGeometry args={[len, H]} />
          <meshStandardMaterial map={sideMap} roughness={0.9} />
        </mesh>
      ))}
      <mesh position={[0, H, zc]} rotation={[Math.PI / 2, 0, 0]}>
        <planeGeometry args={[W, len]} />
        <meshStandardMaterial color={ceil} roughness={0.95} />
      </mesh>
      {/* rodapé */}
      <mesh position={[0, 0.09, -B + 0.03]}>
        <boxGeometry args={[W, 0.18, 0.06]} />
        <meshToonMaterial color={shade(room.wall.color, -0.35)} />
      </mesh>
      {room.wall.style === "painel" && (
        <>
          <mesh position={[0, 0.6, -B + 0.025]}>
            <boxGeometry args={[W, 1.2, 0.05]} />
            <meshStandardMaterial color={shade(room.wall.color, -0.18)} roughness={0.85} />
          </mesh>
          <mesh position={[0, 1.22, -B + 0.05]}>
            <boxGeometry args={[W, 0.07, 0.08]} />
            <meshToonMaterial color={shade(room.wall.color, -0.32)} />
          </mesh>
        </>
      )}
      {!vehicle && view && slots(room.windows!.n, span).map((x, i) => <Window key={i} x={x} y={Math.min(2.7, H - 1.3)} z={-B} w={1.9} h={1.7} view={view} frame="#F4EFE6" cross />)}
      <Lamps room={room} ms={ms} />
    </group>
  );
};

const Lamps: React.FC<{ room: Room; ms: number }> = ({ room }) => {
  const { back: B, h: H, lamps } = room;
  if (lamps === "nenhuma") return <pointLight position={[0, H - 0.3, 2]} intensity={8} distance={12} decay={1} color="#FFF4E0" />;
  const xs = [-2.4, 2.4];
  return (
    <group>
      {lamps === "pendentes" &&
        xs.map((x) => (
          <group key={x} position={[x, H, -B + 2]}>
            <mesh position={[0, -0.6, 0]}>
              <cylinderGeometry args={[0.012, 0.012, 1.2, 4]} />
              <meshBasicMaterial color="#222" />
            </mesh>
            <mesh position={[0, -1.35, 0]}>
              <coneGeometry args={[0.45, 0.4, 16, 1, true]} />
              <meshToonMaterial color="#2F3A2F" side={DoubleSide} />
            </mesh>
            <mesh position={[0, -1.5, 0]}>
              <sphereGeometry args={[0.14, 12, 8]} />
              <meshBasicMaterial color="#FFE7A8" toneMapped={false} />
            </mesh>
          </group>
        ))}
      {lamps === "fluorescente" &&
        [-B + 1.5, -B + 4, 1.5].map((z) =>
          xs.map((x) => (
            <mesh key={`${x}${z}`} position={[x * 0.8, H - 0.03, z]} rotation={[Math.PI / 2, 0, 0]}>
              <planeGeometry args={[0.5, 2.2]} />
              <meshBasicMaterial color="#F4FBFF" toneMapped={false} />
            </mesh>
          )),
        )}
      {lamps === "spots" &&
        [-3, -1, 1, 3].map((x) =>
          [-B + 1.6, -B + 3.6].map((z) => (
            <mesh key={`${x}${z}`} position={[x, H - 0.02, z]} rotation={[Math.PI / 2, 0, 0]}>
              <circleGeometry args={[0.16, 16]} />
              <meshBasicMaterial color="#FFF6DA" toneMapped={false} />
            </mesh>
          )),
        )}
      <pointLight position={[0, H - 0.6, -B + 2]} intensity={lamps === "pendentes" ? 6 : 2.5} distance={16} decay={1} color={lamps === "pendentes" ? "#FFD9A0" : "#F4F8FF"} />
    </group>
  );
};

const Box: React.FC<{ p: V3; s: V3; c: string; rot?: number; basic?: boolean }> = ({ p, s, c, rot = 0, basic }) => (
  <mesh position={p} rotation={[0, rot, 0]} castShadow={!basic} receiveShadow>
    <boxGeometry args={s} />
    {basic ? <meshBasicMaterial color={c} toneMapped={false} /> : <meshToonMaterial color={c} />}
  </mesh>
);

const Cyl: React.FC<{ p: V3; r: number; h: number; c: string; r2?: number; seg?: number; basic?: boolean }> = ({ p, r, h, c, r2, seg = 16, basic }) => (
  <mesh position={p} castShadow={!basic}>
    <cylinderGeometry args={[r, r2 ?? r, h, seg]} />
    {basic ? <meshBasicMaterial color={c} toneMapped={false} /> : <meshToonMaterial color={c} />}
  </mesh>
);

const spinesTex = () =>
  canvasTex("spines", 512, 512, (c, w, h) => {
    c.fillStyle = "#5B3A24";
    c.fillRect(0, 0, w, h);
    const cols = ["#8E3B36", "#2F5D8A", "#2E7D4F", "#C49A3A", "#6B4A8A", "#B5523B", "#E8DCC2", "#1F2937"];
    for (let row = 0; row < 4; row++) {
      let x = 6;
      const y0 = row * 128 + 14;
      while (x < w - 10) {
        const bw = 10 + random(`bw${row}${x}`) * 14;
        const bh = 86 + random(`bh${row}${x}`) * 26;
        c.fillStyle = cols[Math.floor(random(`bc${row}${x}`) * cols.length)];
        c.fillRect(x, y0 + 112 - bh, bw, bh);
        c.fillStyle = "rgba(255,255,255,0.35)";
        c.fillRect(x + 2, y0 + 112 - bh + 10, bw - 4, 3);
        x += bw + 1.5;
      }
      c.fillStyle = "#3E2718";
      c.fillRect(0, row * 128 + 126, w, 10);
    }
  });

const productsTex = () =>
  canvasTex("products", 512, 512, (c, w, h) => {
    c.fillStyle = "#E5E7EB";
    c.fillRect(0, 0, w, h);
    const cols = ["#EF4444", "#F59E0B", "#22C55E", "#3B82F6", "#A855F7", "#F97316", "#FDE68A", "#14B8A6"];
    for (let row = 0; row < 5; row++) {
      let x = 4;
      const y0 = row * 102 + 8;
      while (x < w - 8) {
        const bw = 18 + random(`pw${row}${x}`) * 22;
        const bh = 50 + random(`ph${row}${x}`) * 34;
        const col = cols[Math.floor(random(`pc${row}${x}`) * cols.length)];
        c.fillStyle = col;
        const round = random(`pr${row}${x}`) > 0.6;
        if (round) {
          c.fillRect(x, y0 + 88 - bh + 6, bw, bh - 6);
          c.beginPath();
          c.ellipse(x + bw / 2, y0 + 88 - bh + 6, bw / 2, 6, 0, 0, Math.PI * 2);
          c.fill();
        } else c.fillRect(x, y0 + 88 - bh, bw, bh);
        c.fillStyle = "rgba(255,255,255,0.75)";
        c.fillRect(x + 3, y0 + 88 - bh * 0.6, bw - 6, bh * 0.22);
        x += bw + 3;
      }
      c.fillStyle = "#9CA3AF";
      c.fillRect(0, row * 102 + 96, w, 6);
    }
  });

const artTex = (i: number) =>
  canvasTex(`art${i}`, 256, 320, (c, w, h) => {
    const kind = i % 3;
    if (kind === 0) {
      const g = c.createLinearGradient(0, 0, 0, h);
      g.addColorStop(0, "#F2C46D");
      g.addColorStop(1, "#E76F51");
      c.fillStyle = g;
      c.fillRect(0, 0, w, h);
      c.fillStyle = "#264653";
      c.beginPath();
      c.moveTo(0, h);
      c.lineTo(w * 0.35, h * 0.45);
      c.lineTo(w * 0.6, h * 0.7);
      c.lineTo(w * 0.85, h * 0.4);
      c.lineTo(w, h);
      c.fill();
      c.fillStyle = "#FFF3C4";
      c.beginPath();
      c.arc(w * 0.7, h * 0.22, 28, 0, Math.PI * 2);
      c.fill();
    } else if (kind === 1) {
      c.fillStyle = "#3D5A80";
      c.fillRect(0, 0, w, h);
      c.fillStyle = "#E0C9A6";
      c.beginPath();
      c.ellipse(w / 2, h * 0.42, 62, 80, 0, 0, Math.PI * 2);
      c.fill();
      c.fillStyle = "#3B2A1A";
      c.beginPath();
      c.ellipse(w / 2, h * 0.3, 70, 50, 0, Math.PI, 0);
      c.fill();
      c.fillStyle = "#1F2937";
      c.fillRect(w * 0.22, h * 0.72, w * 0.56, h * 0.28);
    } else {
      c.fillStyle = "#F4EFE6";
      c.fillRect(0, 0, w, h);
      [["#E63946", 30, 40, 120, 110], ["#1D3557", 140, 150, 90, 140], ["#F1C40F", 40, 190, 80, 90]].forEach(([col, x, y, ww, hh]) => {
        c.fillStyle = col as string;
        c.fillRect(x as number, y as number, ww as number, hh as number);
      });
      c.strokeStyle = "#111";
      c.lineWidth = 8;
      c.strokeRect(0, 0, w, h);
    }
  });

const chalkTex = () =>
  canvasTex("chalk", 1024, 400, (c, w, h) => {
    c.fillStyle = "#2E5A44";
    c.fillRect(0, 0, w, h);
    noise(c, w, h, "ck", 800, 0.04);
    c.fillStyle = "rgba(255,255,255,0.88)";
    c.font = "italic 64px 'Comic Sans MS', Arial";
    c.fillText("E = mc²", 60, 110);
    c.fillText("a² + b² = c²", 520, 120);
    c.font = "56px 'Comic Sans MS', Arial";
    c.fillText("2 + 2 = 4", 80, 250);
    c.fillText("H₂O", 560, 270);
    c.strokeStyle = "rgba(255,255,255,0.8)";
    c.lineWidth = 4;
    c.beginPath();
    c.arc(860, 270, 60, 0, Math.PI * 2);
    c.stroke();
    c.beginPath();
    c.moveTo(60, 330);
    c.lineTo(420, 330);
    c.stroke();
  });

const stainedTex = () =>
  canvasTex("stained", 256, 512, (c, w, h) => {
    const cols = ["#E63946", "#457B9D", "#F1C40F", "#2A9D8F", "#8E44AD", "#F4A261"];
    for (let i = 0; i < 90; i++) {
      c.fillStyle = cols[Math.floor(random(`sg${i}`) * cols.length)];
      c.beginPath();
      const x = random(`sx${i}`) * w;
      const y = random(`sy${i}`) * h;
      c.moveTo(x, y);
      for (let k = 0; k < 4; k++) c.lineTo(x + (random(`s${i}${k}a`) - 0.5) * 120, y + (random(`s${i}${k}b`) - 0.5) * 120);
      c.fill();
    }
    c.strokeStyle = "#1F2937";
    c.lineWidth = 5;
    for (let i = 0; i < 40; i++) {
      c.beginPath();
      c.moveTo(random(`l${i}a`) * w, random(`l${i}b`) * h);
      c.lineTo(random(`l${i}c`) * w, random(`l${i}d`) * h);
      c.stroke();
    }
  });

const screenTex = (kind: "ecg" | "ui" | "tv") =>
  canvasTex(`screen-${kind}`, 512, 256, (c, w, h) => {
    c.fillStyle = kind === "tv" ? "#0B1A3A" : "#03130B";
    c.fillRect(0, 0, w, h);
    if (kind === "ecg") {
      c.strokeStyle = "#39FF88";
      c.lineWidth = 4;
      c.beginPath();
      for (let x = 0; x <= w; x += 4) {
        const ph = (x % 128) / 128;
        const y = ph > 0.45 && ph < 0.5 ? h * 0.15 : ph > 0.5 && ph < 0.55 ? h * 0.8 : h / 2 + Math.sin(x / 9) * 4;
        if (x === 0) c.moveTo(x, y);
        else c.lineTo(x, y);
      }
      c.stroke();
    } else if (kind === "ui") {
      c.strokeStyle = "#5EEAD4";
      c.lineWidth = 3;
      c.strokeRect(10, 10, w - 20, h - 20);
      for (let i = 0; i < 12; i++) {
        c.fillStyle = i % 3 ? "#5EEAD4" : "#F59E0B";
        c.fillRect(30 + i * 36, h - 40 - random(`ui${i}`) * 150, 22, 10 + random(`ui${i}`) * 150);
      }
      c.beginPath();
      c.arc(w - 90, 80, 50, 0, Math.PI * 1.5);
      c.stroke();
    } else {
      const g = c.createLinearGradient(0, 0, w, h);
      g.addColorStop(0, "#1E3A8A");
      g.addColorStop(1, "#7C3AED");
      c.fillStyle = g;
      c.fillRect(0, 0, w, h);
      c.fillStyle = "rgba(255,255,255,0.15)";
      for (let i = 0; i < 10; i++) c.fillRect(0, i * 26, w, 8);
      c.fillStyle = "#F59E0B";
      c.beginPath();
      c.arc(w / 2, h / 2, 46, 0, Math.PI * 2);
      c.fill();
    }
  });

// ── Desenho das peças (features) ───────────────────────────────────────────────

const FeatureView: React.FC<{ f: Feature; seed: string; ms: number; room?: Room; recipe: EnvRecipe; dressing: boolean }> = ({ f, seed, ms, room, recipe, dressing }) => {
  const r = rr(`${seed}${f.t}`);
  // metade dos itens no quadro, metade espalhada ao redor (aparece quando a câmera gira/abre)
  const near = (k: string, xMin: number, xMax: number, zMin: number, zMax: number) =>
    r(`${k}q`) < 0.6 ? inFrame(r, k, Math.max(zMin, 2), Math.min(zMax, 40)) : scatter(r, k, xMin, xMax, zMin, zMax);
  const B = room?.back ?? 5;
  const H = room?.h ?? 5;
  const W = room?.w ?? 14;
  const t = ms / 1000;
  switch (f.t) {
    case "montes":
      return <>{Array.from({ length: f.n }, (_, i) => <Mound key={i} position={r(`mq${i}`) < 0.5 ? inFrame(r, `m${i}`, 22, 70) : scatter(r, `m${i}`, 10, 60, 18, 80)} r={f.r[0] + r(`r${i}`) * (f.r[1] - f.r[0])} h={f.h[0] + r(`h${i}`) * (f.h[1] - f.h[0])} color={f.color} stretch={f.stretch} />)}</>;
    case "manchas":
      return <>{Array.from({ length: f.n }, (_, i) => <Patch key={i} position={near(`p${i}`, 3.5, 30, 1, 40)} r={f.r[0] + r(`r${i}`) * (f.r[1] - f.r[0])} color={f.color} opacity={f.opacity} />)}</>;
    case "crateras":
      return <>{Array.from({ length: f.n }, (_, i) => <Crater key={i} position={near(`c${i}`, 3.8, 34, 2, 44)} r={f.r[0] + r(`r${i}`) * (f.r[1] - f.r[0])} rim={f.rim} floor={f.floor} />)}</>;
    case "gelo":
      return <>{Array.from({ length: f.n }, (_, i) => <IceChunk key={i} position={near(`i${i}`, 4.5, 24, 3, 30)} s={0.5 + r(`s${i}`) * 1.4} seed={`${seed}ic${i}`} />)}</>;
    case "pinheiros_neve":
      return dressing ? <>{Array.from({ length: f.n }, (_, i) => <SnowyPine key={i} position={near(`t${i}`, 8, 34, 10, 45)} h={4.5 + r(`h${i}`) * 2.5} ms={ms} seed={`${seed}tp${i}`} />)}</> : null;
    case "agua":
      return <Water ms={ms} zFrom={f.zFrom} color={f.color} />;
    case "espuma":
      return <Foam z={f.z} ms={ms} />;
    case "plantacao":
      return (
        <group>
          {Array.from({ length: 44 }, (_, i) => {
            const x = -30 + i * 1.4;
            const center = Math.abs(x) < 3.2;
            const z0 = center ? -5.5 : 4;
            const len = 70 + z0;
            return (
              <group key={i}>
                <mesh rotation={[-Math.PI / 2, 0, 0]} position={[x, 0.015, z0 - len / 2]}>
                  <planeGeometry args={[1.1, len]} />
                  <meshToonMaterial color={f.soil} />
                </mesh>
                <mesh position={[x, 0.28, z0 - len / 2]} castShadow>
                  <boxGeometry args={[0.55, 0.56, len]} />
                  <meshToonMaterial color={i % 2 ? f.color : shade(f.color, 0.1)} />
                </mesh>
              </group>
            );
          })}
        </group>
      );
    case "lajotas":
      return <PavingTiles seed={seed} colors={f.colors} />;
    case "sacos_areia":
      return dressing ? (
        <>
          <Sandbags position={[-3.2, 0, -5.5]} rotationY={0.3} />
          <Sandbags position={[3.4, 0, -6.5]} rotationY={-0.25} />
          <Sandbags position={[0.4, 0, -11]} rotationY={0.1} />
        </>
      ) : null;
    case "arame":
      return dressing ? (
        <>
          <BarbedWire x0={-9} x1={-1} z={-8.5} />
          <BarbedWire x0={1.5} x1={9} z={-9.5} />
        </>
      ) : null;
    case "estrada":
      return <Road color={f.color ?? "#4A4F57"} />;
    case "casas":
      return (
        <group>
          {Array.from({ length: f.n }, (_, i) => {
            const back = i < f.n / 2;
            const k = back ? i : i - Math.ceil(f.n / 2);
            const pos: V3 = back ? [-10 + k * 5.2 + (r(`hx${i}`) - 0.5), 0, -15 - r(`hz${i}`) * 3] : [(k % 2 ? 1 : -1) * 7.5, 0, -3 - Math.floor(k / 2) * 6.5];
            return <House key={i} position={pos} rotY={back ? 0 : (k % 2 ? -1 : 1) * (Math.PI / 2)} color={f.colors[i % f.colors.length]} roof={f.roof} s={1} />;
          })}
        </group>
      );
    case "barracos": {
      const cols = ["#E9C46A", "#F4A261", "#E76F51", "#8ECAE6", "#D9D9D9", "#B5523B", "#F2E8CF", "#C97C5D"];
      const hill = (x: number, z: number) => 16 * Math.sqrt(Math.max(0, 1 - (x / 70) ** 2 - ((z + 50) / 36) ** 2));
      return (
        <group>
          <Mound position={[0, 0, -50]} r={36} h={16} color="#7E8F4E" stretch={1.95} />
          {Array.from({ length: 90 }, (_, i) => {
            const x = (r(`bx${i}`) - 0.5) * 50;
            const z = -14 - r(`bz${i}`) * 26;
            const y = hill(x, z);
            const s = 2 + r(`bs${i}`) * 1.4;
            return (
              <group key={i} position={[x, y + s / 2 - 0.3, z]}>
                <mesh castShadow receiveShadow>
                  <boxGeometry args={[s * 1.1, s, s]} />
                  <meshToonMaterial color={cols[Math.floor(r(`bc${i}`) * cols.length)]} />
                </mesh>
                <mesh position={[0, 0.1, s / 2 + 0.01]}>
                  <planeGeometry args={[s * 0.3, s * 0.3]} />
                  <meshBasicMaterial color="#2B2F36" />
                </mesh>
              </group>
            );
          })}
        </group>
      );
    }
    case "campo_futebol":
      return (
        <group>
          {Array.from({ length: 14 }, (_, i) => (
            <mesh key={i} rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.011, 6 - i * 3]}>
              <planeGeometry args={[80, 1.5]} />
              <meshBasicMaterial color="#2F8A30" transparent opacity={0.35} />
            </mesh>
          ))}
          <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.02, -8]}>
            <ringGeometry args={[4.4, 4.6, 48]} />
            <meshBasicMaterial color="#FFFFFF" toneMapped={false} />
          </mesh>
          <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.02, -8]}>
            <planeGeometry args={[60, 0.15]} />
            <meshBasicMaterial color="#FFFFFF" toneMapped={false} />
          </mesh>
          <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.02, -20]}>
            <planeGeometry args={[20, 0.15]} />
            <meshBasicMaterial color="#FFFFFF" toneMapped={false} />
          </mesh>
          {[-10, 10].map((x) => (
            <mesh key={x} rotation={[-Math.PI / 2, 0, 0]} position={[x, 0.02, -24]}>
              <planeGeometry args={[0.15, 8]} />
              <meshBasicMaterial color="#FFFFFF" toneMapped={false} />
            </mesh>
          ))}
          <group position={[0, 0, -28]}>
            {[-3.7, 3.7].map((x) => <Cyl key={x} p={[x, 1.25, 0]} r={0.08} h={2.5} c="#FFFFFF" />)}
            <mesh position={[0, 2.5, 0]} rotation={[0, 0, Math.PI / 2]}>
              <cylinderGeometry args={[0.08, 0.08, 7.5, 8]} />
              <meshToonMaterial color="#FFFFFF" />
            </mesh>
            <mesh position={[0, 1.25, -1]}>
              <planeGeometry args={[7.4, 2.5]} />
              <meshBasicMaterial color="#FFFFFF" transparent opacity={0.25} side={DoubleSide} />
            </mesh>
          </group>
          {[-18, -6, 6, 18].map((x, i) => (
            <mesh key={x} position={[x, 0.5, -33]}>
              <boxGeometry args={[11.5, 1, 0.2]} />
              <meshBasicMaterial color={["#2563EB", "#DC2626", "#F59E0B", "#16A34A"][i]} toneMapped={false} />
            </mesh>
          ))}
        </group>
      );
    case "algas":
      return <>{Array.from({ length: f.n }, (_, i) => <Kelp key={i} position={near(`k${i}`, 3.4, 20, 1, 26)} h={2.2 + r(`h${i}`) * 3.5} ms={ms} i={i} />)}</>;
    case "corais":
      return <>{Array.from({ length: f.n }, (_, i) => <Coral key={i} position={near(`c${i}`, 3.2, 16, 0.5, 18)} seed={`${seed}co${i}`} />)}</>;
    case "bolhas":
      return (
        <group>
          {Array.from({ length: 70 }, (_, i) => {
            const y = (r(`y${i}`) * 9 + t * (0.6 + r(`v${i}`) * 0.6)) % 9;
            return (
              <mesh key={i} position={[(r(`x${i}`) - 0.5) * 22 + Math.sin(t * 2 + i) * 0.15, y, 3 - r(`z${i}`) * 22]}>
                <sphereGeometry args={[0.04 + r(`s${i}`) * 0.07, 8, 6]} />
                <meshBasicMaterial color="#DFF6FF" transparent opacity={0.6} toneMapped={false} />
              </mesh>
            );
          })}
        </group>
      );
    case "raios_luz":
      return (
        <group>
          {Array.from({ length: 7 }, (_, i) => (
            <mesh key={i} position={[(r(`x${i}`) - 0.5) * 30, 14, -8 - r(`z${i}`) * 26]} rotation={[0, (r(`ry${i}`) - 0.5) * 0.6, 0.25 + (r(`rz${i}`) - 0.5) * 0.2]}>
              <planeGeometry args={[1.5 + r(`w${i}`) * 2.5, 34]} />
              <meshBasicMaterial color="#BFEFFF" transparent opacity={0.07 + 0.03 * Math.sin(t + i)} blending={AdditiveBlending} depthWrite={false} side={DoubleSide} toneMapped={false} fog={false} />
            </mesh>
          ))}
        </group>
      );
    case "estrelas":
      return <Stars n={f.n ?? 260} milky={f.via_lactea} seed={seed} />;
    case "planeta":
      return <Planet color={f.color} ring={f.ring} pos={f.pos} r={f.r} />;
    case "lava":
      return (
        <group>
          {Array.from({ length: 9 }, (_, i) => {
            const p = near(`l${i}`, 4, 26, 4, 40);
            return (
              <mesh key={i} rotation={[-Math.PI / 2, 0, r(`a${i}`) * 3]} position={[p[0], 0.02, p[2]]}>
                <planeGeometry args={[0.8 + r(`w${i}`) * 1.2, 8 + r(`len${i}`) * 14]} />
                <meshBasicMaterial color={i % 2 ? "#FF6A00" : "#FF8C1A"} toneMapped={false} />
              </mesh>
            );
          })}
          <pointLight position={[8, 2, -12]} color="#FF6A00" intensity={30} distance={40} decay={1.2} />
        </group>
      );
    case "deque":
      return (
        <group>
          <Box p={[0, -0.15, 0]} s={[10, 0.32, 7.5]} c="#8B6A44" />
          {Array.from({ length: 10 }, (_, i) => (
            <mesh key={i} position={[-4.5 + i, 0.012, 0]} rotation={[-Math.PI / 2, 0, 0]}>
              <planeGeometry args={[0.04, 7.5]} />
              <meshBasicMaterial color="#5E4528" />
            </mesh>
          ))}
          {Array.from({ length: 11 }, (_, i) => <Cyl key={i} p={[-5 + i, 0.5, -3.7]} r={0.06} h={1} c="#5E4528" />)}
          <Box p={[0, 1, -3.7]} s={[10, 0.1, 0.1]} c="#6B4A33" />
          {dressing && (
            <group position={[4.2, 0, -2.6]}>
              <Cyl p={[0, 5, 0]} r={0.16} h={10} c="#6B4A33" />
              <Box p={[0, 7.5, 0]} s={[3.4, 0.12, 0.12]} c="#6B4A33" />
              <mesh position={[0, 5.8, 0.1]}>
                <planeGeometry args={[3.2, 3.4]} />
                <meshToonMaterial color="#F4EFE6" side={DoubleSide} />
              </mesh>
            </group>
          )}
        </group>
      );
    case "pista":
      return (
        <group>
          <mesh rotation={[-Math.PI / 2, 0, 0.35]} position={[2, 0.012, -30]}>
            <planeGeometry args={[9, 90]} />
            <meshToonMaterial color="#8E9A6A" />
          </mesh>
          {Array.from({ length: 14 }, (_, i) => (
            <mesh key={i} rotation={[-Math.PI / 2, 0, 0.35]} position={[2 + Math.sin(0.35) * (i * 6 - 40) * -1, 0.02, -30 + Math.cos(0.35) * (i * 6 - 40)]}>
              <planeGeometry args={[0.35, 2.4]} />
              <meshBasicMaterial color="#F4F1DE" toneMapped={false} />
            </mesh>
          ))}
        </group>
      );
    case "biruta": {
      const wave = Math.sin(t * 2.4) * 0.12;
      return (
        <group position={[4.2, 0, -9]}>
          <Cyl p={[0, 2.2, 0]} r={0.06} h={4.4} c="#E5E7EB" />
          <mesh position={[0.75, 4.2, 0]} rotation={[0, wave, Math.PI / 2 - 0.15]}>
            <cylinderGeometry args={[0.32, 0.14, 1.5, 12, 1, true]} />
            <meshToonMaterial color="#F97316" side={DoubleSide} />
          </mesh>
        </group>
      );
    }
    case "plataforma":
      return (
        <group>
          <Cyl p={[0, -0.18, 0]} r={5.2} h={0.36} c={f.color} seg={32} />
          <mesh position={[0, 0.005, 0]} rotation={[-Math.PI / 2, 0, 0]}>
            <ringGeometry args={[4.6, 4.8, 48]} />
            <meshBasicMaterial color="#38BDF8" toneMapped={false} />
          </mesh>
          <group position={[0, 2, -24]}>
            <Box p={[0, 0, 0]} s={[30, 1, 1]} c="#9CA3AF" />
            {[-12, -4, 4, 12].map((x) => (
              <mesh key={x} position={[x, 0, -0.2]} rotation={[0.2, 0, 0]}>
                <boxGeometry args={[6.5, 6, 0.1]} />
                <meshStandardMaterial color="#1E3A8A" metalness={0.6} roughness={0.3} emissive="#1E3A8A" emissiveIntensity={0.3} />
              </mesh>
            ))}
            <Cyl p={[0, 0, 0]} r={2} h={5} c="#E5E7EB" />
          </group>
        </group>
      );
    case "cais":
      return (
        <group>
          <Box p={[5.5, 0.12, -12]} s={[4, 0.24, 14]} c="#8B6A44" />
          {Array.from({ length: 8 }, (_, i) => <Cyl key={i} p={[i % 2 ? 7.4 : 3.6, -0.3, -6 - Math.floor(i / 2) * 4]} r={0.15} h={1.6} c="#5E4528" />)}
          {[-5, -9, -13].map((z) => <Cyl key={z} p={[3.8, 0.45, z]} r={0.18} h={0.5} c="#374151" />)}
          {[-30, 26].map((x, i) => (
            <group key={x} position={[x, 0, -45]}>
              <Box p={[0, 9, 0]} s={[1.6, 18, 1.6]} c="#F2B705" />
              <Box p={[i ? -6 : 6, 17.5, 0]} s={[14, 1.2, 1.2]} c="#F2B705" />
            </group>
          ))}
          {Array.from({ length: 6 }, (_, i) => (
            <Box key={`ct${i}`} p={[-12 - (i % 3) * 2.6, 1.3 + Math.floor(i / 3) * 2.6, -10]} s={[2.4, 2.5, 6]} c={["#C0392B", "#2563EB", "#16A34A", "#F59E0B", "#7C3AED", "#0EA5E9"][i]} />
          ))}
        </group>
      );
    case "lapides":
      return (
        <group>
          {Array.from({ length: f.n }, (_, i) => {
            const p = near(`t${i}`, 2.8, 14, 1.5, 18);
            const cross = r(`c${i}`) > 0.7;
            return cross ? (
              <group key={i} position={p} rotation={[0, 0, (r(`tl${i}`) - 0.5) * 0.2]}>
                <Box p={[0, 0.7, 0]} s={[0.16, 1.4, 0.16]} c="#8A8F96" />
                <Box p={[0, 1.05, 0]} s={[0.7, 0.16, 0.16]} c="#8A8F96" />
              </group>
            ) : (
              <group key={i} position={p} rotation={[(r(`tl${i}`) - 0.5) * 0.2, 0, 0]}>
                <Box p={[0, 0.45, 0]} s={[0.65, 0.9, 0.16]} c="#8A8F96" />
                <mesh position={[0, 0.9, 0]} rotation={[Math.PI / 2, 0, 0]}>
                  <cylinderGeometry args={[0.325, 0.325, 0.16, 16, 1, false, 0, Math.PI]} />
                  <meshToonMaterial color="#8A8F96" />
                </mesh>
              </group>
            );
          })}
        </group>
      );
    case "cristais":
      return (
        <group>
          {Array.from({ length: f.n }, (_, i) => {
            const p = near(`k${i}`, 3, 12, 2, 14);
            const col = ["#7DD3FC", "#C084FC", "#5EEAD4"][i % 3];
            return (
              <mesh key={i} position={[p[0], 0.5, p[2]]} rotation={[(r(`a${i}`) - 0.5) * 0.6, 0, (r(`b${i}`) - 0.5) * 0.6]} castShadow>
                <coneGeometry args={[0.25 + r(`r${i}`) * 0.2, 1.2 + r(`h${i}`) * 1.2, 5]} />
                <meshStandardMaterial color={col} emissive={col} emissiveIntensity={0.6} roughness={0.2} />
              </mesh>
            );
          })}
          <pointLight position={[-5, 2, -6]} color="#7DD3FC" intensity={10} distance={18} decay={1.2} />
        </group>
      );
    case "fogueira":
      return (
        <group>
          {/* dentro do cone da câmera vertical (meia-largura ~2 m em z -2), à direita do explicador */}
          <Flame position={[1.3, 0, -2.2]} ms={ms} />
          {Array.from({ length: 8 }, (_, i) => (
            <mesh key={i} position={[1.3 + Math.cos((i / 8) * Math.PI * 2) * 0.55, 0.1, -2.2 + Math.sin((i / 8) * Math.PI * 2) * 0.55]}>
              <icosahedronGeometry args={[0.14, 0]} />
              <meshToonMaterial color="#6B6B6B" />
            </mesh>
          ))}
        </group>
      );
    case "paredes_caverna":
      return (
        <group>
          {Array.from({ length: 46 }, (_, i) => {
            const a = -1.5 + (3 * i) / 46;
            const dd = 13 + r(`d${i}`) * 5;
            const s = 3.5 + r(`s${i}`) * 4;
            return (
              <mesh key={i} position={[Math.sin(a) * dd, s * 0.6 + r(`y${i}`) * 4, -4 - Math.cos(a) * dd]} rotation={[r(`a${i}`) * 3, r(`b${i}`) * 3, 0]} scale={[s, s * 1.4, s]}>
                <icosahedronGeometry args={[1, 0]} />
                <meshToonMaterial color={i % 2 ? "#3E3834" : "#4A4440"} />
              </mesh>
            );
          })}
          {Array.from({ length: 30 }, (_, i) => (
            <mesh key={`s${i}`} position={[(r(`sx${i}`) - 0.5) * 24, 9 - r(`sl${i}`), -3 - r(`sz${i}`) * 14]} rotation={[Math.PI, 0, 0]}>
              <coneGeometry args={[0.3 + r(`sr${i}`) * 0.4, 1.5 + r(`sh${i}`) * 3, 6]} />
              <meshToonMaterial color="#544C46" />
            </mesh>
          ))}
          <mesh position={[0, 10, -6]} rotation={[Math.PI / 2, 0, 0]}>
            <planeGeometry args={[60, 40]} />
            <meshToonMaterial color="#2E2926" side={DoubleSide} />
          </mesh>
        </group>
      );
    // ─ interiores
    case "pedestais":
      return (
        <group>
          {slots(f.n, 3.6).map((x, i) => (
            <group key={i} position={[x, 0, -B + 1.6]}>
              <Box p={[0, 0.6, 0]} s={[0.8, 1.2, 0.8]} c="#F4EFE6" />
              {i % 3 === 0 && (
                <>
                  <mesh position={[0, 1.55, 0]} scale={[1, 1.2, 1]}>
                    <sphereGeometry args={[0.3, 16, 12]} />
                    <meshStandardMaterial color="#C9A227" metalness={0.7} roughness={0.3} />
                  </mesh>
                  <Cyl p={[0, 1.95, 0]} r={0.1} h={0.3} c="#C9A227" />
                </>
              )}
              {i % 3 === 1 && (
                <>
                  <Box p={[0, 1.35, 0]} s={[0.4, 0.3, 0.3]} c="#D9D2C5" />
                  <mesh position={[0, 1.72, 0]}>
                    <sphereGeometry args={[0.24, 16, 12]} />
                    <meshToonMaterial color="#D9D2C5" />
                  </mesh>
                </>
              )}
              {i % 3 === 2 && (
                <mesh position={[0, 1.6, 0]} rotation={[0.3, 0.5, 0]}>
                  <dodecahedronGeometry args={[0.35, 0]} />
                  <meshStandardMaterial color="#8B5CF6" emissive="#8B5CF6" emissiveIntensity={0.3} />
                </mesh>
              )}
              <mesh position={[0, 3.6, 0.6]} rotation={[-0.4, 0, 0]}>
                <coneGeometry args={[0.7, 3, 16, 1, true]} />
                <meshBasicMaterial color="#FFF6DA" transparent opacity={0.07} blending={AdditiveBlending} depthWrite={false} side={DoubleSide} />
              </mesh>
            </group>
          ))}
        </group>
      );
    case "quadros":
      return (
        <group>
          {slots(f.n, f.n === 1 ? 0 : 3.4).map((x, i) => (
            <group key={i} position={[f.n === 1 ? 0 : x, Math.min(2.9, H - 1.4), -B + 0.04]}>
              <Box p={[0, 0, 0]} s={[1.3, 1.6, 0.08]} c="#B8892E" />
              <mesh position={[0, 0, 0.05]}>
                <planeGeometry args={[1.1, 1.4]} />
                <meshBasicMaterial map={artTex(i + (room ? 0 : 1))} toneMapped={false} />
              </mesh>
            </group>
          ))}
        </group>
      );
    case "lousa":
      return (
        <group position={[0, 2.4, -B + 0.05]}>
          <Box p={[0, 0, 0]} s={[5.4, 2.3, 0.08]} c="#8B5E34" />
          <mesh position={[0, 0, 0.05]}>
            <planeGeometry args={[5.1, 2]} />
            <meshStandardMaterial map={chalkTex()} roughness={0.95} />
          </mesh>
          <Box p={[0, -1.2, 0.12]} s={[5.2, 0.06, 0.2]} c="#8B5E34" />
        </group>
      );
    case "fileiras":
      return (
        <group>
          {[-B + 2.2, -B + 3.5].map((z) =>
            [-4.3, -2.5, 2.5, 4.3].map((x) => (
              <group key={`${x}${z}`} position={[x, 0, z]}>
                <Box p={[0, 0.78, 0]} s={[1.3, 0.07, 0.6]} c={f.color} />
                <Box p={[0, 0.4, -0.26]} s={[1.3, 0.75, 0.06]} c={shade(f.color, -0.2)} />
                <Box p={[0, 0.46, 0.55]} s={[1.1, 0.06, 0.45]} c={shade(f.color, -0.1)} />
                <Box p={[0, 0.8, 0.77]} s={[1.1, 0.6, 0.06]} c={shade(f.color, -0.1)} />
              </group>
            )),
          )}
        </group>
      );
    case "balcao": {
      const z = f.z ?? -B + 1.4;
      const cw = Math.min(W - 2, 9);
      return (
        <group>
          <Box p={[0, 0.52, z]} s={[cw, 1.04, 0.9]} c={f.color} />
          <Box p={[0, 1.07, z + 0.05]} s={[cw + 0.2, 0.08, 1.05]} c={f.top} />
          {[1.75, 2.45].map((y) => (
            <group key={y}>
              <Box p={[0, y, -B + 0.2]} s={[cw * 0.8, 0.06, 0.35]} c={shade(f.color, -0.3)} />
              {Array.from({ length: 16 }, (_, i) => (
                <Cyl key={i} p={[-cw * 0.38 + i * ((cw * 0.76) / 15), y + 0.2, -B + 0.22]} r={0.06} h={0.34} c={["#2E7D4F", "#B5523B", "#F2C94C", "#3B82F6", "#8E3B36"][(i + Math.round(y * 3)) % 5]} />
              ))}
            </group>
          ))}
        </group>
      );
    }
    case "banquetas":
      return (
        <group>
          {[-3.4, -1.7, 1.7, 3.4].map((x) => (
            <group key={x} position={[x, 0, -B + 2.25]}>
              <Cyl p={[0, 0.4, 0]} r={0.05} h={0.8} c="#9CA3AF" />
              <Cyl p={[0, 0.82, 0]} r={0.28} h={0.1} c="#DC2626" />
              <Cyl p={[0, 0.02, 0]} r={0.22} h={0.04} c="#9CA3AF" />
            </group>
          ))}
        </group>
      );
    case "mesas_rest":
      return (
        <group>
          {Array.from({ length: f.n }, (_, i) => {
            const x = [-3.4, 3.4, -1.6, 1.6, -4.4, 4.4][i % 6];
            const z = -B + 1.6 + Math.floor(i / 2) * 0.9 + (i >= 2 && i < 4 ? 0.4 : 0);
            return (
              <group key={i} position={[x, 0, z]}>
                <Cyl p={[0, 0.38, 0]} r={0.55} r2={0.62} h={0.76} c={f.cloth} seg={20} />
                <Cyl p={[0, 0.8, 0]} r={0.05} h={0.08} c="#F4EFE6" />
                <mesh position={[0, 0.88, 0]}>
                  <coneGeometry args={[0.03, 0.08, 6]} />
                  <meshBasicMaterial color="#FFB547" toneMapped={false} />
                </mesh>
                {[-1, 1].map((s) => (
                  <group key={s} position={[s * 0.85, 0, 0]}>
                    <Box p={[0, 0.45, 0]} s={[0.45, 0.06, 0.45]} c="#6B4A33" />
                    <Box p={[s * 0.2, 0.8, 0]} s={[0.06, 0.7, 0.45]} c="#6B4A33" />
                    <Box p={[0, 0.22, 0]} s={[0.4, 0.44, 0.4]} c="#5B3A24" />
                  </group>
                ))}
              </group>
            );
          })}
        </group>
      );
    case "prateleiras_produtos": {
      const tex = productsTex();
      return (
        <group>
          <mesh position={[0, 1.2, -B + 0.3]}>
            <boxGeometry args={[W - 1, 2.4, 0.6]} />
            <meshStandardMaterial map={tex} roughness={0.8} />
          </mesh>
          {[-1, 1].map((s) => (
            <group key={s} position={[s * 3.4, 0, -B / 2 - 0.4]}>
              <mesh position={[0, 1, 0]} rotation={[0, s * (Math.PI / 2), 0]}>
                <boxGeometry args={[B - 1.2, 2, 1]} />
                <meshStandardMaterial map={tex} roughness={0.8} />
              </mesh>
            </group>
          ))}
        </group>
      );
    }
    case "maquinas":
      return (
        <group>
          {slots(f.n, 4.4).map((x, i) => (
            <group key={i} position={[x, 0, -B + 1.4]}>
              <Box p={[0, 1.2, 0]} s={[2, 2.4, 1.6]} c={i % 2 ? "#4B6584" : "#3D5A80"} />
              <Box p={[0, 0.08, 0.81]} s={[2, 0.16, 0.02]} c="#F2B705" basic />
              <mesh position={[0, 1.6, 0.82]} rotation={[0, 0, t * (i % 2 ? 2 : -2)]}>
                <cylinderGeometry args={[0.5, 0.5, 0.12, 10]} />
                <meshStandardMaterial color="#C9CDD3" metalness={0.6} roughness={0.35} />
              </mesh>
              <mesh position={[0.6, 2.1, 0.82]} rotation={[Math.PI / 2, 0, 0]}>
                <circleGeometry args={[0.09, 12]} />
                <meshBasicMaterial color={Math.sin(t * 4 + i) > 0 ? "#22C55E" : "#14532D"} toneMapped={false} />
              </mesh>
              <Cyl p={[0.6, 3.6, -0.3]} r={0.15} h={3} c="#9CA3AF" />
            </group>
          ))}
          <group position={[0, 0, -B + 3]}>
            <Box p={[0, 0.7, 0]} s={[12, 0.15, 1]} c="#1F2937" />
            {[-5, 5].map((x) => <Box key={x} p={[x, 0.35, 0]} s={[0.15, 0.7, 0.9]} c="#6B7280" />)}
            {Array.from({ length: 6 }, (_, i) => {
              const x = (((t * 1.4 + i * 2) % 12) + 12) % 12 - 6;
              return <Box key={i} p={[x, 1.0, 0]} s={[0.6, 0.45, 0.6]} c="#C8A06A" />;
            })}
          </group>
        </group>
      );
    case "bancadas_lab":
      return (
        <group>
          <Box p={[0, 0.5, -B + 0.5]} s={[W - 2, 1, 0.9]} c="#F4F6F8" />
          <Box p={[0, 1.02, -B + 0.5]} s={[W - 1.9, 0.06, 0.95]} c="#1F2937" />
          {Array.from({ length: 9 }, (_, i) => {
            const x = -3.6 + i * 0.9;
            const col = ["#22C55E", "#3B82F6", "#F43F5E", "#F59E0B", "#A855F7"][i % 5];
            return (
              <group key={i} position={[x, 1.05, -B + 0.45]}>
                <mesh position={[0, 0.18, 0]}>
                  <sphereGeometry args={[0.18, 14, 10]} />
                  <meshStandardMaterial color={col} emissive={col} emissiveIntensity={0.5} transparent opacity={0.85} />
                </mesh>
                <Cyl p={[0, 0.45, 0]} r={0.05} h={0.3} c="#E5F3FA" />
              </group>
            );
          })}
          <Box p={[0, 2.3, -B + 0.2]} s={[W - 3, 0.06, 0.35]} c="#9CA3AF" />
          {Array.from({ length: 12 }, (_, i) => <Cyl key={i} p={[-4 + i * 0.72, 2.5, -B + 0.2]} r={0.08} h={0.34} c={["#B5523B", "#F4EFE6", "#2F5D8A"][i % 3]} />)}
        </group>
      );
    case "macas":
      return (
        <group>
          {[-3, 3].map((x, i) => (
            <group key={x} position={[x, 0, -B + 1.6]}>
              <Box p={[0, 0.6, 0]} s={[1.3, 0.25, 2.4]} c="#F4F6F8" />
              <Box p={[0, 0.78, 0.25]} s={[1.25, 0.1, 1.8]} c="#7FB3D5" />
              <Box p={[0, 0.8, -0.95]} s={[0.8, 0.18, 0.4]} c="#FFFFFF" />
              <Box p={[0, 0.9, -1.2]} s={[1.3, 0.8, 0.08]} c="#C9CDD3" />
              {[-0.55, 0.55].map((lx) => [-1, 1].map((lz) => <Cyl key={`${lx}${lz}`} p={[lx, 0.25, lz]} r={0.04} h={0.5} c="#9CA3AF" />))}
              <group position={[i ? -1.1 : 1.1, 0, -0.9]}>
                <Cyl p={[0, 1, 0]} r={0.03} h={2} c="#9CA3AF" />
                <Box p={[0, 1.95, 0]} s={[0.22, 0.32, 0.08]} c="#DFF6FF" />
              </group>
            </group>
          ))}
          <group position={[0, 1.8, -B + 0.15]}>
            <Box p={[0, 0, 0]} s={[1.3, 0.85, 0.12]} c="#1F2937" />
            <mesh position={[0, 0, 0.07]}>
              <planeGeometry args={[1.15, 0.7]} />
              <meshBasicMaterial map={(() => { const m = screenTex("ecg"); m.offset.x = t * 0.5; return m; })()} toneMapped={false} />
            </mesh>
          </group>
          <mesh position={[0, 1.4, -B + 1.6]} rotation={[0, Math.PI / 2, 0]}>
            <planeGeometry args={[2.4, 2.8]} />
            <meshToonMaterial color="#A7D3E8" side={DoubleSide} />
          </mesh>
        </group>
      );
    case "estantes_livros": {
      const tex = spinesTex();
      return (
        <group>
          <mesh position={[0, H / 2 - 0.3, -B + 0.3]}>
            <boxGeometry args={[W - 0.6, H - 0.6, 0.6]} />
            <meshStandardMaterial map={tex} roughness={0.9} />
          </mesh>
          {[-1, 1].map((s) => (
            <mesh key={s} position={[s * 4.2, 1.6, -B + 2.6]} rotation={[0, s * 0.35, 0]}>
              <boxGeometry args={[2.4, 3.2, 0.5]} />
              <meshStandardMaterial map={tex} roughness={0.9} />
            </mesh>
          ))}
        </group>
      );
    }
    case "vitral": {
      const tex = stainedTex();
      return (
        <group>
          {[-3.2, 0, 3.2].map((x, i) => (
            <group key={x} position={[x, i === 1 ? 4.4 : 3.9, -B + 0.04]}>
              <mesh>
                <planeGeometry args={[1.6, i === 1 ? 4.2 : 3.4]} />
                <meshBasicMaterial map={tex} toneMapped={false} />
              </mesh>
              <mesh position={[0, (i === 1 ? 4.2 : 3.4) / 2, 0]}>
                <circleGeometry args={[0.8, 24, 0, Math.PI]} />
                <meshBasicMaterial map={tex} toneMapped={false} />
              </mesh>
            </group>
          ))}
          <Box p={[0, 0.55, -B + 1.4]} s={[3, 1.1, 1.1]} c="#F4EFE6" />
          <Box p={[0, 1.12, -B + 1.4]} s={[3.2, 0.06, 1.2]} c="#C9A227" />
          {[-1, 1].map((s) => (
            <group key={s} position={[s * 1.2, 1.15, -B + 1.3]}>
              <Cyl p={[0, 0.25, 0]} r={0.05} h={0.5} c="#F4EFE6" />
              <mesh position={[0, 0.56, 0]}>
                <coneGeometry args={[0.04, 0.12, 6]} />
                <meshBasicMaterial color="#FFB547" toneMapped={false} />
              </mesh>
            </group>
          ))}
        </group>
      );
    }
    case "letreiro":
      return (
        <group position={[0, H - 1.1, -B + 0.08]}>
          <Box p={[0, 0, 0]} s={[4.4, 1.15, 0.1]} c="#111827" />
          <mesh position={[0, 0, 0.06]}>
            <planeGeometry args={[4.2, 1.05]} />
            <meshBasicMaterial map={textTex(f.text, f.color, "#111827")} toneMapped={false} />
          </mesh>
        </group>
      );
    case "estudio_tv": {
      const led = screenTex("tv");
      led.offset.x = t * 0.05;
      return (
        <group>
          <mesh position={[0, 3.2, -B + 0.1]}>
            <planeGeometry args={[9, 4.6]} />
            <meshBasicMaterial map={led} toneMapped={false} />
          </mesh>
          <Box p={[0, H - 0.4, -B + 1.5]} s={[12, 0.25, 0.25]} c="#4B5563" />
          {[-3.6, -1.2, 1.2, 3.6].map((x, i) => (
            <group key={x} position={[x, H - 0.6, -B + 1.5]}>
              <Cyl p={[0, 0, 0]} r={0.2} h={0.4} c="#1F2937" />
              <mesh position={[0, -2.4, 1]} rotation={[-0.4, 0, 0]}>
                <coneGeometry args={[1.1, 4.6, 20, 1, true]} />
                <meshBasicMaterial color={["#F472B6", "#60A5FA", "#FDE68A", "#34D399"][i]} transparent opacity={0.09} blending={AdditiveBlending} depthWrite={false} side={DoubleSide} />
              </mesh>
            </group>
          ))}
          <Box p={[0, 0.55, -B + 2.2]} s={[4.6, 1.1, 1]} c="#1E3A8A" />
          <Box p={[0, 1.12, -B + 2.2]} s={[4.8, 0.06, 1.1]} c="#E5E7EB" />
          <pointLight position={[0, 3, -B + 3]} color="#A5B4FC" intensity={10} distance={14} decay={1} />
        </group>
      );
    }
    // ─ veículos
    case "cabine_carro": {
      const v = room?.windows?.view ?? "paisagem";
      return (
        <group>
          <Box p={[0, 0.55, -B + 0.1]} s={[W, 1.1, 0.2]} c="#2B2F36" />
          {[-2.1, 2.1].map((x) => <Window key={x} x={x} y={1.85} z={-B + 0.05} w={3.6} h={1.2} view={v} frame="#1F2329" />)}
          <Box p={[0, 1.85, -B + 0.1]} s={[0.5, 1.4, 0.25]} c="#2B2F36" />
          {[-2.1, 2.1].map((x) => (
            <group key={x} position={[x, 0, -B + 0.85]}>
              <Box p={[0, 0.5, 0]} s={[2.6, 0.5, 1.1]} c="#5B4636" />
              <Box p={[0, 1.15, -0.4]} s={[2.6, 1.1, 0.35]} c="#6B5241" />
              {[-0.65, 0.65].map((hx) => <Box key={hx} p={[hx, 1.85, -0.4]} s={[0.55, 0.38, 0.25]} c="#6B5241" />)}
            </group>
          ))}
          <Box p={[0, 2.82, -B / 2]} s={[W, 0.12, B + 2]} c="#8E8A82" />
          <group position={[0, 2.55, 1.2]}>
            <Box p={[0, 0.15, 0]} s={[0.04, 0.3, 0.04]} c="#1F2329" />
            <Box p={[0, 0, 0]} s={[0.75, 0.22, 0.08]} c="#1F2329" />
          </group>
          <mesh position={[0, 1.7, -B + 0.2]}>
            <planeGeometry args={[0.1, 0.1]} />
            <meshBasicMaterial color="#FF0000" toneMapped={false} />
          </mesh>
        </group>
      );
    }
    case "cabine_aviao": {
      const v = room?.windows?.view ?? "nuvens";
      return (
        <group>
          {[-3.3, -1.1, 1.1, 3.3].map((x) => <Window key={x} x={x} y={1.75} z={-B} w={0.7} h={1} view={v} frame="#D1D5DB" oval />)}
          <Box p={[0, H - 0.4, -B + 0.45]} s={[W, 0.7, 0.9]} c="#F3F4F6" />
          <Box p={[0, H - 0.76, -B + 0.92]} s={[W, 0.04, 0.04]} c="#9CA3AF" />
          {[-2.2, 2.2].map((x) => (
            <mesh key={x} position={[x, H - 0.8, -B + 0.95]} rotation={[0.3, 0, 0]}>
              <planeGeometry args={[0.5, 0.18]} />
              <meshBasicMaterial color="#FDE68A" toneMapped={false} />
            </mesh>
          ))}
          {[-3.3, -1.1, 1.1, 3.3].map((x) => (
            <group key={`s${x}`} position={[x, 0, -B + 1.1]}>
              <Box p={[0, 0.5, 0.1]} s={[0.95, 0.22, 0.9]} c="#1E3A8A" />
              <Box p={[0, 1.15, -0.3]} s={[0.95, 1.2, 0.22]} c="#1E40AF" />
              <Box p={[0, 1.65, -0.18]} s={[0.8, 0.28, 0.02]} c="#F4F6F8" />
            </group>
          ))}
          <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.01, 0]}>
            <planeGeometry args={[1.4, 20]} />
            <meshToonMaterial color="#7F1D1D" />
          </mesh>
        </group>
      );
    }
    case "cabine_trem": {
      const v = room?.windows?.view ?? "paisagem";
      return (
        <group>
          {[-3.1, 0, 3.1].map((x) => <Window key={x} x={x} y={1.85} z={-B} w={2.6} h={1.25} view={v} frame="#9CA3AF" />)}
          <Box p={[0, 2.82, -B + 0.04]} s={[W, 0.36, 0.06]} c="#FDE68A" />
          {[-3.1, 0, 3.1].map((x, i) => (
            <mesh key={`ad${x}`} position={[x, 2.82, -B + 0.08]}>
              <planeGeometry args={[2.2, 0.28]} />
              <meshBasicMaterial color={["#2563EB", "#DC2626", "#16A34A"][i]} toneMapped={false} />
            </mesh>
          ))}
          {[-3.1, 0, 3.1].map((x) => (
            <group key={`s${x}`} position={[x, 0, -B + 0.6]}>
              <Box p={[0, 0.5, 0.15]} s={[2.4, 0.18, 0.7]} c="#2F5D8A" />
              <Box p={[0, 0.95, -0.2]} s={[2.4, 0.9, 0.16]} c="#2F5D8A" />
            </group>
          ))}
          {[-4.6, -1.55, 1.55, 4.6].map((x) => <Cyl key={x} p={[x, 1.5, -B + 1.6]} r={0.04} h={3} c="#F2B705" />)}
          <mesh position={[0, 2.55, -B + 1.6]} rotation={[0, 0, Math.PI / 2]}>
            <cylinderGeometry args={[0.03, 0.03, W, 6]} />
            <meshToonMaterial color="#C9CDD3" />
          </mesh>
        </group>
      );
    }
    case "cabine_nave": {
      const v = room?.windows?.view ?? "estrelas";
      const ui = screenTex("ui");
      return (
        <group>
          {[-2.4, 2.4].map((x) => (
            <group key={x}>
              <Window x={x} y={2.6} z={-B} w={2} h={2} view={v} frame="#9CA3AF" oval />
            </group>
          ))}
          <Box p={[0, 0.6, -B + 0.8]} s={[W - 2, 1.2, 1.2]} c="#374151" />
          {[-3.2, -1.6, 0, 1.6, 3.2].map((x, i) => (
            <group key={x} position={[x, 1.25, -B + 0.95]}>
              <mesh rotation={[-0.7, 0, 0]}>
                <planeGeometry args={[1.3, 0.7]} />
                <meshBasicMaterial map={ui} toneMapped={false} />
              </mesh>
              {[-0.4, 0, 0.4].map((bx, k) => (
                <mesh key={bx} position={[bx, -0.25, 0.35]} rotation={[-Math.PI / 2, 0, 0]}>
                  <circleGeometry args={[0.05, 10]} />
                  <meshBasicMaterial color={Math.sin(t * 3 + i + k * 2) > 0.2 ? ["#EF4444", "#22C55E", "#F59E0B"][k] : "#374151"} toneMapped={false} />
                </mesh>
              ))}
            </group>
          ))}
          {[-1.2, 1.2].map((y) => (
            <mesh key={y} position={[0, H - 0.3 + y * 0.1, -B + 0.3]} rotation={[0, 0, Math.PI / 2]}>
              <cylinderGeometry args={[0.1, 0.1, W, 8]} />
              <meshStandardMaterial color="#6B7280" metalness={0.6} roughness={0.4} />
            </mesh>
          ))}
          <mesh position={[0, H - 0.02, -B + 2]} rotation={[Math.PI / 2, 0, 0]}>
            <planeGeometry args={[W - 2, 0.12]} />
            <meshBasicMaterial color="#38BDF8" toneMapped={false} />
          </mesh>
          <pointLight position={[0, 2, -B + 2]} color="#38BDF8" intensity={6} distance={12} decay={1} />
        </group>
      );
    }
    default:
      return null;
  }
};

// ── Objetos da biblioteca ──────────────────────────────────────────────────────

function placeDress(dress: Dress[], seed: string, room?: Room): Item[] {
  const r = rr(seed);
  const out: Item[] = [];
  const furn = (m: string) => !!room && m.startsWith("furn.");
  dress.forEach((ds, k) => {
    if (ds.at) {
      ds.at.forEach(([x, y, z, ry], i) => out.push({ model: ds.model, position: [x, y, z], rotationY: ry ?? 0, ...(furn(ds.model) ? { scale: FURN } : { height: ds.h[0] }) }));
      return;
    }
    for (let i = 0; i < ds.n; i++) {
      const key = `${ds.model}${k}_${i}`;
      const height = ds.h[0] + r(`${key}h`) * (ds.h[1] - ds.h[0]);
      const rot = ds.facing ? 0 : r(`${key}r`) * 6.28;
      const side = i % 2 ? 1 : -1;
      let p: V3;
      if (room) {
        const B = room.back;
        const depth = furn(ds.model) ? getModel(ds.model).size[2] * FURN : 1;
        switch (ds.area) {
          case "cantos":
            p = [side * Math.min(room.w / 2 - 1, 4), 0, -B + depth / 2 + 0.15 + Math.floor(i / 2) * 1.4];
            break;
          case "paredes_lados":
            p = [side * (room.w / 2 - depth / 2 - 0.15), 0, -B + 1.5 + Math.floor(i / 2) * 2.2];
            break;
          case "parede_fundo":
            p = [-3 + (6 * (i + 0.5)) / ds.n, 0, -B + depth / 2 + 0.05];
            break;
          default:
            p = [ds.n === 1 ? 0 : -2.5 + (5 * i) / (ds.n - 1), 0, -B + 1.8];
        }
        out.push({ model: ds.model, position: p, rotationY: ds.area === "paredes_lados" ? -side * (Math.PI / 2) : ds.facing ? 0 : rot, ...(furn(ds.model) ? { scale: FURN } : { height }) });
        continue;
      }
      switch (ds.area) {
        case "perto":
          p = r(`${key}q`) < 0.6 ? inFrame(r, key, 1, 7) : scatter(r, key, 3.5, 14, 0.5, 10);
          break;
        case "meio":
          p = r(`${key}q`) < 0.65 ? inFrame(r, key, 6, 22) : scatter(r, key, 4, 26, 4, 26);
          break;
        case "lados":
          p = scatter(r, key, 3.2, 7, 1, 8);
          break;
        case "centro_fundo":
          p = [side * (1.5 + Math.floor(i / 2) * 2.6), 0, -(5 + Math.floor(i / 2) * 2.2 + r(`${key}z`) * 0.4)];
          break;
        case "longe":
        default: {
          p = r(`${key}q`) < 0.6 ? inFrame(r, key, 18, 50) : scatter(r, key, 0, 34, 14, 50);
        }
      }
      if (ds.y) p[1] = ds.y[0] + r(`${key}y`) * (ds.y[1] - ds.y[0]);
      out.push({ model: ds.model, position: p, rotationY: rot, height });
    }
  });
  return out;
}

// ── Ambiente completo ──────────────────────────────────────────────────────────

export const BiomeSet: React.FC<{ biome: Biome; setting: string; seed: string; ms: number; dressing: boolean }> = ({ biome, setting, seed, ms, dressing }) => {
  const recipe = RECIPES[biome];
  const room = recipe.room;
  const items = useMemo(() => (dressing ? placeDress(recipe.dress, `${seed}${biome}`, room) : []), [recipe, seed, biome, dressing, room]);

  // cidade grande reaproveita a rua com prédios já existente
  if (biome === "cidade_grande") {
    return (
      <>
        <StylizedSet setting="city_street" seed={seed} />
        {dressing && <SetDressing setting="city_street" seed={seed} ms={ms} />}
        <BackdropRing kind={recipe.backdrop} color={recipe.backdropColor} seed={seed} ms={ms} />
      </>
    );
  }

  const road = setting === "road" && !room && recipe.ground.style !== "water" && !recipe.features.some((f) => f.t === "estrada");

  return (
    <>
      {room ? (
        <RoomShell room={room} ms={ms} vehicle={recipe.group === "veiculo"} />
      ) : recipe.ground.style === "water" ? (
        <Water ms={ms} />
      ) : recipe.ground.style === "speckle" ? (
        <GroundPlane color={recipe.ground.color} seed={`${seed}${biome}`} />
      ) : null}
      {road && <Road color={recipe.group === "espaco" || biome === "deserto" || biome === "batalha" ? "#8F7A55" : "#4A4F57"} />}
      {recipe.features.map((f, i) => (
        <FeatureView key={i} f={f} seed={`${seed}${i}`} ms={ms} room={room} recipe={recipe} dressing={dressing} />
      ))}
      {items.map((it, i) => (
        <LibraryModel key={i} model={it.model} position={it.position} rotationY={it.rotationY} height={it.scale ? undefined : it.height} scale={it.scale} ms={ms} />
      ))}
      {!room && <BackdropRing kind={recipe.backdrop} color={recipe.backdropColor} seed={seed} ms={ms} />}
      {!room && recipe.weather && <Weather kind={recipe.weather} ms={ms} seed={seed} />}
    </>
  );
};
