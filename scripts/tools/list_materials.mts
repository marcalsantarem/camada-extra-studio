import { readdirSync } from "node:fs";
import { NodeIO } from "@gltf-transform/core";
import { ALL_EXTENSIONS } from "@gltf-transform/extensions";
import { MeshoptDecoder } from "meshoptimizer";
await MeshoptDecoder.ready;
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ "meshopt.decoder": MeshoptDecoder });
const seen = new Map<string, { c: string; n: number; ex: string }>();
for (const dir of ["assets/models/lowpoly", "assets/models/furniture"]) {
  for (const f of readdirSync(dir)) {
    const d = await io.read(`${dir}/${f}`);
    for (const m of d.getRoot().listMaterials()) {
      if (m.getBaseColorTexture()) continue;
      const k = m.getName();
      const c = m.getBaseColorFactor().slice(0, 3).map((x) => Math.round(Math.pow(x, 1 / 2.2) * 255).toString(16).padStart(2, "0")).join("");
      const s = seen.get(k);
      seen.set(k, { c: s?.c ?? c, n: (s?.n ?? 0) + 1, ex: s?.ex ?? f });
    }
  }
}
console.log([...seen].sort((a, b) => b[1].n - a[1].n).map(([k, v]) => `${k}=#${v.c}(${v.n},${v.ex})`).join("  "));
