#!/usr/bin/env python3
"""Shorts tirados do vídeo do dia 30 (python3 episodes/ano-de-branco/build_shorts.py): prévia (calcinha amarela e mala) e o do dia (velas em Copacabana).
Fotos ab_*: Agência Brasil ("A republicação é gratuita desde que citada a fonte"), em cartão porque são pequenas."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from doc_kit import *

LONGO = "ano-de-branco"
AB = "https://agenciabrasil.ebc.com.br/geral/noticia/"
def ab(t, a, u, y): return dict(title=t, author=f"{a}/Agência Brasil", source="Agência Brasil", license="Republicação livre com crédito", url=AB + u, year=y)
ARP, UMB = "2024-02/homenagem-iemanja-reune-milhares-de-pessoas-no-arpoador", "2023-12/reveillon-no-rio-comecou-com-umbanda-hoje-afastada-da-festa"
arq = ROOT / f"episodes/{LONGO}/creditos.json"; cred = json.loads(arq.read_text())
cred.update({k: ab("Dia de Iemanjá no Arpoador, Rio", "Fernando Frazão", ARP, "2024") for k in ("ab_flores", "ab_praia", "ab_ondas", "ab_cestos", "ab_rosa", "ab_altar", "ab_mae")})
cred["ab_tambores"] = ab("Dia de Iemanjá no Arpoador, Rio", "Tomaz Silva", UMB, "2023")
cred["ab_gira"] = ab("Oferendas a Iemanjá na Praia Vermelha, Rio", "Tânia Rêgo", "2025-12/umbanda-faz-culto-iemanja-na-vespera-do-reveillon-no-rio", "2025")
cred.pop("ab_cristo", None)
cred["ab_fogos"] = dict(ab("Réveillon de Copacabana", "", "2015-01/cerca-de-dois-milhoes-de-pessoas-fazem-do-reveillon-de-copacabana-o-maior-do", "2015"), author="Nielmar de Oliveira/Agência Brasil")
arq.write_text(json.dumps(cred, ensure_ascii=False, indent=1) + "\n")

BR, AMA, VERM2 = "#F2EFE8", "#F2C230", "#D3342B"
PELE = ["#5A3A28", "#8A5A3C", "#3E281C", "#B9835C"]
CORES = [AMA, VERM2, "#F08DB0", "#3FA35B", "#4C8FD6"]
NOITE = dict(key="#A8BEE8", rim="#6E8AC4", background="#0A0F1A", ambient=1.2, angle=.75)
QUENTE = dict(key="#FFD9A8", rim="#9FB4F0", background="#120F14", ambient=.6, angle=.7)
SALA = dict(ambient=.5, beam=.18, focus=[0, 1.5, 0], angle=.62)
def ate(o, a=None, b=None): return [dict(i, **({"fromMs": a} if a is not None else {}), **({"untilMs": b} if b is not None else {})) for i in o]
def anda(o, *ch): return [dict(i, moves=[dict(atMs=a, position=[i["position"][0] + x, i["position"][1] + y, i["position"][2] + z]) for a, x, y, z in ch]) for i in o]
def pessoa(x, z, cor=BR, pele=0, e=1.0, y=.02, turb=False):
    return [cil(.075 * e, .56 * e, .19 * e, [x, y + .28 * e, z], cor), bola(.115 * e, [x, y + .66 * e, z], PELE[pele % 4])] + ([bola(.108 * e, [x, y + .715 * e, z - .02], cor)] if turb else [])
def povo(linhas, n, dx, z0, dz, cores=(BR,), e=1.0, y=.08):
    return [i for l in range(linhas) for c in range(n) for i in pessoa(-(n - 1) * dx / 2 + c * dx + (.25 * dx if l % 2 else -.25 * dx), z0 + l * dz, cores[(c * 2 + l) % len(cores)], c + l, e, y)]
def vela(x, z, h=.22, y=.08, e=1.0): return [cil(.035 * e, h, .035 * e, [x, y + h / 2, z], "#F4EEDD"), bola(.045 * e, [x, y + h + .05 * e, z], "#FFB02E", glow=2.2), cil(.002, .15 * e, .04 * e, [x, y + h + .14 * e, z], "#FF8A1F", glow=2.2)]
def flor(x, z, cor=BR, y=.08): return [cil(.012, .2, .012, [x, y + .1, z], "#4C8A45"), bola(.06, [x, y + .23, z], cor)]
def calcinha(x, y, z, cor, e=1.0, n=30, glow=.35):
    """roupa de baixo: elástico claro, lacinho e cavas curvas (faixas finas, para a lateral não virar escada)"""
    def larg(u): return 1.0 if u < .2 else .24 + .76 * ((1 - u) / .8) ** 2
    return [*[bloco([larg((j + .5) / n) * e, .66 * e / n * 1.6, .05], [x, y - (.04 + .66 * (j + .5) / n) * e, z - j * .0012], cor, glow=glow) for j in range(n)],
            bloco([1.03 * e, .08 * e, .07], [x, y, z + .01], "#FFF6E0", glow=.5), *[bola(.045 * e, [x + d * e, y - .02 * e, z + .06], "#FFF6E0", glow=.5) for d in (-.05, .05)]]
def praia(prof=2.2, larg=4.6): return [bloco([larg, .06, prof], [0, .05, 2.4 - prof / 2], "#C9AE7C"), bloco([larg, .05, 2.6], [0, .045, 2.4 - prof - 1.3], "#174F73")]
def onda(z, x=0, l=4.4): return bloco([l, .05, .09], [x, .09, z], "#DDF1F8")
def tambor(x, z, h=.8, cor="#8A4B2A"): return [cil(.23, h * .55, .2, [x, .02 + h * .725, z], cor), cil(.2, h * .45, .12, [x, .02 + h * .225, z], cor), cil(.225, .03, .225, [x, .035 + h, z], "#D8C39A"), cil(.236, .03, .236, [x, .02 + h * .9, z], "#2B1D14"), cil(.226, .03, .222, [x, .02 + h * .62, z], "#2B1D14")]
def giro(a, b, x, y, z): return [luz([x, y, z], "#FF3B30" if j % 2 else "#3B7BFF", 9, 5, fromMs=t, untilMs=min(b, t + 400)) for j, t in enumerate(range(a, b, 400))]
def mala(x, z, e=1.0, y=.02): return [bloco([.52 * e, .72 * e, .26 * e], [x, y + .44 * e, z], "#B5542C"), bloco([.54 * e, .06 * e, .28 * e], [x, y + .28 * e, z], "#7A3318"), bloco([.54 * e, .06 * e, .28 * e], [x, y + .6 * e, z], "#7A3318"), bloco([.04 * e, .42 * e, .04 * e], [x - .16 * e, y + .98 * e, z], "#C9C3B5"), bloco([.04 * e, .42 * e, .04 * e], [x + .16 * e, y + .98 * e, z], "#C9C3B5"), bloco([.38 * e, .05 * e, .05 * e], [x, y + 1.18 * e, z], "#22272F"), bola(.07 * e, [x - .18 * e, y + .06, z], "#22272F"), bola(.07 * e, [x + .18 * e, y + .06, z], "#22272F")]
def bx(w, d, c="#2A313B"): return dict(shape="box", size=[w, d], color=c)
AREIA = bx(4.8, 5.0, "#3A3427")

# ================================================================== prévia: a cor de baixo
c = Short(LONGO + "-previa", "Cueca amarela e uma mala: os pedidos de ano-novo", longo=LONGO, arco="contagem", emphasis=[("amarela", "accent"), ("vermelha", "primary"), ("mala", "accent"), ("planejamento", "accent"), ("ninguém", "primary"), ("branco", "accent")])
VARAL = [cil(.05, 4.3, .05, [x, 2.15, -.1], "#6B5038") for x in (-1.55, 1.55)] + [bloco([3.1, .025, .025], [0, y, -.1], "#D8D2C4") for y in (4.05, 2.25)]
def varal(t=0): return [*VARAL, *calcinha(-.45, 4.0, 0, AMA, 1.5), placa("DINHEIRO", [-.45, 2.72, .1], 1.75, .5, 90, "#0D1117", glow=.7), *ate([*calcinha(.45, 2.2, 0, VERM2, 1.5), placa("PAIXÃO", [.45, .92, .1], 1.5, .5, 90, "#0D1117", glow=.7)], t or None)]
c.maq("gancho", 6750, [-.9, 2.5, 11.6], [.6, 2.3, 10.4], [0, 2.1, 0], [*varal(5450), bloco([.95, .75, .6], [-.9, .4, .8], "#6B4A2C"), host("padrao", [-.9, .78, .85], (0, "em_panico"), (2200, "apontando"), (5450, "em_panico"), scale=.62, lit=.2)], dict(radius=2.4, color=CHAO), dict(SALA, focus=[0, 2.2, 0]), fov=39, blur=.8)
c.foto("fogos", 9350, "ab_fogos", (.42, .5, 1.02), (.45, .4, 1.2))
c.globo("chile", 12500, gc((9100, -64, -29, 1.7, .05), (12700, -69, -33, 1.2, .1)), (-60, -10), clouds=lv((0, .1)), exposure=.8, countries=["Chile"], pins=[dict(at=[-70.65, -33.45], text="Chile", atMs=10000, size=34, color=AMA)])
c.globo("italia", 14700, gc((12200, 6, 38, 1.0, .05), (14900, 12.2, 42.2, .5, .1)), (15, 20), clouds=lv((0, .1)), exposure=.7, countries=["Italy"], pins=[dict(at=[12.5, 41.9], text="Itália", atMs=12850, size=34)])
RUA = [bloco([4.4, .03, 1.7], [0, .035, .9], "#3B414B"), *[bloco([.5, .01, .07], [-1.7 + i * .85, .055, .9], "#CDBE9C") for i in range(5)], *[o for x, h, k in ((-1.45, 1.1, "#C9705A"), (-.35, 1.45, "#E0B565"), (.75, 1.2, "#6F9CB5"), (1.75, 1.5, "#B9C28A")) for o in (bloco([1.0, h, .8], [x, .02 + h / 2, -.9], k), bloco([.26, .5, .04], [x - .2, .27, -.48], "#4A3426"), bloco([.24, .24, .04], [x + .22, h * .68, -.48], "#FFD27A", glow=1.2))], modelo("lp.tree_pine", [-2.0, .02, -.1], 1.5)]
RB = bx(4.8, 4.0, "#2A2620")
def puxa(a, b, x0, x1, cueca=False, poses=(("andando"),)):
    ch = ((a, 0, 0, 0), (b, x1 - x0, 0, 0)); h = host("padrao", [x0, .05, 1.1], (0, "andando"), scale=.95, lit=.2); h["moves"] = [dict(atMs=t, position=[x0 + dx, .05, 1.1]) for t, dx, _, _ in ch]
    return [h, *anda(mala(x0 - .85, 1.15, .95, .05), *ch), *(anda(calcinha(x0 + .02, .62, 1.22, AMA, .42), *ch) if cueca else [])]
c.maq("mala", 17200, [.7, 1.1, 6.2], [-.3, 1.2, 5.2], [0, .85, 0], [*mala(0, 0, 1.4), luz([1.2, 1.6, 1.2], "#FFB35C", 4)], dict(radius=1.8, color=CHAO), dict(ambient=.45, beam=.25, focus=[0, .8, 0]), fov=38, blur=1.2)
c.maq("rua", 21000, [-.9, 1.8, 9.4], [.5, 1.7, 8.4], [0, 1.1, 0], [*RUA, *puxa(17200, 21300, -.35, 1.0)], RB, dict(NOITE, focus=[0, .8, 0]), fov=38, blur=1.0)
c.maq("junta", 27000, [.5, 1.5, 7.8], [-.3, 1.3, 6.9], [0, .95, 0], [*RUA, *puxa(21000, 27200, -.1, .35, True)], RB, dict(NOITE, focus=[0, .8, 0], ambient=1.4), fov=38, blur=1.0)
def cena(p): return [*RUA, host("padrao", [.45, .05, 1.1], *p, scale=.95, lit=.2), *mala(-.4, 1.15, .95, .05), *calcinha(.47, .62, 1.22, AMA, .42)]
c.maq("policia", 29950, [-1.2, 1.7, 9.0], [.3, 1.5, 7.8], [0, 1.0, 0], [*cena([(0, "em_panico")]), dict(modelo("lp.police_car", [-2.6, .05, .1], .85, 1.57), moves=[dict(atMs=27000, position=[-2.9, .05, .15]), dict(atMs=28700, position=[-1.1, .05, .15])]), *giro(27100, 29950, -.9, 1.3, .6)], RB, dict(NOITE, focus=[0, .8, 0], level=lv((27000, .55))), fov=38, blur=1.0)
c.maq("plano", 32600, [.9, 1.7, 8.6], [-.4, 1.6, 7.6], [0, 1.15, 0], [*cena([(0, "pulando")]), placa("BOA VIAGEM!", [0, 2.35, -.35], 2.3, .6, 90, VERDE, glow=.8)], RB, dict(NOITE, focus=[0, .9, 0], ambient=1.6), fov=38, blur=1.0)
def comoda(abre):
    m = "#7A5236"; o = [bloco([2.7, 2.6, .9], [0, 1.35, -.3], m), bloco([2.85, .1, 1.05], [0, 2.7, -.3], "#8F6343")]
    o += [i for y in (2.3, 1.7, 1.1) for i in (bloco([2.45, .5, .06], [0, y, .17], "#93684A"), bola(.055, [0, y, .24], "#E2C27A"))]
    g = [bloco([2.45, .5, .06], [0, .44, .17], "#A77853"), bola(.055, [0, .44, .24], "#E2C27A"), bloco([2.35, .06, .8], [0, .24, -.2], "#5D3E29"), bloco([.05, .34, .8], [-1.15, .4, -.2], "#6B4830"), bloco([.05, .34, .8], [1.15, .4, -.2], "#6B4830"), *[q for i, k in enumerate(CORES) for q in calcinha(-.88 + i * .44, .98, -.05, k, .42)]]
    return o + anda(g, (abre, 0, 0, 0), (abre + 1000, 0, 0, .9))
c.maq("gaveta", 36150, [1.2, 3.4, 9.6], [-.2, 3.0, 7.8], [0, 1.4, 0], comoda(33300), dict(radius=2.4, color=CHAO), dict(ambient=.5, beam=.2, focus=[0, 1.2, 0]), u=[0, .75, .2], fov=38, blur=1.0)
c.foto("todos", 38750, "ab_ondas", (.58, .5, 1.02), (.6, .5, 1.15))
c.foto("branco", 41350, "ab_flores", (.7, .5, 1.02), (.75, .5, 1.2))
c.foto("fim", 44700, "guia", (.42, .45, 1.02), (.42, .47, 1.12))
c.tx = [topo(0, 3900, "Calcinha de ano-novo", size=48), topo(4100, 6600, "Dinheiro ou paixão?", size=48), topo(7000, 9200, "Só o Brasil faz isso?", size=50), topo(9500, 12400, "Amarela também", eyebrow="Chile, roupa de baixo", size=56), topo(12750, 14550, "Vermelha", eyebrow="Itália, roupa de baixo", size=62), topo(14850, 17000, "E quem quer viajar?", size=50), topo(17500, 20850, "Sair com uma mala", eyebrow="Chile, noite de ano-novo", size=52), topo(21800, 26850, "Você, de cueca amarela", eyebrow="Agora junte tudo", size=46), topo(27250, 29800, "Na sua rua", size=58, color="primary"), topo(30100, 32450, "No Chile", size=58, color="accent"),
        topo(33000, 36000, "A cor que ninguém vê", size=50), topo(36300, 38600, "A cor que todos veem", size=48), topo(38900, 41200, "Por que branco?", eyebrow="No Brasil", size=58), topo(41500, 44700, "Veio dos terreiros", eyebrow="Vídeo completo · 30 de dezembro", size=56)]
c.so = [S("impacto", 0), S("toque", 2200), S("impacto", 5450, volume=.8), S("impacto", 6900, volume=.6), S("clique", 10300), S("impacto", 12700, volume=.6), S("toque", 15800), S("passagem", 17100), S("vento", 17300, durationMs=3500, volume=.5), S("impacto", 24600, volume=.7), S("motor", 27000, durationMs=1700, volume=.7), S("impacto", 28700), S("toque", 31100), S("clique", 33300), S("vento", 36200, durationMs=2400, volume=.6), S("impacto", 40250), S("passagem", 41300)]
c.salva()

# ================================================================== no dia: o jornal que teve medo de fogo na praia
c = Short(LONGO + "-velas", "O jornal que teve medo de fogo na praia", longo=LONGO, arco="fim_primeiro", emphasis=[("incêndio", "primary"), ("Velas", "accent"), ("branco", "accent"), ("Tancredo", "accent"), ("esconder", "primary"), ("tambores", "accent"), ("fogo", "primary")])
MAR = [*praia(2.8), onda(-.6), onda(-1.0, .2), onda(-1.5, -.2)]
VG = [*vela(0, .75, 1.15, .08, 3.2), luz([0, 1.75, 1.1], "#FFB35C", 6, 4)]
def perigo(p, v=None): return [*MAR, *VG, placa("INCÊNDIO?", [0, 2.2, .2], 2.4, .62, 100, VERM, glow=.8, **({"untilMs": v} if v else {})), host("jornalista", [-.82, .08, 1.25], *p, scale=.72, lit=.2)]
NG = dict(NOITE, level=lv((0, .8)), focus=[0, .6, .6], ambient=.9)
c.maq("gancho", 5150, [-.9, 1.8, 9.8], [.4, 1.6, 8.2], [0, 1.45, 0], perigo([(0, "em_panico")]), AREIA, NG, fov=38, blur=.9, reconstruction=True)
c.maq("areia", 8150, [1.0, 2.9, 9.2], [-.6, 2.7, 10.0], [0, .7, 0], perigo([(0, "apontando")]), AREIA, NG, fov=38, blur=.9, reconstruction=True)
VS = [(x, z, 9500 + i * 130) for i, (x, z) in enumerate([(-.3, 1.5), (.55, 1.2), (-1.1, 1.0), (1.25, 1.6), (.1, .7), (-.7, .4), (.95, .5), (-1.5, 1.7), (1.7, .9), (.4, 1.95)])]
c.maq("velas", 10900, [-.6, 1.0, 5.6], [.5, 1.3, 6.4], [0, .55, .4], [*MAR, *[i for x, z, t in VS for i in ate(vela(x, z, .4, .08, 1.7), 8000 if t == 9500 else t)], *[luz([x, .8, 1.2], "#FFB35C", 3, 2.4, fromMs=9600 + j * 400) for j, x in enumerate((0, -1.1, 1.2))]], AREIA, dict(NG, level=lv((8000, .5))), fov=38, blur=1.2, reconstruction=True)
COPA = [-43.18, -22.975]
c.globo("copa", 14500, gc((10700, -45, -20, .9, .05), (14700, -43.19, -22.95, .5, .25)), (-50, -20), clouds=lv((0, .1)), exposure=.75, countries=["Brazil"], pins=[dict(at=COPA, text="Copacabana", atMs=11500, size=34, side="left")])
c.foto("tambor", 16250, "ab_tambores", (.3, .55, 1.02), (.25, .55, 1.15))
c.foto("flores", 17850, "ab_cestos", (.52, .45, 1.02), (.55, .45, 1.15))
if (ROOT / f"episodes/{LONGO}/imagens/tata.jpg").exists(): c.pag("tata", 21700, "tata", [-.25, -.35, 3.1], [.08, .3, 2.3], [0, 0, 0], [0, .38, 0])
else: c.maq("tata", 21700, [-.6, 1.6, 7.4], [.4, 1.5, 6.4], [0, 1.0, 0], [bloco([3.0, .3, 1.6], [0, .17, 0], "#5D3E29"), *pessoa(0, .1, BR, 0, 2.1, y=.32, turb=True), *[dict(o, position=[o["position"][0], o["position"][1] + .3, o["position"][2]]) for o in (*tambor(-.95, .2, .9), *tambor(.95, .2, .9, "#A5622F"))], luz([0, 2.2, 1.6], "#FFB35C", 6, 5)], dict(radius=2.4, color=CHAO), dict(QUENTE, beam=.25, focus=[0, 1.1, 0]), fov=38, blur=1.0, reconstruction=True)
CASAS = [(-1.15, -.6), (.0, -1.0), (1.15, -.6)]
c.maq("samba", 26300, [-.8, 2.4, 9.8], [.5, 2.2, 8.8], [0, 1.4, 0], [bloco([1.9, .7, .9], [0, .37, .9], "#5D3E29"), modelo("furn.radio", [0, .72, .9], .85), *[modelo("lp.coin", [0, 1.6, .9], .32, fromMs=22300 + i * 190, moves=[dict(atMs=22300 + i * 190, position=[0, 1.5, .8]), dict(atMs=22900 + i * 190, position=[(i % 3 - 1) * .7, 2.35, .4]), dict(atMs=23600 + i * 190, position=[(i % 3 - 1) * 1.15, 1.65, -.75])]) for i in range(9)], *[o for x, z in CASAS for o in (bloco([.95, 1.5, .8], [x, .77, z], "#E9E2D3"), cil(.02, .45, .75, [x, 1.75, z], "#A34A32"))], placa("UMBANDA", [0, 2.75, -.5], 2.8, .5, 80, VERDE, glow=.8, fromMs=24230), luz([0, 1.6, 2], "#FFB35C", 4)], dict(radius=2.4, color=CHAO), dict(QUENTE, beam=.18), fov=38, blur=1.0, reconstruction=True)
c.maq("esconde", 30000, [1.0, 1.9, 9.0], [-.5, 1.7, 7.8], [0, .95, 0], [*[o for o in (bloco([1.5, 1.2, 1.1], [.75, .62, -.7], "#8B857A"), cil(.02, .7, 1.15, [.75, 1.55, -.7], "#6E4436"), bloco([.35, .6, .04], [.75, .32, -.13], "#FFB765", glow=.9))], modelo("lp.tree_dark", [1.75, .02, .1], 1.7), modelo("lp.tree_dark", [-.4, .02, -1.2], 2.1), *pessoa(1.0, .45, BR, 0, 1.25, turb=True), dict(modelo("lp.police_car", [-1.9, .02, 1.0], .68, 1.57), moves=[dict(atMs=26000, position=[-1.9, .02, 1.0]), dict(atMs=27400, position=[-.62, .02, 1.0])]), *giro(26300, 30000, -.6, 1.3, 1.4)], bx(4.8, 4.2, "#2A2620"), dict(NOITE, level=lv((26000, .6)), focus=[.2, .5, 0]), fov=38, blur=1.0, reconstruction=True)
RITO = [*praia(3.6), onda(-1.3), onda(-1.75, .2), *[i for j in range(7) for i in vela(-1.8 + j * .6, 2.15 if j % 2 else 1.9, .3, .08, 1.3)], *[luz([x, .9, 2.3], "#FFB35C", 1.6, 2.2) for x in (-1.2, 0, 1.2)], *[i for j in range(6) for i in flor(-1.6 + j * .64, -1.0, BR if j % 2 else "#F0C9D4")]]
c.maq("rito", 31500, [-.9, 2.6, 10.8], [.5, 2.2, 9.4], [0, .8, 0], [*RITO, *povo(4, 7, .55, -.5, .6, e=1.15)], AREIA, dict(NG, level=lv((30000, .9))), fov=38, blur=1.0, reconstruction=True)
c.foto("gira", 32800, "ab_gira", (.5, .5, 1.02), (.5, .5, 1.12))
c.foto("bonito", 35000, "ab_flores", (.7, .5, 1.02), (.75, .5, 1.15))
MIX = ["#C2473B", "#3F6FA8", "#D9A441", "#4E8A5A", "#8A5AA0"]
c.maq("volta", 37550, [.9, 3.8, 12.2], [-.4, 3.3, 11.2], [0, .8, 0], [*praia(3.6), onda(-1.3), onda(-1.75, .2), *ate(povo(7, 11, .4, -.8, .48, MIX, 1.05), None, 36030), *ate(povo(7, 11, .4, -.8, .48, e=1.05), 36030)], AREIA, dict(NOITE, level=lv((35000, .7), (35900, .7), (36030, 1.5), (37000, 1.0)), focus=[0, .4, .6]), fov=38, blur=1.0, reconstruction=True)
def fogo(x, y, t, cor, r=.62):
    return [bola(.045 if f == 1 else .03, [x, y, -.6], cor if f == 1 else "#FFF1CF", glow=3, fromMs=t, untilMs=t + 1500, moves=[dict(atMs=t, position=[x, y, -.6]), dict(atMs=t + 550, position=[x + r * f * math.cos(a), y + r * f * math.sin(a), -.6]), dict(atMs=t + 1500, position=[x + r * f * 1.15 * math.cos(a), y - .22 + r * f * 1.15 * math.sin(a), -.6])])
            for f, n in ((1, 16), (.55, 9)) for i in range(n) for a in [math.tau * i / n]] + [luz([x, y, .4], cor, 7, 4, fromMs=t, untilMs=t + 700)]
HOTEL = [bloco([1.15, 3.0, .9], [0, 1.52, -.9], "#D9D4C8"), *[bloco([.16, .15, .03], [-.39 + i * .26, .5 + j * .33, -.44], "#FFD27A", glow=1.0) for i in range(4) for j in range(8)], placa("HOTEL", [0, 3.2, -.6], 1.15, .4, 90, "#0D1117", glow=.9), bloco([.7, 1.3, .7], [-1.35, .67, -1.0], "#8E97A3"), bloco([.7, 1.7, .7], [1.35, .87, -1.0], "#A79C8C")]
c.maq("hotel", 43450, [-.8, 2.1, 12.2], [.5, 2.4, 11.0], [0, 2.35, 0], [*HOTEL, bloco([4.4, .06, 2.4], [0, .05, 1.1], "#C9AE7C"), *povo(3, 8, .5, .7, .5, e=1.0), *[i for t, x, y, k in ((41000, -1.25, 3.5, "#FFC560"), (41600, 1.25, 3.3, "#FF5A50"), (42100, -1.3, 2.8, "#6FB4FF"), (42600, 1.2, 3.6, "#F08DB0")) for i in fogo(x, y, t, k)]], bx(4.8, 5.0, "#2A2620"), dict(NOITE, level=lv((37550, .7)), focus=[0, 1, 0]), fov=39, blur=.8, reconstruction=True)
def caixa(x, j): return [bloco([.85, .8, .7], [x, .45 + j * .84, -.7], "#14181F"), bola(.22, [x, .45 + j * .84, -.46], "#39424E")]
c.maq("palco", 48250, [.8, 2.0, 10.0], [-.5, 1.9, 9.0], [0, 1.35, 0], [bloco([2.0, .5, 1.3], [0, .27, -.8], "#333B47"), bloco([2.0, 1.5, .1], [0, 1.9, -1.4], "#2B4A9B", glow=.8), placa("SHOW", [0, 1.75, -1.3], 1.5, .7, 130, "#2B4A9B", glow=1.0), *caixa(-1.5, 0), *caixa(1.5, 0), *[o for h in (1, 2, 3) for x in (-1.5, 1.5) for o in ate(caixa(x, h), 43850 + h * 380)], *anda([*tambor(-.6, 1.2, 1.0), *tambor(0, 1.4, .8, "#A5622F"), *tambor(.6, 1.2, 1.0), *pessoa(-.3, .75, BR, 0, 1.6), *pessoa(.32, .75, BR, 1, 1.6)], (45750, 0, 0, 0), (48250, -3.4, 0, .5)), luz([0, 2.4, 1], "#6FB4FF", 6, 5)], bx(4.6, 4.4), dict(NOITE, level=lv((43300, 1.5)), ambient=1.3, focus=[0, .8, 0]), fov=39, blur=.9, reconstruction=True)
c.maq("volta52", 52150, [.7, 1.6, 9.6], [-.3, 1.5, 8.4], [0, 1.3, 0], perigo([(0, "apontando")]), AREIA, NG, fov=38, blur=.9, reconstruction=True)
c.foto("ceu", 54950, "ab_fogos", (.4, .2, 1.3), (.44, .25, 1.15))
c.maq("aplaude", 57000, [-.4, 2.0, 10.0], [.5, 2.0, 10.8], [0, 2.0, 0], [*MAR, *VG, host("jornalista", [-1.05, .08, 1.25], (0, "pulando"), scale=.72, lit=.25), *[i for t, x, y, k in ((54500, -.9, 2.9, "#FF5A50"), (54900, .9, 3.1, "#6FB4FF"), (55400, -.1, 2.7, "#FFC560"), (55900, -1.0, 3.1, "#F08DB0")) for i in fogo(x, y, t, k)]], AREIA, dict(NG, ambient=1.1), fov=39, blur=.8, reconstruction=True)
c.tx = [topo(100, 5000, "1952", eyebrow="Um jornal alega", size=92), topo(5250, 8000, "Na areia. Ao lado do mar.", size=44), topo(9450, 10750, "Velas", size=72, color="accent"), topo(11100, 14350, "31 de dezembro", eyebrow="Rio, anos 1950", size=56), topo(14650, 17700, "Tambor, flores e branco", eyebrow="Ritual da umbanda", size=46), topo(18600, 21550, "Tata Tancredo", eyebrow="Sacerdote e sambista", size=58), topo(22000, 24100, "Dinheiro de um samba", size=50), topo(24230, 26200, "Uma confederação", size=50),
        topo(26450, 29900, "Tempo de perseguição", size=50), topo(30300, 32650, "À vista de todos", size=56, color="accent"), topo(33000, 34850, "Quem passava gostava", size=48), topo(35300, 37400, "E voltava de branco", size=50), topo(37950, 43300, "1987", eyebrow="Um hotel solta fogos", size=92), topo(43600, 45400, "O show cresceu", size=54), topo(45750, 48100, "Tambores sem espaço", size=50, color="primary"), topo(48400, 52000, "1952", eyebrow="O perigo, para o jornal", size=92), topo(52250, 54800, "Hoje", size=72, color="accent"), topo(55050, 57000, "Por que branco?", eyebrow="Vídeo completo no canal", size=56)]
c.so = [S("impacto", 0), S("vento", 200, durationMs=7500, volume=.7), S("impacto", 3250, volume=.8), *[S("clique", t, volume=.5) for _, _, t in VS[::2]], S("impacto", 9550, volume=.7), S("passagem", 10900), S("impacto", 14650, volume=.6), S("impacto", 15600, volume=.6), S("toque", 18700), *[S("clique", 23600 + i * 190, volume=.5) for i in range(7)], S("carimbo", 24230), S("motor", 26500, durationMs=2000, volume=.6), S("impacto", 30250), S("vento", 30300, durationMs=2700, volume=.6), S("impacto", 36030), S("passagem", 37550), *[S("impacto", t, volume=.8) for t in (41000, 41600, 42100, 42600)], *[S("clique", 43850 + h * 380) for h in (1, 2, 3)], S("passagem", 45750, durationMs=1500), S("impacto", 48300), S("impacto", 52250), S("impacto", 53860, volume=.8), *[S("impacto", t, volume=.6) for t in (54900, 55400, 55900)]]
c.salva()
