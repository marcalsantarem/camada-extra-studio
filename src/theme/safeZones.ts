/**
 * Safe zones obrigatórias. Medidas em px para o formato vertical 1080x1920
 * e proporcionais para outros formatos (ex.: 16:9).
 */
export type Format = "vertical" | "horizontal";

export const formats = {
  vertical: { width: 1080, height: 1920 },
  horizontal: { width: 1920, height: 1080 },
} as const;

const verticalMargins = { top: 180, right: 160, bottom: 340, left: 60 } as const;
const horizontalMargins = { top: 80, right: 120, bottom: 140, left: 120 } as const;

export const getSafeZone = (width: number, height: number) => {
  const isVertical = height >= width;
  const base = isVertical ? formats.vertical : formats.horizontal;
  const m = isVertical ? verticalMargins : horizontalMargins;
  const sx = width / base.width;
  const sy = height / base.height;
  const margins = {
    top: Math.round(m.top * sy),
    right: Math.round(m.right * sx),
    bottom: Math.round(m.bottom * sy),
    left: Math.round(m.left * sx),
  };
  return {
    ...margins,
    /** Retângulo livre para textos essenciais. */
    rect: {
      x: margins.left,
      y: margins.top,
      width: width - margins.left - margins.right,
      height: height - margins.top - margins.bottom,
    },
    /** Linha de base das legendas: ~70% da altura no vertical (medido nas referências), rodapé na paisagem. */
    // paisagem: legenda no rodapé (~85% da altura), logo acima da barra do player
    captionCenterY: isVertical
      ? Math.min(Math.round(height * 0.7), height - margins.bottom - Math.round(90 * sy))
      : height - margins.bottom - Math.round(10 * sy),
  };
};

export type SafeZone = ReturnType<typeof getSafeZone>;
