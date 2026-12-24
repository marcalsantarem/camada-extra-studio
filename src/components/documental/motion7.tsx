/** Sétima parte da biblioteca: cenas desenhadas para os quatro Shorts aprovados (MotionShorts.tsx). Quadro 720×1280 nas de tela cheia. */
import type { ReactNode } from "react";
import { AbsoluteFill, random } from "remotion";
import { inOut, mix, outCubic, prog } from "../../lib/globo";
import { colors } from "../../theme/tokens";
import { titulo } from "./motion";
import { SILHUETAS } from "./motion4";
import { MONO, Pixel, Tela } from "./motion5";

export const treme = (t: number, em: number, f = 16) => (t > em ? `translate(${Math.sin(t / 13) * f * Math.exp(-(t - em) / 200)}px,${Math.cos(t / 10) * f * Math.exp(-(t - em) / 200)}px)` : undefined);
/** xícara de café fumegando */
export const Xicara: React.FC<{ t: number; tamanho?: number }> = ({ t, tamanho = 460 }) => (
  <svg width={tamanho} height={tamanho} viewBox="0 0 200 200" style={{ overflow: "visible" }}>
    {[70, 95, 120].map((x, i) => <path key={x} d={`M${x} 82C${x - 14 + Math.sin(t / 420 + i) * 7} 60 ${x + 16 + Math.sin(t / 380 + i * 2) * 7} 44 ${x + Math.sin(t / 500 + i) * 9} 16`} fill="none" stroke="#fff" strokeWidth={6} strokeLinecap="round" opacity={0.22 + 0.13 * Math.sin(t / 300 + i * 2)} style={{ filter: "blur(2px)" }} />)}
    <ellipse cx={95} cy={178} rx={82} ry={13} fill="#B9AE98" /><ellipse cx={95} cy={174} rx={82} ry={13} fill={colors.surface} />
    <path d="M142 108C178 100 178 148 136 148" fill="none" stroke={colors.surface} strokeWidth={11} /><path d="M42 92H148C148 140 132 170 95 170S42 140 42 92Z" fill={colors.surface} /><path d="M42 92H70C70 130 76 158 95 170C58 170 42 140 42 92Z" fill="#D8CFBD" />
    <ellipse cx={95} cy={92} rx={53} ry={11} fill="#E9E1D0" /><ellipse cx={95} cy={93} rx={47} ry={8.5} fill="#4A2A17" />
  </svg>
);
/** palácio inventado; `cai` 0–1 desmorona, `bandeira` 0–1 derruba o mastro */
export const Palacio: React.FC<{ t: number; cai?: number; bandeira?: number; largura?: number }> = ({ t, cai = 0, bandeira = 0, largura = 640 }) => {
  const bloco = (x: number, y: number, w: number, h: number, c: string, i: number) => { const e = prog(cai, i * 0.07, i * 0.07 + 0.55) ** 2; return <g key={i} transform={`translate(${x + (random(`px${i}`) - 0.5) * 90 * e} ${y + (300 - y - h * 0.45) * e}) rotate(${(random(`pr${i}`) - 0.5) * 70 * e} ${w / 2} ${h / 2})`}><rect width={w} height={h} fill={c} stroke="#5A4327" strokeWidth={2.5} />{h > 40 && Array.from({ length: Math.floor(w / 26) }, (_, j) => <path key={j} d={`M${8 + j * 26} ${h * 0.75}V${h * 0.42}a7 7 0 0 1 14 0V${h * 0.75}Z`} fill="#3E2A17" />)}</g>; };
  return (
    <svg width={largura} height={largura * 0.8} viewBox="0 -100 400 420" style={{ overflow: "visible" }}>
      <g transform={`rotate(${bandeira ** 2 * 98} 200 60)`}><path d="M200 62V-70" stroke="#3E2A17" strokeWidth={6} /><path d={`M203 -68Q${225} ${-78 + Math.sin(t / 180) * 6} 245 -66T286 -66V-30Q265 ${-22 + Math.sin(t / 180) * 6} 245 -30T203 -30Z`} fill={colors.primary} /></g>
      {bloco(20, 210, 180, 90, "#D9BD8A", 0)}{bloco(200, 210, 180, 90, "#CDAF7B", 1)}{bloco(45, 135, 155, 76, "#E3C998", 2)}{bloco(200, 135, 155, 76, "#D6B984", 3)}{bloco(90, 62, 220, 74, "#EBD4A6", 4)}{bloco(150, 40, 100, 24, "#D9BD8A", 5)}
      {cai > 0 && Array.from({ length: 12 }, (_, i) => <circle key={i} cx={30 + random(`fu${i}`) * 340} cy={300 - random(`fv${i}`) * 170 - cai * 70} r={(20 + random(`fr${i}`) * 38) * Math.min(1, cai * 3)} fill="#B8A98F" opacity={0.62 * (1 - cai * 0.75)} style={{ filter: "blur(6px)" }} />)}
      <path d="M-160 302H560" stroke="#5A4327" strokeWidth={6} />
    </svg>
  );
};
export const CEU = "linear-gradient(#F0B56A,#E98B4A 45%,#B8573A)";
/** cinco navios em fila; `fogo` = instantes dos disparos (ms da cena) */
export const Navios: React.FC<{ t: number; fogo?: number[] }> = ({ t, fogo = [] }) => (
  <AbsoluteFill style={{ background: CEU, overflow: "hidden", transform: fogo.map((f) => treme(t, f, 14)).filter(Boolean).pop() }}>
    <div style={{ position: "absolute", left: 90, top: 400, width: 170, height: 170, borderRadius: 99, background: "#FFE9B8", opacity: 0.85 }} />
    {[0, 1, 2, 3, 4].map((i) => { const e = outCubic(prog(t, i * 230, i * 230 + 900)), y = 545 + i * 128, s = 0.6 + i * 0.12, x = mix(980, [220, 500, 230, 480, 300][i], e), f = fogo.map((q) => t - q - i * 90).filter((q) => q >= 0 && q < 320).pop();
      return <div key={i}><svg width={420} height={220} viewBox="0 0 420 220" style={{ position: "absolute", left: x - 210, top: y - 181 + 17 * s, transform: `scale(${s}) translateY(${Math.sin(t / 420 + i) * 5}px)`, transformOrigin: "50% 86%", overflow: "visible" }}><g fill="#26201F"><path d="M14 146H406L372 194H52Z" /><path d="M120 112H300V146H120Z" /><path d="M150 40H178V112H150ZM216 40H244V112H216Z" /><path d="M92 146V24M324 146V24" stroke="#26201F" strokeWidth={6} /><path d="M60 126L-8 112V102L62 114Z" /></g><path d="M20 158H400" stroke={colors.primary} strokeWidth={5} />{[164, 230].map((q, j) => [0, 1, 2].map((z) => { const u = ((t / 1700 + z / 3 + j * 0.2) % 1); return <circle key={`${j}${z}`} cx={q + u * 70} cy={34 - u * 60} r={9 + u * 20} fill="#3A302C" opacity={0.5 * (1 - u)} />; }))}{f !== undefined && <g transform="translate(-14 106)" opacity={1 - f / 320}><circle r={30 + f / 7} fill="#FFD35A" /><circle r={16 + f / 14} fill="#fff" /><path d="M0 -16L-150 0L0 16Z" fill="#FF8A2B" /></g>}</svg><div style={{ position: "absolute", left: -60, right: -60, top: y, height: 400, background: `color-mix(in srgb, #1B6C80 ${100 - i * 11}%, #082A38)`, clipPath: `polygon(${Array.from({ length: 41 }, (_, j) => `${j * 2.5}% ${6 + Math.sin(j * 0.9 + t / 420 + i * 2) * 6}px`).join(",")},100% 100%,0 100%)` }} /></div>; })}
  </AbsoluteFill>
);
/** coroa dourada simples */
export const Coroa: React.FC<{ largura: number }> = ({ largura }) => <svg width={largura} height={largura * 0.62} viewBox="0 0 100 62" style={{ display: "block" }}><path d="M6 56L2 12L27 32L50 3L73 32L98 12L94 56Z" fill={colors.accent} stroke="#7A4A05" strokeWidth={4} strokeLinejoin="round" />{[25, 50, 75].map((x) => <circle key={x} cx={x} cy={45} r={5} fill={colors.primary} />)}</svg>;
/** chuva inclinada, transparente: ponha por cima de outra peça */
export const Chuva: React.FC<{ t: number; qtd?: number }> = ({ t, qtd = 170 }) => <Tela desenha={(g, w, h) => { g.strokeStyle = "rgba(200,220,240,.3)"; for (let i = 0; i < qtd; i++) { const v = 0.8 + random(`cv${i}`) * 0.9, y = ((random(`cy${i}`) * h + t * v) % (h + 60)) - 60, x = ((random(`cx${i}`) * (w + 400) - t * v * 0.3) % (w + 400) + w + 400) % (w + 400) - 100; g.lineWidth = v * 1.3; g.beginPath(); g.moveTo(x, y); g.lineTo(x - 13 * v, y + 44 * v); g.stroke(); } }} />;
/** farol na rocha; `luz` 0–1; `gente` = opacidade dos três faroleiros */
export const Farol: React.FC<{ t: number; luz: number; gente?: number[]; children?: ReactNode }> = ({ t, luz, gente = [], children }) => {
  const a = t / 1500, lado = Math.sin(a);
  return (
    <AbsoluteFill style={{ background: "linear-gradient(#060B16,#12233A 60%,#1D3A52)", overflow: "hidden" }}>
      <svg width={720} height={1280} style={{ position: "absolute" }}>
        <defs><linearGradient id="fa-luz" x1="0" x2="1"><stop offset="0" stopColor="#FFE9A8" stopOpacity={0.85} /><stop offset="1" stopColor="#FFE9A8" stopOpacity={0} /></linearGradient></defs>
        {Array.from({ length: 50 }, (_, i) => <circle key={i} cx={random(`ex${i}`) * 720} cy={random(`ey${i}`) * 640} r={1.4} fill="#fff" opacity={0.2 + 0.4 * random(`eo${i}`)} />)}
        {luz > 0 && [1, -1].map((s) => <path key={s} d={`M360 482L${360 + s * lado * 780} ${482 - 105}V${482 + 105}Z`} fill="#FFE9A8" opacity={luz * 0.34 * (0.4 + Math.abs(lado) * 0.6)} style={{ filter: "blur(5px)" }} />)}
      </svg>
      {children}
      <svg width={720} height={1280} style={{ position: "absolute" }}>
        <path d="M60 1280L110 1020L190 960L240 890L330 850L430 846L520 900L600 990L650 1100L690 1280Z" fill="#0B121C" /><path d="M330 850L430 846L520 900L470 1000L380 960Z" fill="#16202E" />
        <path d="M318 850L336 520H384L402 850Z" fill="#D9D4C8" /><path d="M360 520H384L402 850H366Z" fill="#A9A69E" />{[0, 1].map((i) => <path key={i} d={`M${330 - i * -6 + (i ? -14 : 0)} ${630 + i * 120}H${390 + (i ? 14 - 6 : 0)}L${393 + (i ? 9 : 0)} ${680 + i * 120}H${327 - (i ? 9 : 0)}Z`} fill={colors.primary} />)}
        <rect x={322} y={506} width={76} height={16} fill="#2A323E" /><rect x={336} y={456} width={48} height={52} fill={luz > 0.1 ? `rgba(255,235,170,${0.35 + luz * 0.65})` : "#121B28"} stroke="#2A323E" strokeWidth={5} /><path d="M328 456L360 424L392 456Z" fill={colors.primary} />
        {luz > 0 && <circle cx={360} cy={482} r={70} fill="#FFE9A8" opacity={luz * 0.32} style={{ filter: "blur(16px)" }} />}
        {gente.map((o, i) => <path key={i} d={SILHUETAS.pessoa.d} transform={`translate(${445 + i * 48} ${876 + i * 18}) scale(${0.92})`} fill="#F4EFE6" opacity={o} />)}
        {[0, 1, 2].map((i) => <path key={i} d={`M-40 ${1090 + i * 62}${Array.from({ length: 11 }, (_, j) => `q40 ${(j % 2 ? 1 : -1) * (17 + 5 * Math.sin(t / 500 + i))} 80 0`).join("")}V1290H-40Z`} transform={`translate(${Math.sin(t / 900 + i * 2) * 30} 0)`} fill={["#17405A", "#113248", "#0B2436"][i]} opacity={0.94} />)}
      </svg>
    </AbsoluteFill>
  );
};
/** capa de chuva amarela num cabide */
export const CapaChuva: React.FC<{ largura: number }> = ({ largura }) => <svg width={largura} height={largura * 1.35} viewBox="0 0 200 270"><path d="M100 0V26M88 24H112" stroke="#C9C2B4" strokeWidth={8} strokeLinecap="round" /><path d="M72 40Q100 14 128 40L168 78L186 188L152 194L146 120L158 258H42L54 120L48 194L14 188L32 78Z" fill="#E9B53C" stroke="#5A3B08" strokeWidth={5} strokeLinejoin="round" /><path d="M72 40Q100 70 128 40Q100 24 72 40Z" fill="#9A6D14" /><path d="M100 56V256" stroke="#5A3B08" strokeWidth={4} />{[92, 134, 176, 218].map((y) => <circle key={y} cx={90} cy={y} r={5} fill="#5A3B08" />)}</svg>;
export const FOS = "#7CFFB2";
/** tela de computador antigo, letras verdes sendo digitadas; cada linha é [quem fala, texto, emMs] */
export const Fosforo: React.FC<{ t: number; linhas: [quem: string, texto: string, emMs: number][]; corpo?: number }> = ({ t, linhas, corpo = 46 }) => <AbsoluteFill style={{ background: "radial-gradient(ellipse,#06281A,#020906)", padding: "330px 60px 0", boxSizing: "border-box", ...MONO, fontSize: corpo, lineHeight: 1.35, color: FOS, textShadow: `0 0 14px ${FOS}` }}>{linhas.map(([q, x, em], i) => t >= em && <div key={i} style={{ marginBottom: 34 }}><div style={{ opacity: 0.55, fontSize: corpo * 0.62 }}>{q}</div>{x.slice(0, Math.floor((t - em) / 34))}{!linhas.some((l, j) => j > i && t >= l[2]) && <span style={{ opacity: Math.floor(t / 270) % 2 }}>█</span>}</div>)}</AbsoluteFill>;
/** próxima palavra mais provável, em tamanho de Short (porcentagens ilustrativas) */
export const Provavel: React.FC<{ t: number; frase: string; opcoes: { palavra: string; v: number }[]; escolheMs?: number }> = ({ t, frase, opcoes, escolheMs = 1750 }) => { const ok = t > escolheMs; return <div style={{ width: 610, ...titulo, color: colors.surface }}><div style={{ fontSize: 54, lineHeight: 1.35, marginBottom: 46 }}>{frase} <span style={{ padding: "2px 16px", borderRadius: 12, background: ok ? colors.primary : "rgba(244,239,230,.14)" }}>{ok ? opcoes[0].palavra : "        ?        "}</span></div>{opcoes.map(({ palavra: p, v: f }, i) => { const v = f * 100, e = outCubic(prog(t, 350 + i * 150, 1450 + i * 150)); return <div key={p} style={{ marginBottom: 24, fontSize: 38, opacity: ok && i ? 0.35 : 1 }}><div style={{ display: "flex", justifyContent: "space-between" }}><span>{p}</span><span>{Math.round(v * e)}%</span></div><div style={{ height: 30, marginTop: 6, borderRadius: 15, background: "rgba(244,239,230,.1)" }}><div style={{ width: `${v * e}%`, height: 30, borderRadius: 15, background: ok && !i ? colors.primary : colors.secondary }} /></div></div>; })}</div>; };
/** sala com um computador aceso; a porta fecha e aparece um aviso */
export const Porta: React.FC<{ t: number; aviso?: string; tela?: string }> = ({ t, aviso = "", tela = "" }) => { const k = inOut(prog(t, 250, 1350)); return <AbsoluteFill style={{ background: "linear-gradient(#2A3240,#171C26)", perspective: 1400 }}><div style={{ position: "absolute", left: 170, top: 390, width: 380, height: 700, background: "radial-gradient(ellipse at 50% 60%,#0D5A3A,#03120B)", boxShadow: "0 0 0 20px #4A3524", overflow: "hidden" }}><div style={{ position: "absolute", left: 95, top: 170, width: 190, height: 150, borderRadius: 18, background: "#07130D", border: `6px solid ${FOS}`, boxShadow: `0 0 50px ${FOS}`, ...MONO, fontSize: 26, color: FOS, padding: 14, boxSizing: "border-box", whiteSpace: "pre-line" }}>{tela}</div><svg width={380} height={400} viewBox="-60 -110 120 126" style={{ position: "absolute", left: 0, bottom: -60 }}><path d={SILHUETAS.pessoa.d} fill="#020604" /></svg></div><div style={{ position: "absolute", left: 170, top: 390, width: 380, height: 700, transformOrigin: "0 50%", transform: `rotateY(${mix(-100, 0, k)}deg)`, background: "linear-gradient(90deg,#7A4B2A,#935C35)", border: "8px solid #5A351B", boxSizing: "border-box" }}><div style={{ position: "absolute", inset: "50px 50px 380px", border: "6px solid #6B4022" }} /><div style={{ position: "absolute", inset: "350px 50px 50px", border: "6px solid #6B4022" }} /><div style={{ position: "absolute", right: 22, top: 330, width: 34, height: 34, borderRadius: 30, background: colors.accent }} /></div>{aviso && t > 1350 && <div style={{ position: "absolute", left: 0, right: 0, top: 610, display: "flex", justifyContent: "center" }}><div style={{ ...titulo, padding: "14px 26px", background: colors.surface, color: colors.ink, fontSize: 40, borderRadius: 8, transform: `rotate(-3deg) scale(${outCubic(prog(t, 1350, 1550))})` }}>{aviso}</div></div>}</AbsoluteFill>; };
export const BICHOS = [["GG......GG", ".GGGGGGGG.", ".GGWWWWGG.", ".GGWKKWGG.", ".GGWWWWGG.", "..GGGGGG..", "..GG..GG.."], ["....YY....", "..YYYYYY..", ".YWWYYWWY.", ".YWKYYKWY.", ".YYYYYYYY.", ".YKYKKYKY.", "..YYYYYY.."], ["C...CC...C", "CC.CCCC.CC", "CCCWCCWCCC", ".CCCCCCCC.", "..CCKKCC..", "...CCCC...", "....CC...."]];
export const NAVE = [".....R.....", "....RRR....", "....RRR....", ".BBBBBBBBB.", "BBBBBBBBBBB", "BBBBBBBBBBB"];
/** invasão em pixels: `vivos(t)` = quantos restam; quanto menos, mais rápido o bando anda */
export const Invasao: React.FC<{ t: number; vivos: (t: number) => number; base?: number; mostra?: boolean }> = ({ t, vivos, base = 1, mostra = true }) => {
  const C = 6, L = 6, N = C * L, v = (u: number) => base * (0.045 + 0.62 * (1 - vivos(u) / N) ** 2.4);
  let x = 0; for (let u = 0; u < t; u += 40) x += v(u) * 40; // distância andada
  const n = Math.round(vivos(t)), sobra = n <= 1, faixa = sobra ? 560 : 130, z = (x * (sobra ? 1.5 : 1)) % (faixa * 2), dx = (z < faixa ? z : faixa * 2 - z) - faixa / 2, passo = Math.floor(x / 34) % 2, ordem = Array.from({ length: N }, (_, i) => i).sort((a, b) => random(`iv${a}`) - random(`iv${b}`)), some = (i: number) => N - ordem.indexOf(i);
  const alvo = ordem[Math.max(0, N - 1 - 0)], pos = (i: number): [number, number] => sobra ? [360, 470] : [360 + ((i % C) - (C - 1) / 2) * 96, 420 + Math.floor(i / C) * 84], nx = sobra ? 360 + Math.sin(t / 260) * 240 : 360 + Math.sin(t / 700) * 190, tiro = (t % 420) / 420;
  return (
    <AbsoluteFill style={{ background: "#04040A", overflow: "hidden" }}>
      {Array.from({ length: 46 }, (_, i) => <div key={i} style={{ position: "absolute", left: random(`xs${i}`) * 720, top: (random(`ys${i}`) * 1280 + t * 0.03) % 1280, width: 4, height: 4, background: "#fff", opacity: 0.35 }} />)}
      {Array.from({ length: N }, (_, i) => { const vivo = sobra ? i === alvo && n > 0 : some(i) > N - n, [px, py] = pos(i), foi = !vivo && !sobra && some(i) === N - n; return (vivo || foi) && <div key={i} style={{ position: "absolute", left: px + dx - 35, top: py + (passo ? 5 : 0) }}>{vivo ? <Pixel mapa={BICHOS[Math.floor(i / C / 2) % 3]} px={7} style={{ display: "block", transform: passo ? "scaleX(-1) scaleY(.94)" : undefined }} /> : <svg width={70} height={60} viewBox="-35 -30 70 60">{Array.from({ length: 8 }, (_, j) => <rect key={j} x={Math.cos(j * 0.785) * 24 - 4} y={Math.sin(j * 0.785) * 22 - 4} width={9} height={9} fill={j % 2 ? "#FFC93C" : "#fff"} />)}</svg>}</div>; })}
      <div style={{ position: "absolute", left: nx - 4, top: mix(1010, 460, tiro), width: 8, height: 34, background: "#fff" }} /><div style={{ position: "absolute", left: nx - 44, top: 1020 }}><Pixel mapa={NAVE} px={8} /></div>
      {mostra && <div style={{ position: "absolute", left: 60, right: 60, top: 1085, ...MONO, fontSize: 27, color: "#fff" }}><div style={{ display: "flex", justifyContent: "space-between" }}><span>VELOCIDADE</span><span>INIMIGOS {String(n).padStart(2, "0")}</span></div><div style={{ display: "flex", gap: 5, marginTop: 8 }}>{Array.from({ length: 20 }, (_, i) => <div key={i} style={{ flex: 1, height: 26, background: i < Math.max(1, Math.round(20 * (1 - (n - 1) / N) ** 1.6)) ? (i > 13 ? "#EF4444" : i > 7 ? "#F59E0B" : "#3DDC84") : "#1D2230" }} />)}</div></div>}
    </AbsoluteFill>
  );
};
