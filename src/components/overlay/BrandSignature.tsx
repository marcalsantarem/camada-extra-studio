import { AbsoluteFill, Img, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { colors, fonts } from "../../theme/tokens";
import { getSafeZone } from "../../theme/safeZones";
import { clamp01, easings, framesToMs } from "../../lib/time";
import { uiScale } from "../../theme/uiScale";

/**
 * Marca d'água discreta com o avatar oficial (assets/brand/avatar-perfil-1x1.jpg)
 * posicionada dentro da safe zone (canto superior direito útil, fora da margem direita de 160px).
 */
export const BrandWatermark: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps, width, height } = useVideoConfig();
  const ms = framesToMs(frame, fps);
  const safe = getSafeZone(width, height);
  const sx = uiScale(width, height);
  const o = easings.out(clamp01((ms - 200) / 350));
  if (o <= 0) return null;

  const size = Math.round(74 * sx);
  return (
    <div
      style={{
        position: "absolute",
        left: safe.rect.x + safe.rect.width - size,
        top: safe.top,
        width: size,
        height: size,
        borderRadius: 16 * sx,
        overflow: "hidden",
        border: `${3 * sx}px solid ${colors.primary}`,
        boxShadow: `0 ${6 * sx}px ${14 * sx}px rgba(13,17,23,0.55)`,
        opacity: o * 0.92,
        pointerEvents: "none",
      }}
    >
      <Img src={staticFile("assets/brand/avatar-perfil-1x1.jpg")} style={{ width: "100%", height: "100%", objectFit: "cover" }} />
    </div>
  );
};

/**
 * Assinatura discreta / card de encerramento com o logo oficial (assets/brand/logo-principal.jpg)
 * nos últimos `durationMs` do vídeo.
 */
export const BrandOutroCard: React.FC<{
  totalDurationMs: number;
  durationMs: number;
  tagline?: string;
}> = ({ totalDurationMs, durationMs, tagline }) => {
  const frame = useCurrentFrame();
  const { fps, width, height } = useVideoConfig();
  const ms = framesToMs(frame, fps);
  const startMs = Math.max(0, totalDurationMs - durationMs);
  if (ms < startMs) return null;

  const sx = uiScale(width, height);
  const t = easings.out(clamp01((ms - startMs) / 280));
  const logoW = Math.round(420 * sx);

  return (
    <AbsoluteFill
      style={{
        backgroundColor: `rgba(13, 17, 23, ${0.9 * t})`,
        display: "flex",
        flexDirection: "column",
        alignItems: "center",
        justifyContent: "center",
        gap: 22 * sx,
        opacity: t,
        pointerEvents: "none",
      }}
    >
      <div
        style={{
          width: logoW,
          height: logoW,
          borderRadius: 28 * sx,
          overflow: "hidden",
          border: `${5 * sx}px solid ${colors.primary}`,
          boxShadow: `${10 * sx}px ${12 * sx}px 0 ${colors.ink}`,
          transform: `scale(${0.86 + 0.14 * t})`,
        }}
      >
        <Img src={staticFile("assets/brand/logo-principal.jpg")} style={{ width: "100%", height: "100%", objectFit: "cover" }} />
      </div>
      <div
        style={{
          fontFamily: fonts.mono,
          fontWeight: 600,
          fontSize: 38 * sx,
          color: colors.surface,
          letterSpacing: 3 * sx,
        }}
      >
        {tagline ?? "@camadaextratv"}
      </div>
    </AbsoluteFill>
  );
};
