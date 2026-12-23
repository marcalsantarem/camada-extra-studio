/** Lê os parâmetros de cada peça direto do código (biblioteca.tsx) e grava o catálogo que o schema, o validador e as skills usam. */
import { writeFileSync } from "node:fs";
import { resolve } from "node:path";
import ts from "typescript";
import type { Tipo } from "./motion_tipos";

const ROOT = resolve(import.meta.dirname, "..");
const ARQ = resolve(ROOT, "src/components/documental/biblioteca.tsx");
const cfg = ts.parseJsonConfigFileContent(ts.readConfigFile(resolve(ROOT, "tsconfig.json"), ts.sys.readFile).config, ts.sys, ROOT);
const prog = ts.createProgram([ARQ], { ...cfg.options, noEmit: true });
const ck = prog.getTypeChecker();
const src = prog.getSourceFile(ARQ)!;

const campos = (t: ts.Type): Record<string, Tipo> => Object.fromEntries(t.getProperties().filter((p) => p.name !== "t").map((p) => {
  const d = p.valueDeclaration as ts.PropertySignature | undefined;
  const escrito = d?.type?.getText() ?? "";
  const x: Tipo = escrito === "ReactNode" ? { k: "conteudo" } : escrito === "CSSProperties" ? { k: "estilo" } : le(ck.getTypeOfSymbolAtLocation(p, d ?? src));
  return [p.name, p.flags & ts.SymbolFlags.Optional ? { ...x, opcional: true } : x];
}));
function le(t0: ts.Type): Tipo {
  const t = ck.getNonNullableType(t0);
  if (t.isUnion()) {
    if (t.types.every((x) => x.isStringLiteral())) return { k: "opcao", valores: t.types.map((x) => (x as ts.StringLiteralType).value) };
    if (t.types.every((x) => x.flags & ts.TypeFlags.BooleanLike)) return { k: "sim_nao" };
    return { k: "um_de", de: t.types.map(le) };
  }
  if (t.flags & ts.TypeFlags.StringLike) return { k: "texto" };
  if (t.flags & ts.TypeFlags.NumberLike) return { k: "numero" };
  if (t.flags & ts.TypeFlags.BooleanLike) return { k: "sim_nao" };
  if (ck.isTupleType(t)) return { k: "tupla", de: ck.getTypeArguments(t as ts.TypeReference).map(le) };
  if (ck.isArrayType(t)) return { k: "lista", de: le(ck.getTypeArguments(t as ts.TypeReference)[0]) };
  const f = t.getCallSignatures()[0];
  if (f) return { k: "caminho", de: le(f.getReturnType()) };
  return { k: "objeto", campos: campos(t) };
}

const catalogo: Record<string, { tela: boolean; desc: string; props: Record<string, Tipo> }> = {};
ts.forEachChild(src, (n) => {
  if (!ts.isVariableStatement(n)) return;
  const v = n.declarationList.declarations[0], nome = v.name.getText();
  if (nome !== "TELA_CHEIA" && nome !== "SOLTAS") return;
  for (const p of ck.getTypeAtLocation(v).getProperties()) {
    const sig = ck.getTypeOfSymbolAtLocation(p, v).getCallSignatures()[0];
    const props = ck.getTypeOfSymbolAtLocation(sig.getParameters()[0], v);
    const init = ts.isPropertyAssignment(p.valueDeclaration!) ? ck.getSymbolAtLocation((p.valueDeclaration.initializer as ts.PropertyAccessExpression).name) : undefined;
    const alvo = init && init.flags & ts.SymbolFlags.Alias ? ck.getAliasedSymbol(init) : init;
    const docDe = (s?: ts.Symbol) => ts.displayPartsToString(s?.getDocumentationComment(ck)).replace(/\s+/g, " ").trim();
    let desc = docDe(alvo);
    // peça embrulhada em cabendo(XCru): a explicação está no XCru
    const dec = alvo?.valueDeclaration;
    if (!desc && dec && ts.isVariableDeclaration(dec) && dec.initializer && ts.isCallExpression(dec.initializer)) desc = docDe(ck.getSymbolAtLocation(dec.initializer.arguments[0]));
    catalogo[p.name] = { tela: nome === "TELA_CHEIA", desc, props: campos(props) };
  }
});

const escreve = (t: Tipo): string => {
  switch (t.k) {
    case "numero": return "número";
    case "texto": return "texto";
    case "sim_nao": return "true/false";
    case "conteudo": return "**conteúdo**";
    case "estilo": return "CSS";
    case "opcao": return t.valores.join(" · ");
    case "um_de": return [...new Set(t.de.map(escreve))].join(" ou ");
    case "tupla": return `[${t.de.map(escreve).join(", ")}]`;
    case "lista": return `lista de ${escreve(t.de)}`;
    case "caminho": return `**caminho** de ${escreve(t.de)}`;
    case "objeto": return `{ ${Object.entries(t.campos).map(([n, x]) => `${n}${x.opcional ? "?" : ""}: ${escreve(x)}`).join("; ")} }`;
  }
};
export function gravaCatalogo() {
  writeFileSync(resolve(ROOT, "src/schema/motion.catalogo.json"), JSON.stringify(catalogo, null, 1) + "\n");
  const tabela = (tela: boolean) => Object.entries(catalogo).filter(([, c]) => c.tela === tela).map(([n, c]) => `| \`${n}\` | ${c.desc.replace(/\|/g, "/")} | ${Object.entries(c.props).map(([p, x]) => `\`${p}${x.opcional ? "?" : ""}\`: ${escreve(x)}`).join("<br>") || "—"} |`).join("\n");
  const cab = "| Peça | O que é | Parâmetros (`?` = opcional) |\n|---|---|---|\n";
  writeFileSync(resolve(ROOT, "docs/motion-catalogo.md"), `# Catálogo da biblioteca de motion graphics\n\n> Gerado por \`npm run schema\` a partir do código. Não edite à mão. Quando usar cada peça e como montar no storyboard: \`motion-graphics.md\`.\n\nTempos em ms desde a **entrada da peça**. **conteúdo** e **caminho** são objetos com \`"$"\`.\n\n## Tela cheia\n\n${cab}${tabela(true)}\n\n## Soltas (posicione com x, y, scale)\n\n${cab}${tabela(false)}\n`);
  return Object.keys(catalogo).length;
}
