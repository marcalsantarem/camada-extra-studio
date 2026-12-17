import { useMemo } from "react";
import { random } from "remotion";
import { CanvasTexture, RepeatWrapping, SRGBColorSpace } from "three";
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

/** Textura de manchas (grama, terra, concreto): quebra o chão liso sem custo de asset. */
export const speckle = (color: string, seed: string, repeat = 90) => {
  const c = document.createElement("canvas");
  c.width = c.height = 256;
  const ctx = c.getContext("2d")!;
  ctx.fillStyle = color;
  ctx.fillRect(0, 0, 256, 256);
  for (let i = 0; i < 900; i++) {
    const v = random(`${seed}${i}`);
    ctx.fillStyle = v > 0.5 ? "rgba(255,255,240,0.07)" : "rgba(20,30,10,0.09)";
    const x = random(`${seed}x${i}`) * 256;
    const y = random(`${seed}y${i}`) * 256;
    ctx.fillRect(x, y, 2 + v * 5, 1 + v * 3);
  }
  const t = new CanvasTexture(c);
  t.colorSpace = SRGBColorSpace;
  t.wrapS = t.wrapT = RepeatWrapping;
  t.repeat.set(repeat, repeat);
  t.anisotropy = 8;
  return t;
};

export const Ground: React.FC<{ color: string }> = ({ color }) => {
  const map = useMemo(() => speckle(color, color), [color]);
  return (
    <mesh rotation={[-Math.PI / 2, 0, 0]} receiveShadow>
      <planeGeometry args={[400, 400]} />
      <meshStandardMaterial map={map} roughness={0.95} />
    </mesh>
  );
};

export const Road: React.FC<{ width?: number; length?: number }> = ({ width = 6, length = 400 }) => (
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
          <Ground color="#6E9E45" />
          <Road />
        </>
      );
    case "city_street":
      return (
        <>
          <Ground color="#9AA0A6" />
          <Road width={8} />
          {/* calçadas */}
          {[-1, 1].map((sgn) => (
            <mesh key={sgn} position={[sgn * 5.5, 0.08, -40]} receiveShadow>
              <boxGeometry args={[3, 0.16, 120]} />
              <meshStandardMaterial color="#C9C4BA" roughness={0.9} />
            </mesh>
          ))}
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

        </>
      );
    case "gas_station":
      return (
        <>
          <Ground color="#6E9E45" />
          <group position={[0, 0, 5.5]} rotation={[0, Math.PI / 2, 0]}>
            <Road width={7} />
          </group>
        </>
      );
    case "workshop":
      // interior de oficina/gráfica: assoalho, paredes, janelas com o céu, lâmpadas e máquina ao fundo
      return (
        <>
          <Ground color="#9C7650" />
          {Array.from({ length: 14 }, (_, i) => (
            <mesh key={`tabua${i}`} rotation={[-Math.PI / 2, 0, 0]} position={[-13 + i * 2, 0.004, -2]}>
              <planeGeometry args={[0.06, 30]} />
              <meshBasicMaterial color="#6E4F33" toneMapped={false} />
            </mesh>
          ))}
          {/* parede do fundo com duas janelas (vãos mostram o céu) */}
          {[
            [-7.5, 5],
            [7.5, 5],
            [0, 2.6],
          ].map(([x, w], i) => (
            <mesh key={`parede${i}`} position={[x, i === 2 ? 0.9 : 3.5, -5]} receiveShadow>
              <boxGeometry args={[w, i === 2 ? 1.8 : 7, 0.3]} />
              <meshToonMaterial color="#E4D5B7" />
            </mesh>
          ))}
          {[-4, 4].map((x) => (
            <mesh key={`pil${x}`} position={[x, 3.5, -5]} receiveShadow>
              <boxGeometry args={[2.2, 7, 0.3]} />
              <meshToonMaterial color="#E4D5B7" />
            </mesh>
          ))}
          <mesh position={[0, 5.3, -5]}>
            <boxGeometry args={[30, 3.4, 0.3]} />
            <meshToonMaterial color="#E4D5B7" />
          </mesh>
          {/* rodapé e paredes laterais */}
          <mesh position={[0, 0.25, -4.8]}>
            <boxGeometry args={[30, 0.5, 0.1]} />
            <meshToonMaterial color="#7A3B2E" />
          </mesh>
          {[-1, 1].map((sgn) => (
            <mesh key={`lat${sgn}`} position={[sgn * 9, 3.5, 3]} rotation={[0, Math.PI / 2, 0]} receiveShadow>
              <boxGeometry args={[16, 7, 0.3]} />
              <meshToonMaterial color="#D8C7A5" />
            </mesh>
          ))}
          {/* lâmpadas penduradas */}
          {[-2.5, 2.5].map((x) => (
            <group key={`lamp${x}`} position={[x, 4.6, -1.5]}>
              <mesh position={[0, 0.6, 0]}>
                <cylinderGeometry args={[0.02, 0.02, 1.2, 6]} />
                <meshBasicMaterial color="#0D1117" />
              </mesh>
              <mesh>
                <coneGeometry args={[0.45, 0.4, 16, 1, true]} />
                <meshToonMaterial color="#1F2937" side={2} />
              </mesh>
              <mesh position={[0, -0.15, 0]}>
                <sphereGeometry args={[0.14, 12, 8]} />
                <meshBasicMaterial color="#FFE7A3" toneMapped={false} />
              </mesh>
            </group>
          ))}
          {/* prensa ao fundo: corpo, rolos e volante */}
          <group position={[-3.6, 0, -3.6]}>
            <mesh position={[0, 0.8, 0]} castShadow>
              <boxGeometry args={[2.2, 1.6, 1.2]} />
              <meshToonMaterial color="#374151" />
            </mesh>
            {[0.45, 1.25].map((y) => (
              <mesh key={y} position={[0, 1.65 + y * 0.2, 0]} rotation={[0, 0, Math.PI / 2]} castShadow>
                <cylinderGeometry args={[0.22, 0.22, 2.4, 16]} />
                <meshToonMaterial color="#9CA3AF" />
              </mesh>
            ))}
            <mesh position={[1.25, 1.1, 0.2]} rotation={[0, Math.PI / 2, 0]}>
              <torusGeometry args={[0.55, 0.07, 8, 24]} />
              <meshToonMaterial color="#EF4444" />
            </mesh>
          </group>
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
          <Ground color="#6E9E45" />
          {/* faixas de grama mais escura */}
          {Array.from({ length: 8 }, (_, i) => (
            <mesh key={i} rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.005, -20 - i * 14]}>
              <planeGeometry args={[400, 6]} />
              <meshToonMaterial color="#79AD3F" />
            </mesh>
          ))}

        </>
      );
  }
};
