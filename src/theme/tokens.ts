import { cancelRender, continueRender, delayRender, staticFile } from "remotion";

/** Paleta oficial do Camada Extra (@camadaextratv). */
export const colors = {
  /** Vermelho Camada Extra — protagonista */
  primary: "#EF4444",
  /** Obsidiana de Observatório — fundo de B-roll, UI, cenas dramáticas */
  background: "#0D1117",
  /** Papel de Arquivo — texto e cabeça dos personagens */
  surface: "#F4EFE6",
  textPrimary: "#F4EFE6",
  /** Ciano de Lente — ciência, scans, diagramas */
  secondary: "#06B6D4",
  /** Âmbar de Luminária — alertas, placas, marca-texto histórico */
  accent: "#F59E0B",
  /** Traço dos personagens e contorno das legendas */
  ink: "#0D1117",
} as const;

export type BrandColor = keyof typeof colors;

const FAIXAS = {
  latin: "U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+0304, U+0308, U+0329, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD",
  "latin-ext": "U+0100-02BA, U+02BD-02C5, U+02C7-02CC, U+02CE-02D7, U+02DD-02FF, U+0304, U+0308, U+0329, U+1D00-1DBF, U+1E00-1E9F, U+1EF2-1EFF, U+2020, U+20A0-20AB, U+20AD-20C4, U+2113, U+2C60-2C7F, U+A720-A7FF",
} as const;

/** Fontes (licença OFL) guardadas em public/fonts: o render não depende da internet. */
const local = (fontFamily: string, arquivo: string, weight: string) => {
  let pronta: Promise<unknown> = Promise.resolve();
  if (typeof document !== "undefined") {
    const h = delayRender(`fonte ${fontFamily}`);
    pronta = Promise.all(
      Object.entries(FAIXAS).map(async ([faixa, unicodeRange]) => {
        const f = new FontFace(fontFamily, `url(${staticFile(`fonts/${arquivo}-${weight}-${faixa}.woff2`)}) format("woff2")`, { weight, style: "normal", unicodeRange });
        (document.fonts as unknown as { add: (f: FontFace) => void }).add(await f.load());
      }),
    ).then(() => continueRender(h), (e) => cancelRender(e));
  }
  return { fontFamily, waitUntilDone: () => pronta };
};
const heading = local("Space Grotesk", "SpaceGrotesk", "700");
const body = local("Plus Jakarta Sans", "PlusJakartaSans", "500");
const mono = local("JetBrains Mono", "JetBrainsMono", "600");

export const fonts = {
  heading: heading.fontFamily,
  body: body.fontFamily,
  mono: mono.fontFamily,
} as const;

export const fontWeights = { heading: 700, body: 500, mono: 600 } as const;

/** Espera as 3 fontes carregarem (usar antes de desenhar texto em canvas/texturas). */
export const fontsReady = () => Promise.all([heading.waitUntilDone(), body.waitUntilDone(), mono.waitUntilDone()]);

/** Selos editoriais. */
export const badges = {
  HISTORIA: "[ + HISTÓRIA ]",
  CIENCIA: "[ + CIÊNCIA ]",
  MISTERIOS: "[ + MISTÉRIOS ]",
  NOTICIA: "[ + NOTÍCIA ]",
  QUIZ: "[ + QUIZ ]",
} as const;
export type BadgeId = keyof typeof badges;

/** Atmosferas do céu 3D. */
export const skyPresets = {
  day: { top: "#5FA8E8", bottom: "#CFE9F7", sun: "#FFF4D6", sunIntensity: 3.2, ambient: 1.1, fog: "#CFE9F7" },
  sunset: { top: "#4B3B8F", bottom: "#F59E6B", sun: "#FFB070", sunIntensity: 2.4, ambient: 0.8, fog: "#E9A27C" },
  night: { top: "#070B1A", bottom: "#1B2A4A", sun: "#9FB7FF", sunIntensity: 0.9, ambient: 0.35, fog: "#141E36" },
  storm: { top: "#2B3440", bottom: "#6B7785", sun: "#C9D3DD", sunIntensity: 1.2, ambient: 0.6, fog: "#59636F" },
} as const;
export type SkyPreset = keyof typeof skyPresets;

/** Duração padrão das transições (frames a 30 fps). */
export const timing = {
  layerWipeFrames: 12,
  whipFrames: 8,
  minShotMs: 1500,
  maxShotMs: 3500,
} as const;
