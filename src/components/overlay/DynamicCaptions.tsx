import { createTikTokStyleCaptions, type Caption, type TikTokPage } from "@remotion/captions";
import { useEffect, useMemo, useState } from "react";
import { AbsoluteFill, cancelRender, continueRender, delayRender, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { colors, fonts } from "../../theme/tokens";
import { getSafeZone } from "../../theme/safeZones";
import { clamp01, easings, framesToMs } from "../../lib/time";
import type { CaptionSlot } from "../../layout/occupancy";

const normalize = (w: string) =>
  w
    .toLowerCase()
    .normalize("NFD")
    .replace(/[̀-ͯ]/g, "")
    .replace(/[^a-z0-9-]/g, "");

/** Quebra páginas longas: no máximo 2 palavras por bloco (ritmo das referências). */
function splitPages(pages: TikTokPage[], maxWords = 2): TikTokPage[] {
  const out: TikTokPage[] = [];
  for (const p of pages) {
    for (let i = 0; i < p.tokens.length; i += maxWords) {
      const tokens = p.tokens.slice(i, i + maxWords);
      const next = p.tokens[i + maxWords];
      const startMs = tokens[0].fromMs;
      const endMs = next ? next.fromMs : p.startMs + p.durationMs;
      out.push({ text: tokens.map((t) => t.text).join(""), startMs, tokens, durationMs: endMs - startMs });
    }
  }
  return out;
}

export const useCaptions = (path: string) => {
  const [captions, setCaptions] = useState<Caption[] | null>(null);
  const [handle] = useState(() => delayRender(`legendas ${path}`));
  useEffect(() => {
    fetch(path.startsWith("http") ? path : staticFile(path))
      .then((r) => r.json())
      .then((c: Caption[]) => {
        setCaptions(c);
        continueRender(handle);
      })
      .catch((e) => cancelRender(e));
  }, [path, handle]);
  return captions;
};

/**
 * Legendas dinâmicas: 1–2 palavras por bloco, Space Grotesk 700 em #F4EFE6 com contorno
 * grosso #0D1117, palavras de impacto em #EF4444 / #F59E0B, centralizadas no terço inferior
 * dentro das safe zones.
 */
export const DynamicCaptions: React.FC<{
  captions: Caption[];
  emphasis: { word: string; color: "primary" | "accent" }[];
  /** posição da legenda por cena (desvia do personagem); sem slot = faixa padrão */
  slots?: CaptionSlot[];
}> = ({ captions, emphasis, slots = [] }) => {
  const frame = useCurrentFrame();
  const { fps, width, height } = useVideoConfig();
  const ms = framesToMs(frame, fps);
  const safe = getSafeZone(width, height);

  const pages = useMemo(() => {
    const { pages } = createTikTokStyleCaptions({ captions, combineTokensWithinMilliseconds: 260 });
    return splitPages(pages);
  }, [captions]);
  const emph = useMemo(() => new Map(emphasis.map((e) => [normalize(e.word), e.color])), [emphasis]);

  const page = pages.find((p) => ms >= p.startMs && ms < p.startMs + p.durationMs);
  if (!page) return null;
  const pop = easings.out(clamp01((ms - page.startMs) / 110));
  const slot = slots.find((sl) => page.startMs >= sl.startMs && page.startMs < sl.endMs);
  const boxW = slot ? slot.maxW * width : safe.rect.width;
  // ao lado do personagem a faixa é mais estreita: fonte um pouco menor para não quebrar demais
  // paisagem (vídeo longo): legenda de rodapé, menor e mais larga — o quadro é visto numa tela grande
  const landscape = width > height;
  const fontSize = Math.round((landscape ? height * 0.064 : width * 0.082) * (slot && slot.maxW < 0.45 ? 0.85 : 1));
  const boxLeft = slot ? slot.cx * width - boxW / 2 : safe.rect.x;
  const boxTop = slot ? slot.cy * height : safe.captionCenterY;

  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <div
        style={{
          position: "absolute",
          left: boxLeft,
          width: boxW,
          top: boxTop,
          transform: `translateY(-50%) scale(${0.86 + 0.14 * pop})`,
          textAlign: "center",
          fontFamily: fonts.heading,
          fontWeight: 700,
          fontSize,
          lineHeight: 1.05,
          letterSpacing: -0.5,
        }}
      >
        {page.tokens.map((t, i) => {
          // token pode ter mais de uma palavra ("Em 1906,"): destaca se qualquer uma estiver na lista
          const c = t.text.split(/\s+/).map(normalize).map((w) => emph.get(w)).find(Boolean);
          const color = c ? colors[c] : colors.textPrimary;
          return (
            <span
              key={i}
              style={{
                color,
                WebkitTextStroke: `${Math.round(fontSize * 0.16)}px ${colors.ink}`,
                paintOrder: "stroke fill",
                textShadow: `0 ${Math.round(fontSize * 0.06)}px 0 ${colors.ink}`,
                whiteSpace: "pre-wrap",
              }}
            >
              {t.text}
            </span>
          );
        })}
      </div>
    </AbsoluteFill>
  );
};
