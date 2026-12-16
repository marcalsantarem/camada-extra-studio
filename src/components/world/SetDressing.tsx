import { useMemo } from "react";
import { random } from "remotion";
import { LibraryModel } from "./LibraryModel";
import { TextPanel } from "./TextPanel";

type Item = { model: string; position: [number, number, number]; rotationY?: number; height?: number; scale?: number };

const TREES = ["lp.tree_oak", "lp.tree_fat", "lp.tree_pine", "lp.tree_oak", "lp.tree_fat"];
const BUILDINGS = ["lp.building_a", "lp.building_b", "lp.building_c", "lp.building_d", "lp.building_f", "lp.building_g", "lp.building_h"];
const CARS = ["lp.sedan", "lp.taxi", "lp.suv", "lp.van", "lp.hatchback_sports", "lp.truck"];

/** Monta o cenário com a biblioteca CC0: cada cenário ganha vegetação, prédios, carros ou móveis reais. */
export const dressingFor = (setting: string, seed: string): Item[] => {
  const r = (k: string) => random(`${seed}-${k}`);
  const out: Item[] = [];
  const trees = (n: number, xMin: number, xMax: number, zMin: number, zMax: number, both = true) => {
    for (let i = 0; i < n; i++) {
      const side = both ? (i % 2 ? 1 : -1) : 1;
      out.push({
        model: TREES[Math.floor(r(`tm${i}`) * TREES.length)],
        position: [side * (xMin + r(`tx${i}`) * (xMax - xMin)), 0, -(zMin + r(`tz${i}`) * (zMax - zMin))],
        rotationY: r(`tr${i}`) * 6.28,
        height: 4.2 + r(`th${i}`) * 3,
      });
    }
  };
  const bushes = (n: number, xMin: number, xMax: number, zMin: number, zMax: number) => {
    for (let i = 0; i < n; i++)
      out.push({
        model: r(`bm${i}`) > 0.5 ? "lp.bush" : "lp.bush_large",
        position: [(i % 2 ? 1 : -1) * (xMin + r(`bx${i}`) * (xMax - xMin)), 0, -(zMin + r(`bz${i}`) * (zMax - zMin))],
        rotationY: r(`br${i}`) * 6.28,
        height: 0.6 + r(`bh${i}`) * 0.5,
      });
  };
  switch (setting) {
    case "field":
      trees(22, 6, 40, 8, 70);
      bushes(16, 3, 20, 2, 30);
      for (let i = 0; i < 6; i++) out.push({ model: "lp.rock_large", position: [(i % 2 ? 1 : -1) * (5 + r(`rx${i}`) * 14), 0, -(4 + r(`rz${i}`) * 22)], rotationY: r(`rr${i}`) * 6, height: 0.5 + r(`rh${i}`) * 0.6 });
      for (let i = 0; i < 14; i++) out.push({ model: "lp.flower_red", position: [(r(`fx${i}`) - 0.5) * 12, 0, -(1 + r(`fz${i}`) * 9)], height: 0.35 });
      for (let i = 0; i < 18; i++) out.push({ model: "lp.fence", position: [-14 + i * 1.75, 0, -9], height: 0.9, scale: undefined });
      break;
    case "road":
      trees(16, 7, 30, 6, 80);
      bushes(12, 4.5, 12, 2, 40);
      for (let i = 0; i < 26; i++) out.push({ model: "lp.fence", position: [-4.6, 0, 4 - i * 1.75], rotationY: Math.PI / 2, height: 0.9 });
      for (let i = 0; i < 26; i++) out.push({ model: "lp.fence", position: [4.6, 0, 4 - i * 1.75], rotationY: Math.PI / 2, height: 0.9 });
      break;
    case "city_street":
      for (let i = 0; i < 12; i++) {
        const side = i % 2 ? 1 : -1;
        out.push({ model: BUILDINGS[Math.floor(r(`bd${i}`) * BUILDINGS.length)], position: [side * 9.5, 0, -2 - Math.floor(i / 2) * 7.2], rotationY: side > 0 ? -Math.PI / 2 : Math.PI / 2, height: 8 + r(`bh${i}`) * 5 });
      }
      for (let i = 0; i < 4; i++) out.push({ model: i % 2 ? "lp.skyscraper_b" : "lp.skyscraper_a", position: [(i - 1.5) * 12, 0, -60 - r(`sk${i}`) * 15], height: 30 + r(`sh${i}`) * 15 });
      for (let i = 0; i < 6; i++) out.push({ model: "lp.tree_fat", position: [(i % 2 ? 1 : -1) * 5.6, 0, -1 - i * 5.5], height: 4.2 });
      for (let i = 0; i < 3; i++) out.push({ model: CARS[Math.floor(r(`c${i}`) * CARS.length)], position: [(i % 2 ? 1 : -1) * 3.0, 0, -6 - i * 9], rotationY: i % 2 ? Math.PI : 0, height: 1.5 });
      break;
    case "hangar":
      trees(14, 10, 40, 14, 60);
      bushes(10, 4, 16, 3, 25);
      for (let i = 0; i < 3; i++) out.push({ model: "lp.crate", position: [-6 + i * 0.9, 0, -8 + r(`cr${i}`)], rotationY: r(`crr${i}`), height: 0.8 });
      out.push({ model: "lp.barrels", position: [-4, 0, -9], height: 1.1 });
      break;
    case "workshop":
      out.push({ model: "furn.bookcaseOpen", position: [3.4, 0, -4.4], scale: 2.4 });
      out.push({ model: "furn.bookcaseClosedWide", position: [5.6, 0, -4.4], scale: 2.4 });
      out.push({ model: "furn.desk", position: [3.6, 0, -2.6], rotationY: 0, scale: 2.2 });
      out.push({ model: "furn.chairDesk", position: [3.6, 0, -1.7], rotationY: Math.PI, scale: 2.2 });
      out.push({ model: "furn.lampRoundFloor", position: [-6.2, 0, -3.6], scale: 2.3 });
      out.push({ model: "furn.pottedPlant", position: [-7.6, 0, -3.8], scale: 2.3 });
      out.push({ model: "furn.rugRectangle", position: [0.4, 0, 0.2], scale: 2.4 });
      out.push({ model: "furn.radio", position: [3.0, 0.85, -2.6], scale: 2.2 });
      for (let i = 0; i < 2; i++) out.push({ model: "lp.crate", position: [-6.4 + i * 1.1, 0, -1.2], rotationY: 0.3 * i, height: 0.7 });
      break;
    case "gas_station":
      trees(10, 14, 40, 12, 60);
      bushes(8, 9, 16, 4, 14);
      out.push({ model: "lp.building_e", position: [-9.5, 0, -7], rotationY: Math.PI / 4, height: 4.2 });
      out.push({ model: "lp.sedan", position: [6.6, 0, -9], rotationY: -0.4, height: 1.45 });
      out.push({ model: "lp.van", position: [-6.8, 0, 3.5], rotationY: 1.2, height: 1.6 });
      break;
    case "stage":
      break;
  }
  return out;
};

/** Posto de combustível brasileiro: cobertura, ilha de bombas e totem de preços (texto dentro do mundo). */
const GasStation: React.FC = () => (
  <group>
    {/* piso de concreto */}
    <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.012, -2]} receiveShadow>
      <planeGeometry args={[18, 14]} />
      <meshStandardMaterial color="#B9B5AC" roughness={0.9} />
    </mesh>
    {/* cobertura */}
    <mesh position={[0, 5.0, -2.2]} castShadow receiveShadow>
      <boxGeometry args={[12, 0.7, 7]} />
      <meshStandardMaterial color="#F4EFE6" roughness={0.6} />
    </mesh>
    <mesh position={[0, 5.0, 1.36]}>
      <boxGeometry args={[12.02, 0.72, 0.1]} />
      <meshStandardMaterial color="#EF4444" roughness={0.5} />
    </mesh>
    <TextPanel text="POSTO CAMADA" position={[0, 5.0, 1.42]} size={[5, 0.55]} bg="#EF4444" fg="#F4EFE6" glow />
    {[-4.4, 4.4].map((x) => (
      <mesh key={x} position={[x, 2.45, -2.2]} castShadow>
        <boxGeometry args={[0.4, 4.9, 0.4]} />
        <meshStandardMaterial color="#D6D3CC" roughness={0.6} />
      </mesh>
    ))}
    {/* luzes da cobertura */}
    {[-3, 0, 3].map((x) => (
      <mesh key={`l${x}`} position={[x, 4.62, -2.2]}>
        <boxGeometry args={[1.6, 0.04, 0.5]} />
        <meshBasicMaterial color="#FFF6DD" toneMapped={false} />
      </mesh>
    ))}
    {/* ilha e bombas */}
    <mesh position={[0, 0.12, -2.2]} receiveShadow castShadow>
      <boxGeometry args={[6.4, 0.24, 1.2]} />
      <meshStandardMaterial color="#E5E2DA" roughness={0.8} />
    </mesh>
    {[-1.6, 1.6].map((x, i) => (
      <group key={`b${x}`} position={[x, 0.24, -2.2]}>
        <mesh position={[0, 0.9, 0]} castShadow>
          <boxGeometry args={[1.1, 1.8, 0.6]} />
          <meshStandardMaterial color={i ? "#06B6D4" : "#22A06B"} roughness={0.45} />
        </mesh>
        <TextPanel text={i ? "R$ 00,00" : "R$ 00,00"} position={[0, 1.35, 0.31]} size={[0.8, 0.42]} bg="#0D1117" fg="#FBBF24" glow font="mono" />
        <TextPanel text={i ? "GASOLINA" : "ÁLCOOL"} position={[0, 0.75, 0.31]} size={[0.95, 0.3]} bg="#F4EFE6" fg="#0D1117" />
        <mesh position={[0.62, 0.8, 0.1]} rotation={[0, 0, 0.3]}>
          <torusGeometry args={[0.32, 0.03, 8, 20, Math.PI * 1.2]} />
          <meshStandardMaterial color="#111827" />
        </mesh>
      </group>
    ))}
    {/* totem de preços */}
    <group position={[6.8, 0, -0.5]} rotation={[0, -0.35, 0]}>
      <mesh position={[0, 2.2, 0]} castShadow>
        <boxGeometry args={[1.6, 4.4, 0.4]} />
        <meshStandardMaterial color="#EF4444" roughness={0.5} />
      </mesh>
      <TextPanel text={"ÁLCOOL"} position={[0, 3.2, 0.21]} size={[1.4, 1.0]} bg="#0D1117" fg="#F59E0B" glow font="mono" />
      <TextPanel text={"GASOLINA"} position={[0, 2.05, 0.21]} size={[1.4, 1.0]} bg="#0D1117" fg="#F59E0B" glow font="mono" />
    </group>
  </group>
);

export const SetDressing: React.FC<{ setting: string; seed: string; ms: number }> = ({ setting, seed, ms }) => {
  const items = useMemo(() => dressingFor(setting, seed), [setting, seed]);
  return (
    <>
      {setting === "gas_station" && <GasStation />}
      {items.map((it, i) => (
        <LibraryModel key={i} model={it.model} position={it.position} rotationY={it.rotationY} height={it.height} scale={it.scale} ms={ms} />
      ))}
    </>
  );
};
