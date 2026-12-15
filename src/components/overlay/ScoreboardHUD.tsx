import { useCurrentFrame, useVideoConfig } from "remotion";
import type { ScoreboardSpec } from "../../schema/storyboard.types";
import { colors, fonts } from "../../theme/tokens";
import { getSafeZone } from "../../theme/safeZones";
import { resolveColor } from "../../lib/color";
import { activeAt } from "../characters/stickBeanDraw";
import { clamp01, easings } from "../../lib/time";

/**
 * Placar ao vivo estilo transmissão esportiva, logo abaixo das legendas (dentro da safe zone).
 * Cada key troca o placar com um "pop" no número que mudou; key final cresce e vira FIM DE JOGO.
 */
export const ScoreboardHUD: React.FC<{ spec: ScoreboardSpec }> = ({ spec }) => {
  const frame = useCurrentFrame();
  const { fps, width, height } = useVideoConfig();
  const ms = (frame / fps) * 1000;
  const safe = getSafeZone(width, height);
  if (ms < spec.fromMs || (spec.toMs !== undefined && ms > spec.toMs + 300)) return null;

  const inT = easings.out(clamp01((ms - spec.fromMs) / 350));
  const outT = spec.toMs !== undefined ? clamp01((ms - spec.toMs) / 300) : 0;
  const key = activeAt(spec.keys, ms);
  const idx = spec.keys.indexOf(key);
  const prev = idx > 0 ? spec.keys[idx - 1] : undefined;
  const since = ms - key.atMs;
  const pop = since < 400 ? 1 + 0.35 * Math.sin(clamp01(since / 400) * Math.PI) : 1;
  const finalT = key.final ? easings.out(clamp01(since / 350)) : 0;
  const scale = 1 + finalT * 0.12;

  const top = safe.captionCenterY + 112;
  const barW = safe.rect.width;
  const team = (name: string, color: string, align: "left" | "right") => (
    <div style={{ flex: 1, display: "flex", alignItems: "center", gap: 14, justifyContent: align === "left" ? "flex-start" : "flex-end" }}>
      {align === "left" && <div style={{ width: 14, height: 46, background: color }} />}
      <span style={{ fontFamily: fonts.heading, fontWeight: 700, fontSize: 40, color: colors.surface, letterSpacing: 1 }}>{name}</span>
      {align === "right" && <div style={{ width: 14, height: 46, background: color }} />}
    </div>
  );
  const score = (v: number, changed: boolean) => (
    <span style={{ display: "inline-block", minWidth: 54, textAlign: "center", transform: `scale(${changed ? pop : 1})` }}>{v}</span>
  );
  const blink = Math.floor(ms / 500) % 2 === 0;

  return (
    <div
      style={{
        position: "absolute",
        left: safe.left,
        top,
        width: barW,
        opacity: inT * (1 - outT),
        transform: `translateY(${(1 - inT) * 40}px) scale(${scale})`,
        transformOrigin: "50% 0",
      }}
    >
      <div
        style={{
          display: "flex",
          alignItems: "center",
          gap: 16,
          background: "rgba(13,17,23,0.9)",
          border: `3px solid ${key.final ? colors.accent : colors.surface}`,
          padding: "10px 18px",
        }}
      >
        {team(spec.left, resolveColor(spec.leftColor), "left")}
        <div
          style={{
            fontFamily: fonts.mono,
            fontWeight: 600,
            fontSize: 56,
            color: colors.background,
            background: colors.surface,
            padding: "0 10px",
            display: "flex",
            alignItems: "center",
          }}
        >
          {score(key.left, !!prev && prev.left !== key.left)}
          <span style={{ opacity: 0.6 }}>×</span>
          {score(key.right, !!prev && prev.right !== key.right)}
        </div>
        {team(spec.right, resolveColor(spec.rightColor), "right")}
      </div>
      <div style={{ display: "flex", gap: 10, marginTop: 8 }}>
        {spec.live && !key.final && (
          <span style={{ fontFamily: fonts.mono, fontWeight: 600, fontSize: 34, color: colors.surface, background: colors.primary, padding: "4px 12px" }}>
            <span style={{ opacity: blink ? 1 : 0.25 }}>●</span> AO VIVO
          </span>
        )}
        {key.caption && (
          <span
            style={{
              fontFamily: fonts.mono,
              fontWeight: 600,
              fontSize: 34,
              color: colors.background,
              background: key.final ? colors.accent : colors.surface,
              padding: "4px 12px",
              transform: `scale(${since < 400 ? pop : 1})`,
              transformOrigin: "0 50%",
            }}
          >
            {key.caption}
          </span>
        )}
      </div>
    </div>
  );
};
