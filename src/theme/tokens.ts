import { loadFont as loadSpaceGrotesk } from "@remotion/google-fonts/SpaceGrotesk";
import { loadFont as loadJakarta } from "@remotion/google-fonts/PlusJakartaSans";
import { loadFont as loadJetBrains } from "@remotion/google-fonts/JetBrainsMono";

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

const heading = loadSpaceGrotesk("normal", { weights: ["700"], subsets: ["latin", "latin-ext"] });
const body = loadJakarta("normal", { weights: ["500"], subsets: ["latin", "latin-ext"] });
const mono = loadJetBrains("normal", { weights: ["600"], subsets: ["latin", "latin-ext"] });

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
