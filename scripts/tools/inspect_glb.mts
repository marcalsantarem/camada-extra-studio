import { NodeIO } from "@gltf-transform/core";
import { ALL_EXTENSIONS } from "@gltf-transform/extensions";
import { MeshoptDecoder } from "meshoptimizer";
await MeshoptDecoder.ready;
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ "meshopt.decoder": MeshoptDecoder });
for (const f of process.argv.slice(2)) {
  const d = await io.read(f);
  const r = d.getRoot();
  console.log(f.split("/").pop(), "tex:", r.listTextures().map((t) => `${t.getMimeType()} ${t.getSize()}`).join(","), "| mats:", r.listMaterials().map((m) => `${m.getName()}:${m.getBaseColorFactor().map((x) => x.toFixed(2))}${m.getBaseColorTexture() ? "+tex" : ""}`).join(" "), "| vcolor:", r.listMeshes().some((m) => m.listPrimitives().some((p) => p.getAttribute("COLOR_0"))));
}
