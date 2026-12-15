/** Gera src/schema/storyboard.schema.json a partir do schema Zod (fonte da verdade). */
import { writeFileSync } from "node:fs";
import { z } from "zod";
import { Storyboard } from "../src/schema/storyboard.types";

const schema = z.toJSONSchema(Storyboard, { io: "input", unrepresentable: "any" });
writeFileSync(
  new URL("../src/schema/storyboard.schema.json", import.meta.url),
  JSON.stringify({ title: "Storyboard Camada Extra", ...schema }, null, 2) + "\n",
);
console.log("✔ src/schema/storyboard.schema.json");
