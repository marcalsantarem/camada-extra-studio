import { useMemo } from "react";
import { random } from "remotion";
import type { ThreeSceneSpec } from "../../schema/storyboard.types";

/**
 * Cenários procedurais (custo zero de assets). Geometria simples + MeshToonMaterial,
 * no visual "stylized/toon limpo" das referências. Modelos .glb CC0 podem ser adicionados
 * depois (registrar em assets/CREDITS.md).
 */

const Tree: React.FC<{ position: [number, number, number]; s?: number; seed: string }> = ({ position, s = 1, seed }) => {
  const h = 2.2 + random(seed) * 1.2;
  return (
    <group position={position} scale={s}>
      <mesh position={[0, h / 2, 0]} castShadow>
        <cylinderGeometry args={[0.22, 0.32, h, 8]} />
        <meshToonMaterial color="#6B4F3A" />
      </mesh>
      {[0, 1, 2].map((i) => (
        <mesh key={i} position={[(random(`${seed}${i}x`) - 0.5) * 1.2, h + 0.6 + i * 0.5, (random(`${seed}${i}z`) - 0.5) * 1.2]} castShadow>
          <icosahedronGeometry args={[1.25 - i * 0.2, 1]} />
          <meshToonMaterial color={i === 1 ? "#4C9A2A" : "#3E8A24"} />
        </mesh>
      ))}
    </group>
  );
};

const Building: React.FC<{ position: [number, number, number]; size: [number, number, number]; color: string; roof?: string }> = ({
  position,
  size,
  color,
  roof = "#7A3B2E",
}) => (
  <group position={position}>
    <mesh position={[0, size[1] / 2, 0]} castShadow receiveShadow>
      <boxGeometry args={size} />
      <meshToonMaterial color={color} />
    </mesh>
    <mesh position={[0, size[1] + 0.6, 0]} rotation={[0, Math.PI / 4, 0]} castShadow>
      <coneGeometry args={[Math.max(size[0], size[2]) * 0.75, 1.4, 4]} />
      <meshToonMaterial color={roof} />
    </mesh>
    {/* janelas */}
    {Array.from({ length: Math.max(1, Math.floor(size[1] / 1.6)) }, (_, r) =>
      [-1, 1].map((c) => (
        <mesh key={`${r}${c}`} position={[c * size[0] * 0.25, 1 + r * 1.5, size[2] / 2 + 0.01]}>
          <planeGeometry args={[0.6, 0.8]} />
          <meshBasicMaterial color="#F4EFE6" toneMapped={false} />
        </mesh>
      )),
    )}
  </group>
);

const Ground: React.FC<{ color: string }> = ({ color }) => (
  <mesh rotation={[-Math.PI / 2, 0, 0]} receiveShadow>
    <planeGeometry args={[400, 400]} />
    <meshToonMaterial color={color} />
  </mesh>
);

const Road: React.FC<{ width?: number; length?: number }> = ({ width = 6, length = 400 }) => (
  <group>
    <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.01, 0]} receiveShadow>
      <planeGeometry args={[width, length]} />
      <meshToonMaterial color="#4A4F57" />
    </mesh>
    {Array.from({ length: 60 }, (_, i) => (
      <mesh key={i} rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.02, -150 + i * 5]}>
        <planeGeometry args={[0.18, 2.2]} />
        <meshBasicMaterial color="#F59E0B" toneMapped={false} />
      </mesh>
    ))}
  </group>
);

export const StylizedSet: React.FC<{ setting: ThreeSceneSpec["setting"]; seed: string }> = ({ setting, seed }) => {
  const scatter = useMemo(
    () =>
      Array.from({ length: 26 }, (_, i) => {
        const side = i % 2 ? 1 : -1;
        return [side * (12 + random(`${seed}t${i}`) * 40), 0, -10 - random(`${seed}z${i}`) * 90] as [number, number, number];
      }),
    [seed],
  );

  switch (setting) {
    case "road":
      return (
        <>
          <Ground color="#7CB342" />
          <Road />
          {scatter.slice(0, 10).map((p, i) => (
            <Tree key={i} position={p} s={1.2} seed={`${seed}${i}`} />
          ))}
        </>
      );
    case "city_street":
      return (
        <>
          <Ground color="#9AA0A6" />
          <Road width={8} />
          {Array.from({ length: 10 }, (_, i) => {
            const side = i % 2 ? 1 : -1;
            const h = 3.5 + random(`${seed}h${i}`) * 4;
            const palette = ["#E8D5B5", "#D98C6A", "#B7C9D6", "#F0E3C8", "#C7A27C"];
            return (
              <Building
                key={i}
                position={[side * 10, 0, -6 - Math.floor(i / 2) * 8]}
                size={[6, h, 5]}
                color={palette[i % palette.length]}
                roof={i % 3 ? "#7A3B2E" : "#4B5563"}
              />
            );
          })}
        </>
      );
    case "hangar":
      return (
        <>
          <Ground color="#8BA35B" />
          <group position={[-9, 0, -14]}>
            <mesh position={[0, 3, 0]} castShadow receiveShadow>
              <cylinderGeometry args={[6, 6, 14, 24, 1, true, 0, Math.PI]} />
              <meshToonMaterial color="#B7A589" side={2} />
            </mesh>
          </group>
          {scatter.slice(0, 8).map((p, i) => (
            <Tree key={i} position={[p[0] * 1.3, 0, p[2] - 20]} seed={`${seed}${i}`} />
          ))}
        </>
      );
    case "stage":
      return (
        <>
          <Ground color="#1F2937" />
          <mesh position={[0, 0.25, 0]} receiveShadow castShadow>
            <cylinderGeometry args={[7, 7.4, 0.5, 48]} />
            <meshToonMaterial color="#EF4444" />
          </mesh>
        </>
      );
    case "field":
    default:
      return (
        <>
          <Ground color="#86B94A" />
          {/* faixas de grama mais escura */}
          {Array.from({ length: 8 }, (_, i) => (
            <mesh key={i} rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.005, -20 - i * 14]}>
              <planeGeometry args={[400, 6]} />
              <meshToonMaterial color="#79AD3F" />
            </mesh>
          ))}
          {scatter.map((p, i) => (
            <Tree key={i} position={[p[0] * 1.4, 0, p[2] - 25]} s={1 + random(`${seed}s${i}`) * 0.6} seed={`${seed}${i}`} />
          ))}
        </>
      );
  }
};
