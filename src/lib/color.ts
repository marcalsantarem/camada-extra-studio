import { colors } from "../theme/tokens";

const tokens: Record<string, string> = {
  primary: colors.primary,
  accent: colors.accent,
  secondary: colors.secondary,
  surface: colors.surface,
  background: colors.background,
};

/** Converte token de marca ("primary") ou hex ("#AABBCC") em hex. */
export const resolveColor = (c: string | undefined, fallback: string = colors.primary) => (c ? tokens[c] ?? c : fallback);
