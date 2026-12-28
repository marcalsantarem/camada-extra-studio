/** Décima parte da biblioteca: jornalismo (Short de notícia, badge NOTICIA). Quadro 720×1280. */
import type { ReactNode } from "react";
import { AbsoluteFill } from "remotion";
import { inOut, mix, outCubic, prog } from "../../lib/globo";
import { colors, fonts } from "../../theme/tokens";
import { num, titulo } from "./motion";

const MONO10 = { fontFamily: fonts.mono, fontWeight: 600, letterSpacing: 1.5 } as const;
/** selo de notícia no alto, com ponto piscando e a hora da apuração: ponha com c.sobre no vídeo inteiro */
export const Plantao: React.FC<{ t: number; selo?: string; texto: string; alto?: number }> = ({ t, selo = "NOTÍCIA", texto, alto = 56 }) => (
  <AbsoluteFill>
    <div style={{ position: "absolute", left: 40, top: alto, display: "flex", height: 40, overflow: "hidden", boxShadow: "0 6px 18px rgba(0,0,0,.45)" }}>
      <div style={{ background: colors.primary, color: "#fff", ...titulo, fontSize: 23, padding: "0 14px", display: "flex", alignItems: "center", gap: 10 }}><i style={{ width: 11, height: 11, borderRadius: 9, background: "#fff", opacity: 0.35 + 0.65 * Math.abs(Math.cos(t / 620)) }} />{selo}</div>
      <div style={{ background: "rgba(8,11,17,.88)", color: colors.surface, ...MONO10, fontSize: 18, padding: "0 14px", display: "flex", alignItems: "center", whiteSpace: "nowrap" }}>{texto}</div>
    </div>
  </AbsoluteFill>
);
/** cartela de capítulo da notícia: barra vermelha varre e a frase entra linha por linha */
export const Manchete: React.FC<{ t: number; linhas: string[]; corpo?: number; sub?: string }> = ({ t, linhas, corpo = 96, sub }) => (
  <AbsoluteFill style={{ justifyContent: "center", paddingLeft: 60 }}>
    <div style={{ width: mix(0, 170, outCubic(prog(t, 0, 420))), height: 12, background: colors.primary, marginBottom: 26 }} />
    {linhas.map((l, i) => { const e = outCubic(prog(t, 90 + i * 130, 560 + i * 130)); return <div key={i} style={{ overflow: "hidden" }}><div style={{ ...titulo, fontSize: corpo, lineHeight: 1.08, color: colors.surface, transform: `translateY(${(1 - e) * 110}%)` }}>{l}</div></div>; })}
    {sub && <div style={{ ...MONO10, fontSize: 26, color: "#AAB4C2", marginTop: 22, opacity: prog(t, 500, 800) }}>{sub}</div>}
  </AbsoluteFill>
);
/** imagem na mira: quatro cantos fecham no ponto (fx, fy da imagem, 0–1) enquanto ela se aproxima; `rotulo` e `fonte` dizem o que é e de quem */
export const Alvo: React.FC<{ t: number; children: ReactNode; rotulo?: string; fonte?: string; fx?: number; fy?: number; zoom?: [number, number]; durMs?: number; altura?: number; mira?: number; topo?: number; cinza?: boolean }> = ({ t, children, rotulo, fonte, fx: x = 0.5, fy: y = 0.5, zoom = [1, 1.25], durMs = 3000, altura = 560, mira = 190, topo = 300, cinza = false }) => {
  const z = mix(zoom[0], zoom[1], inOut(prog(t, 0, durMs))), f = outCubic(prog(t, 250, 950)), L = mix(620, mira, f), cx = 360, cy = altura / 2;
  const dx = Math.max(-(z - 1) * 360, Math.min((z - 1) * 360, (0.5 - x) * 720 * z)), dy = Math.max((-(z - 1) * altura) / 2, Math.min(((z - 1) * altura) / 2, (0.5 - y) * altura * z));
  const px = cx + (x - 0.5) * 720 * z + dx, py = cy + (y - 0.5) * altura * z + dy, c = colors.primary;
  return (
    <AbsoluteFill>
      <div style={{ position: "absolute", left: 0, top: topo, width: 720, height: altura, overflow: "hidden", borderTop: `3px solid ${c}`, borderBottom: `3px solid ${c}`, clipPath: `inset(${(1 - outCubic(prog(t, 0, 380))) * 50}% 0)` }}>
        <div style={{ position: "absolute", inset: 0, transform: `translate(${dx}px,${dy}px) scale(${z})`, filter: cinza ? "grayscale(1) contrast(1.1)" : undefined }}>{children}</div>
        {mira > 0 && <svg width={720} height={altura} style={{ position: "absolute", inset: 0, opacity: f }}>
          {[[-1, -1], [1, -1], [1, 1], [-1, 1]].map(([a, b], i) => <path key={i} d={`M${px + (a * L) / 2} ${py + (b * L) / 2 - b * 38}V${py + (b * L) / 2}H${px + (a * L) / 2 - a * 38}`} fill="none" stroke={c} strokeWidth={6} />)}
          <circle cx={px} cy={py} r={6} fill={c} /><circle cx={px} cy={py} r={10 + ((t % 1300) / 1300) * 60} fill="none" stroke={c} strokeWidth={3} opacity={1 - (t % 1300) / 1300} />
        </svg>}
        {rotulo && <div style={{ position: "absolute", left: 40, bottom: 26, background: c, color: "#fff", ...titulo, fontSize: 30, padding: "7px 16px", opacity: prog(t, 600, 800) }}>{rotulo}</div>}
      </div>
      {fonte && <div style={{ position: "absolute", left: 40, top: topo + altura + 14, ...MONO10, letterSpacing: 0.3, fontSize: 18, color: "#AAB4C2", opacity: prog(t, 500, 900) }}>{fonte}</div>}
    </AbsoluteFill>
  );
};
/** retrato e frase de alguém: `palavras` entram nos instantes `em` (ou em sequência); use só frase verdadeira, com data e lugar em `onde` */
export const Citacao: React.FC<{ t: number; foto: ReactNode; frase: string; nome: string; cargo: string; onde?: string; emMs?: number; passoMs?: number; corpo?: number; aspas?: boolean }> = ({ t, foto, frase, nome, cargo, onde, emMs = 500, passoMs = 160, corpo = 56, aspas = true }) => {
  const e = outCubic(prog(t, 0, 600)), ps = frase.split(" ");
  return (
    <AbsoluteFill>
      <div style={{ position: "absolute", left: 0, right: 0, top: 0, height: 700, overflow: "hidden", opacity: e, maskImage: "linear-gradient(#000 62%,transparent)", WebkitMaskImage: "linear-gradient(#000 62%,transparent)" }}><div style={{ position: "absolute", inset: 0, transform: `scale(${1.04 + t / 60000})`, transformOrigin: "50% 30%" }}>{foto}</div><AbsoluteFill style={{ background: "linear-gradient(rgba(5,7,11,.6),transparent 34%,transparent 60%,rgba(5,7,11,.5))" }} /></div>
      <div style={{ position: "absolute", left: 40, top: 500, display: "flex", transform: `translateX(${(1 - e) * -500}px)` }}><div style={{ width: 9, background: colors.primary }} /><div style={{ background: "rgba(8,11,17,.9)", padding: "9px 18px" }}><div style={{ ...titulo, fontSize: 32, color: "#fff" }}>{nome}</div><div style={{ ...MONO10, letterSpacing: 0.4, fontSize: 19, color: "#C4CCD6" }}>{cargo}</div></div></div>
      <div style={{ position: "absolute", left: 40, right: 40, top: 620, ...titulo, fontSize: corpo, lineHeight: 1.12, color: colors.surface }}>{ps.map((p, i) => <span key={i} style={{ opacity: prog(t, emMs + i * passoMs, emMs + i * passoMs + 160) }}>{i === 0 && aspas ? "“" : ""}{p}{i === ps.length - 1 && aspas ? "”" : " "}</span>)}{onde && <div style={{ ...MONO10, letterSpacing: 0.4, fontSize: 20, color: "#AAB4C2", marginTop: 14, opacity: prog(t, emMs, emMs + 300) }}>{onde}</div>}</div>
    </AbsoluteFill>
  );
};
/** o que cada lado diz, um sobre o outro: o lado que fala agora acende, o outro escurece */
export const Versoes: React.FC<{ t: number; lados: { foto: ReactNode; quem: string; diz: string; emMs: number; cor?: string }[] }> = ({ t, lados }) => {
  const vez = lados.reduce((a, l, i) => (t >= l.emMs ? i : a), 0);
  return (
    <AbsoluteFill>{lados.map((l, i) => { const e = outCubic(prog(t, l.emMs, l.emMs + 520)), H = 290; return (
      <div key={i} style={{ position: "absolute", left: 30, width: 660, top: 250 + i * (H + 24), height: H, display: "flex", background: "#121823", overflow: "hidden", opacity: e * (vez === i || t > lados[lados.length - 1].emMs + 2400 ? 1 : 0.45), transform: `translateX(${(1 - e) * (i % 2 ? 720 : -720)}px)`, borderLeft: `10px solid ${l.cor ?? colors.primary}` }}>
        <div style={{ position: "relative", width: 220, overflow: "hidden" }}>{l.foto}</div>
        <div style={{ flex: 1, padding: "24px 22px" }}><div style={{ ...MONO10, fontSize: 21, color: l.cor ?? colors.primary }}>{l.quem}</div><div style={{ ...titulo, fontSize: 41, lineHeight: 1.12, color: colors.surface, marginTop: 12 }}>{l.diz}</div></div>
      </div>); })}</AbsoluteFill>
  );
};
/** ficha de apuração: número (ou palavra) grande e o que ele é, um por linha */
export const FichaFatos: React.FC<{ t: number; itens: { valor: string; texto: string; emMs: number }[]; largura?: number }> = ({ t, itens, largura = 640 }) => (
  <div style={{ width: largura }}>{itens.map((x, i) => { const e = outCubic(prog(t, x.emMs, x.emMs + 420)); return <div key={i} style={{ display: "flex", alignItems: "center", gap: 22, height: 118, marginBottom: 14, background: "rgba(8,11,17,.86)", borderLeft: `9px solid ${colors.primary}`, clipPath: `inset(0 ${(1 - e) * 100}% 0 0)`, padding: "0 22px" }}><div style={{ ...titulo, fontSize: 84, color: colors.accent, minWidth: 70, textAlign: "center" }}>{x.valor}</div><div style={{ ...titulo, fontSize: 40, lineHeight: 1.08, color: colors.surface }}>{x.texto}</div></div>; })}</div>
);
/** número que dispara e trava, com o nome embaixo */
export const NumeroNoticia: React.FC<{ t: number; ate: number; texto: string; durMs?: number; corpo?: number }> = ({ t, ate, texto, durMs = 700, corpo = 330 }) => {
  const u = prog(t, 0, durMs), bate = t > durMs ? 1 + 0.12 * Math.exp(-(t - durMs) / 120) : 1;
  return <div style={{ textAlign: "center", width: 680 }}><div style={{ ...titulo, fontSize: corpo, lineHeight: 0.95, color: colors.primary, transform: `scale(${bate})` }}>{num(ate * outCubic(u))}</div><div style={{ ...titulo, fontSize: 54, color: colors.surface, opacity: prog(t, durMs * 0.6, durMs) }}>{texto}</div></div>;
};
