/**
 * Monta a biblioteca 3D do Camada Extra (custo zero, só CC0) a partir de pacotes npm com versão fixa:
 *   - @netforge/asset-library-files → modelos low-poly Kenney + Quaternius (CC0)
 *   - cortico-world-coo-room-3d     → Kenney Furniture Kit (CC0)
 *   - @pmndrs/assets                → HDRIs Poly Haven (CC0) para iluminação
 * Saída:
 *   assets/models/<pack>/<nome>.glb, assets/hdri/<nome>.exr
 *   assets/models/catalog.json  (id, arquivo, categoria, tags, tamanho real, origem, licença)
 *   assets/models/CREDITS.md
 * Uso: npx tsx scripts/build_model_library.ts
 * Nada é executado dos pacotes: só baixamos o .tgz (npm pack) e extraímos .glb / .exr.js.
 */
import { execFileSync } from "node:child_process";
import { copyFileSync, existsSync, mkdirSync, readdirSync, readFileSync, writeFileSync } from "node:fs";
import { basename, join, resolve } from "node:path";
import { NodeIO, getBounds } from "@gltf-transform/core";
import { ALL_EXTENSIONS } from "@gltf-transform/extensions";
import { MeshoptDecoder } from "meshoptimizer";

const ROOT = resolve(import.meta.dirname, "..");
const CACHE = join(ROOT, ".cache", "model-packs");
const MODELS = join(ROOT, "assets", "models");
const HDRI = join(ROOT, "assets", "hdri");

const PACKS = [
  { npm: "@netforge/asset-library-files@0.2.0", key: "netforge" },
  { npm: "cortico-world-coo-room-3d@1.2.2", key: "furniture" },
  { npm: "@pmndrs/assets@1.7.0", key: "pmndrs" },
] as const;

function fetchPack(spec: string, key: string): string {
  const dir = join(CACHE, key);
  if (existsSync(join(dir, "package", "package.json"))) return join(dir, "package");
  mkdirSync(dir, { recursive: true });
  const tgz = execFileSync("npm", ["pack", spec, "--silent", "--pack-destination", dir], { encoding: "utf8" }).trim().split("\n").pop()!;
  execFileSync("tar", ["xzf", join(dir, tgz), "-C", dir]);
  return join(dir, "package");
}

// ----- categorias (heurística por nome) -----
const CAT: [RegExp, string, string[]][] = [
  [/^(sedan|suv|taxi|police_car|ambulance|firetruck|truck|truck_flat|van|delivery_|garbage_truck|hatchback|race_car|kart_|tractor|digger|tank)/, "veiculo", ["rua", "estrada"]],
  [/^(building_|skyscraper_|hangar)/, "construcao", ["cidade"]],
  [/^(tree_|bush|cactus|stump|log|flower_|rock_|crystal_rock|mushroom_red)/, "natureza", ["campo", "floresta"]],
  [/^(cat|deer|fox|husky|pug|shiba|frog|crab|fish|stag|wolf|bat|bee|cow|horse|monarch|raptor|trex|triceratops|dino|wolf_cartoon)$/, "animal", []],
  [/^(apple|banana|burger|cake|carrot|cheese|cookie|cupcake|donut|fries|hot_dog|ice_cream|pizza|pumpkin|sushi|taco|watermelon)$/, "comida", []],
  [/^(mini_|blocky_|adventurer|hooded_adventurer|worker|soldier|pirate|astronaut|rogue|ninja_brute)/, "personagem3d", []],
  [/^(crate|barrel|barrels|chest|fence|tent|campfire|column|column_broken|generator|satellite_dish|target|coin|gem_pink|axe|sword|greatsword|obelisk)/, "objeto", []],
  [/^(rocket|rover|cargo_ship|miner_ship|racer_ship|speeder_|meteor|satellite)/, "espaco", ["ficcao"]],
];
const categorize = (name: string) => {
  for (const [re, c, tags] of CAT) if (re.test(name)) return { category: c, tags };
  return { category: "fantasia", tags: [] as string[] };
};

const FURN_CAT = (n: string) =>
  /kitchen|hood|coffee/i.test(n) ? "cozinha" : /bath|toilet|shower|mirror/i.test(n) ? "banheiro" : /computer|desk|speaker|radio|television/i.test(n) ? "escritorio" : "sala";

async function main() {
  const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ "meshopt.decoder": MeshoptDecoder });
  await MeshoptDecoder.ready;
  const catalog: Record<string, unknown>[] = [];

  const measure = async (file: string) => {
    const doc = await io.read(file);
    const scene = doc.getRoot().getDefaultScene() ?? doc.getRoot().listScenes()[0];
    const b = getBounds(scene);
    const r = (v: number) => Math.round(v * 1000) / 1000;
    return { size: [r(b.max[0] - b.min[0]), r(b.max[1] - b.min[1]), r(b.max[2] - b.min[2])], minY: r(b.min[1]), center: [r((b.max[0] + b.min[0]) / 2), r((b.max[2] + b.min[2]) / 2)] };
  };

  // 1) Kenney + Quaternius (low-poly)
  const nf = fetchPack(PACKS[0].npm, PACKS[0].key);
  const index = JSON.parse(readFileSync(join(nf, "library", "index.json"), "utf8")).assets as Record<string, { path: string; triangles?: number; animations?: number }>;
  const outLp = join(MODELS, "lowpoly");
  mkdirSync(outLp, { recursive: true });
  for (const [id, a] of Object.entries(index)) {
    if (!id.startsWith("style.lowpoly.")) continue;
    const name = id.replace("style.lowpoly.", "");
    const dst = join(outLp, `${name}.glb`);
    copyFileSync(join(nf, "library", a.path), dst);
    const { category, tags } = categorize(name);
    catalog.push({
      id: `lp.${name}`,
      file: `assets/models/lowpoly/${name}.glb`,
      category,
      tags,
      triangles: a.triangles ?? null,
      animated: (a.animations ?? 0) > 0,
      ...(await measure(dst)),
      author: "Kenney ou Quaternius (o NOTICE do pacote lista cada kit)",
      license: "CC0 1.0",
      source: "npm @netforge/asset-library-files@0.2.0 (cópias otimizadas; origem e licença por pacote no NOTICE)",
    });
  }

  // 2) Kenney Furniture Kit
  const fw = fetchPack(PACKS[1].npm, PACKS[1].key);
  const outF = join(MODELS, "furniture");
  mkdirSync(outF, { recursive: true });
  for (const f of readdirSync(join(fw, "web", "models")).filter((x) => x.endsWith(".glb"))) {
    const name = basename(f, ".glb");
    const dst = join(outF, f);
    copyFileSync(join(fw, "web", "models", f), dst);
    catalog.push({
      id: `furn.${name}`,
      file: `assets/models/furniture/${f}`,
      category: "movel",
      tags: [FURN_CAT(name), "interior"],
      triangles: null,
      animated: false,
      ...(await measure(dst)),
      author: "Kenney (kenney.nl/assets/furniture-kit)",
      license: "CC0 1.0",
      source: "npm cortico-world-coo-room-3d@1.2.2 (web/models/LICENSE.txt)",
    });
  }

  // 3) HDRIs Poly Haven (base64 dentro de .exr.js)
  const pm = fetchPack(PACKS[2].npm, PACKS[2].key);
  mkdirSync(HDRI, { recursive: true });
  const hdris: string[] = [];
  for (const f of readdirSync(join(pm, "hdri")).filter((x) => x.endsWith(".exr.js"))) {
    const js = readFileSync(join(pm, "hdri", f), "utf8");
    const m = js.match(/base64,([A-Za-z0-9+/=]+)/);
    if (!m) continue;
    const name = f.replace(".exr.js", "");
    writeFileSync(join(HDRI, `${name}.exr`), Buffer.from(m[1], "base64"));
    hdris.push(name);
  }

  catalog.sort((a, b) => String(a.id).localeCompare(String(b.id)));
  writeFileSync(
    join(MODELS, "catalog.json"),
    JSON.stringify({ generatedBy: "scripts/build_model_library.ts", units: "metros aproximados (1 unidade = 1 m)", hdri: hdris.sort(), models: catalog }, null, 1),
  );
  writeFileSync(
    join(MODELS, "CREDITS.md"),
    `# Créditos da biblioteca 3D\n\nTodos CC0 1.0 (domínio público). Crédito não é exigido; registramos mesmo assim.\n\n` +
      `- **Kenney** (https://kenney.nl): City Kit Commercial, Car Kit, Nature Kit, Food Kit, Mini/Blocky Characters, Space Kit, Furniture Kit.\n` +
      `- **Quaternius** (https://quaternius.com): personagens animados, monstros, animais, dinossauros, robôs e objetos.\n` +
      `- **Poly Haven** (https://polyhaven.com): HDRIs em assets/hdri/ (via @pmndrs/assets).\n\n` +
      `Origem das cópias: ${PACKS.map((p) => "`" + p.npm + "`").join(", ")}. Detalhe por pacote no NOTICE de cada um (em .cache/model-packs/).\n`,
  );
  console.log(`✔ ${catalog.length} modelos, ${hdris.length} HDRIs → assets/models/catalog.json`);
}
main();
