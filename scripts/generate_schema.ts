/** Gera src/schema/storyboard.schema.json e documental.schema.json a partir do schema Zod (fonte da verdade). */
import { writeFileSync } from "node:fs";
import { z } from "zod";
import { gravaCatalogo } from "./motion_catalogo";
import { Storyboard } from "../src/schema/storyboard.types";

console.log(`✔ catálogo de motion: ${gravaCatalogo()} peças (src/schema/motion.catalogo.json, docs/motion-catalogo.md)`);
// depois do catálogo: o schema lê os nomes das peças dele
const { Documental } = await import("../src/schema/documental.types");

const schema = z.toJSONSchema(Storyboard, { io: "input", unrepresentable: "any" });
writeFileSync(
  new URL("../src/schema/storyboard.schema.json", import.meta.url),
  JSON.stringify({ title: "Storyboard Camada Extra", ...schema }, null, 2) + "\n",
);
console.log("✔ src/schema/storyboard.schema.json");

writeFileSync(
  new URL("../src/schema/documental.schema.json", import.meta.url),
  JSON.stringify({ title: "Storyboard documental (vídeo longo)", ...z.toJSONSchema(Documental, { io: "input", unrepresentable: "any" }) }, null, 2) + "\n",
);
console.log("✔ src/schema/documental.schema.json");
