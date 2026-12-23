/** Formato do catálogo de peças (src/schema/motion.catalogo.json) e a conferência dos parâmetros escritos no storyboard. */
import { existsSync } from "node:fs";
import { resolve } from "node:path";
import catalogo from "../src/schema/motion.catalogo.json";

export type Tipo = { opcional?: boolean } & (
  | { k: "numero" | "texto" | "sim_nao" | "conteudo" | "estilo" }
  | { k: "opcao"; valores: string[] }
  | { k: "um_de" | "tupla"; de: Tipo[] }
  | { k: "lista" | "caminho"; de: Tipo }
  | { k: "objeto"; campos: Record<string, Tipo> }
);
const ROOT = resolve(import.meta.dirname, "..");
const pecas = catalogo as unknown as Record<string, { tela: boolean; props: Record<string, Tipo> }>;
const obj = (v: unknown): v is Record<string, any> => !!v && typeof v === "object" && !Array.isArray(v);

const chaves = (v: Record<string, any>, onde: string, de: Tipo | null): string[] => {
  if (!Array.isArray(v.chaves) || !v.chaves.length) return [`${onde}: "$": "${v.$}" precisa de "chaves": [{ atMs, valor }]`];
  const e = v.chaves.flatMap((c: any, i: number) => (typeof c?.atMs !== "number" ? [`${onde}.chaves[${i}]: falta atMs`] : confere(c.valor, de ?? { k: "numero" }, `${onde}.chaves[${i}].valor`)));
  if (v.chaves.some((c: any, i: number) => i && c.atMs < v.chaves[i - 1].atMs)) e.push(`${onde}: chaves fora de ordem`);
  return e;
};
function conteudo(v: unknown, onde: string): string[] {
  if (typeof v === "string") return [];
  if (!obj(v)) return [`${onde}: precisa de texto ou de um objeto com "$"`];
  const arq = (p: unknown) => (typeof p === "string" && existsSync(resolve(ROOT, p)) ? [] : [`${onde}: não existe ${p}`]);
  switch (v.$) {
    case "foto": return [...arq(v.src), ...(obj(v.credit) && v.credit.url ? [] : [`${onde}: foto sem "credit"`])];
    case "boneco": return arq(`assets/characters/sprites/${v.variant ?? "padrao"}/${v.pose ?? "parado"}.png`);
    case "texto": return typeof v.texto === "string" ? [] : [`${onde}: falta "texto"`];
    case "cor": return typeof v.cor === "string" ? [] : [`${onde}: falta "cor"`];
    case "camadas": return Array.isArray(v.itens) ? v.itens.flatMap((c: any, i: number) => conferePeca(c, `${onde}.itens[${i}]`)) : [`${onde}: falta "itens"`];
    default: return [`${onde}: "$" tem de ser foto, boneco, texto, cor ou camadas`];
  }
}
function confere(v: unknown, t: Tipo, onde: string): string[] {
  const nao = (q: string) => [`${onde}: esperava ${q}, veio ${JSON.stringify(v)?.slice(0, 50)}`];
  switch (t.k) {
    case "numero": return typeof v === "number" ? [] : obj(v) && v.$ === "valor" ? chaves(v, onde, t) : nao("número");
    case "texto": return typeof v === "string" ? [] : nao("texto");
    case "sim_nao": return typeof v === "boolean" ? [] : nao("true ou false");
    case "opcao": return t.valores.includes(v as string) ? [] : nao(t.valores.join(" | "));
    case "conteudo": return conteudo(v, onde);
    case "estilo": return obj(v) ? [] : nao("CSS");
    case "um_de": return t.de.some((x) => !confere(v, x, onde).length) ? [] : confere(v, t.de[0], onde);
    case "tupla": return Array.isArray(v) && v.length === t.de.length ? v.flatMap((x, i) => confere(x, t.de[i], `${onde}[${i}]`)) : nao(`lista com ${t.de.length} itens`);
    case "lista": return Array.isArray(v) ? v.flatMap((x, i) => confere(x, t.de, `${onde}[${i}]`)) : nao("lista");
    case "caminho": return obj(v) && v.$ === "caminho" ? chaves(v, onde, t.de) : nao('{ "$": "caminho", "chaves": [...] }');
    case "objeto": return obj(v) ? confereCampos(v, t.campos, onde) : nao("objeto");
  }
}
const confereCampos = (v: Record<string, unknown>, campos: Record<string, Tipo>, onde: string): string[] => [
  ...Object.keys(v).filter((k) => !campos[k]).map((k) => `${onde}: não existe "${k}" (tem: ${Object.keys(campos).join(", ") || "nenhum parâmetro"})`),
  ...Object.entries(campos).flatMap(([k, t]) => (v[k] === undefined ? (t.opcional ? [] : [`${onde}: falta "${k}"`]) : confere(v[k], t, `${onde}.${k}`))),
];
/** erros de uma peça; `onde` identifica a cena */
export const conferePeca = (c: { piece?: string; props?: Record<string, unknown> }, onde: string): string[] =>
  !c?.piece || !pecas[c.piece] ? [`${onde}: a peça "${c?.piece}" não existe (docs/motion-catalogo.md)`] : confereCampos(c.props ?? {}, pecas[c.piece].props, `${onde} ${c.piece}`);
/** nomes de todas as peças usadas, inclusive dentro de outras */
export const pecasUsadas = (v: unknown): string[] => (!v || typeof v !== "object" ? [] : [...("piece" in v && typeof v.piece === "string" ? [v.piece] : []), ...Object.values(v).flatMap(pecasUsadas)]);
