import type { Credit } from "../schema/storyboard.types";

/** Site principal de uma URL, sem subdomínio: commons.wikimedia.org → wikimedia.org, tile.loc.gov → loc.gov. */
export function siteOf(url: string): string {
  let host = "";
  try {
    host = new URL(url).hostname.toLowerCase();
  } catch {
    return "";
  }
  const parts = host.split(".").filter((p) => p && p !== "www");
  const sld = new Set(["com", "gov", "org", "edu", "ac", "co", "net", "gob", "go"]);
  if (parts.length >= 3 && parts[parts.length - 1].length === 2 && sld.has(parts[parts.length - 2])) return parts.slice(-3).join(".");
  return parts.length >= 2 ? parts.slice(-2).join(".") : host;
}

/** Licenças que exigem atribuição (CC BY / BY-SA): aí a linha leva autor e licença além do site. */
export const needsAttribution = (license: string) => /cc[- ]?by/i.test(license) && !/cc0/i.test(license);

/** Linha discreta exibida embaixo da foto/vídeo: "Fonte: archive.org". */
export function sourceLine(credit: Credit): string {
  // acervo próprio (foto enviada ao canal): não há site de origem para citar
  if (/arquivo do canal|acervo (do canal|pr[oó]prio)/i.test(credit.source)) return "Fonte: arquivo do canal";
  const site = credit.site || siteOf(credit.url) || credit.source;
  if (!needsAttribution(credit.license)) return `Fonte: ${site}`;
  const author = credit.author.replace(/\s+/g, " ").trim().slice(0, 28);
  return `Fonte: ${site} · ${author} · ${credit.license.replace(/^CC /i, "CC ")}`;
}
