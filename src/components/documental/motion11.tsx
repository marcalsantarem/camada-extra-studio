/** Décima primeira parte da biblioteca: papelada (cheque e gaveta). Quadro 720×1280. */
import { AbsoluteFill } from "remotion";
import { inOut, mix, outCubic, prog } from "../../lib/globo";
import { colors, fonts } from "../../theme/tokens";
import { titulo } from "./motion";

type DadosCheque = { pagador: string; favorecido: string; valor: string; data?: string };
const Papel: React.FC<DadosCheque> = ({ pagador, favorecido, valor, data }) => (
  <div style={{ position: "relative", width: 640, height: 290, background: "linear-gradient(115deg,#DCE9DF,#F1EFDD 55%,#D3E2DB)", borderRadius: 8, boxShadow: "0 16px 34px rgba(0,0,0,.5)", color: "#1E2B33", overflow: "hidden" }}>
    <div style={{ position: "absolute", inset: 0, background: "repeating-linear-gradient(28deg,rgba(38,92,78,.09) 0 2px,transparent 2px 9px)" }} />
    <div style={{ position: "absolute", inset: 10, border: "2px solid rgba(38,92,78,.45)", borderRadius: 4 }} />
    <div style={{ position: "absolute", left: 32, top: 26, ...titulo, fontSize: 26 }}>{pagador}</div>
    <div style={{ position: "absolute", right: 32, top: 24, ...titulo, fontSize: 34, color: "#8E2B2B" }}>{data}</div>
    <div style={{ position: "absolute", left: 32, top: 92, fontFamily: fonts.mono, fontSize: 18, opacity: 0.7 }}>PAGUE A</div>
    <div style={{ position: "absolute", left: 32, right: 32, top: 114, ...titulo, fontSize: 32, borderBottom: "2px solid rgba(30,43,51,.45)", paddingBottom: 6 }}>{favorecido}</div>
    <div style={{ position: "absolute", right: 30, bottom: 34, ...titulo, fontSize: 50, background: "rgba(255,255,255,.75)", border: "3px solid #1E2B33", padding: "2px 16px" }}>{valor}</div>
    <div style={{ position: "absolute", left: 32, bottom: 38, width: 190, borderBottom: "2px solid rgba(30,43,51,.45)" }}><svg width={180} height={48}><path d="M4 36C22 4 34 6 30 32S58 10 66 26s18-20 26-2 22 6 34-6 20 14 46 2" fill="none" stroke="#24407A" strokeWidth={3} /></svg></div>
  </div>
);
/** cheque refeito que cai na mesa; `datas` troca o ano a cada `passoMs` enquanto o valor fica igual; `carimbo` bate em `carimboMs` */
export const Cheque: React.FC<{ t: number; pagador: string; favorecido: string; valor: string; datas?: string[]; passoMs?: number; carimbo?: string; carimboMs?: number; cor?: string; corpo?: number }> = ({ t, pagador, favorecido, valor, datas = [], passoMs = 330, carimbo, carimboMs = 600, cor = "#D42A2A", corpo = 62 }) => {
  const i = Math.max(0, Math.min(datas.length - 1, Math.floor((t - 250) / passoMs))), e = outCubic(prog(t, 0, 420)), b = prog(t, carimboMs, carimboMs + 130), bate = t > carimboMs + 130 ? Math.exp(-(t - carimboMs - 130) / 90) * 7 : 0;
  return (
    <div style={{ position: "relative", width: 640, height: 290, transform: `translateY(${(1 - e) * -500 + bate}px) rotate(${mix(-14, -3, e) + t / 3500}deg) scale(${1 + t / 50000})` }}>
      {[2, 1].map((k) => (i >= k ? <div key={k} style={{ position: "absolute", inset: 0, transform: `translate(${k * 9}px,${k * 14}px) rotate(${k * 2.2}deg)`, filter: "brightness(.72)" }}><Papel pagador={pagador} favorecido={favorecido} valor={valor} data={datas[i - k]} /></div> : null))}
      <Papel pagador={pagador} favorecido={favorecido} valor={valor} data={datas[i]} />
      {carimbo && b > 0 && <div style={{ position: "absolute", inset: 0, display: "flex", alignItems: "center", justifyContent: "center", opacity: Math.min(1, b * 2), transform: `rotate(-9deg) scale(${mix(2.3, 1, b)})` }}><div style={{ ...titulo, fontSize: corpo, color: cor, border: `7px solid ${cor}`, borderRadius: 10, padding: "4px 22px", background: "rgba(255,255,255,.55)", whiteSpace: "nowrap" }}>{carimbo}</div></div>}
    </div>
  );
};
/** gaveta de escrivaninha vista de cima, com cheques dentro: abre de `de` a `ate` (0–1) e um cheque cai em cada instante de `caem` */
export const Gaveta: React.FC<{ t: number; de?: number; ate?: number; abreMs?: number; cheques?: number; caem?: number[]; valor?: string; etiqueta?: string }> = ({ t, de = 0, ate = 1, abreMs = 900, cheques = 12, caem = [], valor = "US$ 4.085", etiqueta }) => {
  const a = mix(de, ate, inOut(prog(t, 0, abreMs))), fundo = 400 * a, topo = 330, W = 600, L = 60;
  const r = (i: number, k: number) => { const s = Math.sin(i * 91.7 + k * 37.3) * 43758.5; return s - Math.floor(s); };
  const papel = (i: number, extra: React.CSSProperties) => <div key={i} style={{ position: "absolute", width: 640, height: 290, marginLeft: -320, marginTop: -145, ...extra }}><Papel pagador="ESTADOS UNIDOS" favorecido="República de Cuba" valor={valor} data={String(1975 + ((i * 7) % 48))} /></div>;
  const madeira = "repeating-linear-gradient(91deg,rgba(0,0,0,.10) 0 3px,transparent 3px 17px),linear-gradient(#7A4F2B,#56351B)";
  return (
    <AbsoluteFill style={{ transform: `scale(${1.02 + t / 60000})`, transformOrigin: "50% 45%" }}>
      <div style={{ position: "absolute", left: 0, right: 0, top: 215, height: 115, background: madeira, boxShadow: "0 12px 30px rgba(0,0,0,.6)", borderTop: "4px solid #9C6B3E" }} />
      <div style={{ position: "absolute", left: L, top: topo, width: W, height: fundo, background: "#2A1A0E", overflow: "hidden", borderLeft: "16px solid #6B4425", borderRight: "16px solid #6B4425", boxSizing: "border-box" }}>
        {Array.from({ length: cheques }, (_, i) => papel(i, { left: mix(120, W - 150, r(i, 1)), top: mix(50, 370, r(i, 2)) + (400 * a - 400) * 0.45, transform: `rotate(${mix(-38, 38, r(i, 3))}deg) scale(.46)` }))}
        <div style={{ position: "absolute", left: 0, right: 0, top: 0, height: 120, background: "linear-gradient(rgba(0,0,0,.75),transparent)" }} />
      </div>
      {caem.map((c, i) => { const q = prog(t, c, c + 520), e = q * q; return q > 0 ? papel(100 + i, { left: mix(360 + (r(i, 7) - 0.5) * 300, 360 + (r(i, 4) - 0.5) * 230, e), top: mix(270, topo + 110 + r(i, 5) * 170, e), opacity: Math.min(1, q * 5), transform: `rotate(${mix(40 * (r(i, 6) - 0.5), 60 * (r(i, 8) - 0.5), e)}deg) scale(${mix(0.7, 0.47, e)})` }) : null; })}
      <div style={{ position: "absolute", left: L - 26, top: topo + fundo, width: W + 52, height: 138, background: madeira, border: "4px solid #9C6B3E", borderRadius: 8, boxSizing: "border-box", boxShadow: "0 26px 44px rgba(0,0,0,.65)" }}>
        <div style={{ position: "absolute", left: "50%", top: 74, width: 150, height: 24, marginLeft: -75, borderRadius: 14, background: "linear-gradient(#F0CD6B,#9A7422)", boxShadow: "0 9px 12px rgba(0,0,0,.5)" }} />
        {etiqueta && <div style={{ position: "absolute", left: "50%", top: 14, transform: "translateX(-50%)", background: "#EFE6D0", color: colors.background ?? "#0D1117", ...titulo, fontSize: 26, padding: "4px 18px", whiteSpace: "nowrap" }}>{etiqueta}</div>}
      </div>
    </AbsoluteFill>
  );
};
