#!/usr/bin/env python3
"""Monta os storyboards dos Shorts derivados do vídeo do dia 1º (python3 episodes/ano-novo-origem/build_shorts.py).
Mesmas imagens, maquetes e créditos do longo; enquadramento vertical 720×1280. Tempos = captions.json de cada Short."""
import json
from pathlib import Path

# peças do longo (ajudantes, cores, lugares), sem montar os capítulos
_fonte = Path(__file__).with_name("build_storyboards.py").read_text().split("\n# 1 -----")[0]
exec(compile(_fonte, "build_storyboards.py", "exec"))


class Short(Cap):
    def __init__(s, nome, titulo, emphasis, bgm):
        s.n, s.d, s.titulo, s.nome, s.emphasis, s.bgm = nome, 0, titulo, nome, emphasis, bgm
        s.sc, s.tx, s.so, s.usadas = [], [], [], {}
        s.p = f"episodes/{SLUG}-{nome}/"
    def img(s, f): s.usadas[f] = CRED[f]; return f"episodes/{SLUG}/imagens/{f}.jpg"
    def salva(s):
        for x in s.sc:
            for k in x.get("camera", []): k["atMs"] = max(0, k["atMs"])
        sb = dict(slug=f"{SLUG}-{s.nome}", title=s.titulo, formato="documental", format="vertical", longo=SLUG, badge="HISTORIA", arco="investigacao", durationMs=s.sc[-1]["endMs"],
                  audio=dict(narration=s.p + "audio/narration.mp3", captions=s.p + "audio/captions.json", ambience=s.p + "audio/ambiente.wav"),
                  bgm=s.bgm, burnedCaptions=True, emphasis=[dict(word=w, color=c) for w, c in s.emphasis], scenes=s.sc, texts=s.tx, sounds=s.so)
        (ROOT / s.p / "broll").mkdir(exist_ok=True)
        (ROOT / s.p / "broll/manifest.json").write_text(json.dumps({f"{f}.jpg": dict(c, file=f"episodes/{SLUG}/imagens/{f}.jpg") for f, c in s.usadas.items()}, ensure_ascii=False, indent=1) + "\n")
        novo, arq = json.dumps(sb, ensure_ascii=False, indent=1).replace(str(A0), "0") + "\n", ROOT / s.p / "storyboard.json"
        if not arq.exists() or arq.read_text() != novo: arq.write_text(novo)


def topo(a, b, t, **k): return T(a, b, t, position="top", **k)

# ================================================================== prévia: dezembro quer dizer dez
c = Short("previa", "Por que dezembro quer dizer DEZ?", [("dez", "accent"), ("doze", "primary"), ("março", "accent"), ("muro", "primary"), ("sessenta", "accent")], dict(id="bgm_quirky", volume=.13))
SEM = dict(shape="box", size=[4.4, 2.2], color=CHAO)
# a parede dos meses: 4 linhas × 3 colunas, nome em cima e o número contado de março embaixo
GX = lambda i: -1.08 + (i % 3) * 1.08
GY = lambda i: 3.86 - (i // 3) * 1.08
def parede(num=(), some=None, acesos=8):
    out = [bloco([3.45, 4.75, .1], [0, 2.4, -.25], "#1A2029")]
    for i, m in enumerate(MES):
        k = {"untilMs": some} if some and i < 2 else {}
        out += [bloco([1.0, 1.0, .3], [GX(i), GY(i), 0], VERM if some and i < 2 else OCRE if i >= acesos else AZ, **k), placa(m, [GX(i), GY(i) + .02, .17], .86, .4, 110, "#0D1117", glow=.45, border=False, **k)]
    for i, t in num: out.append(placa(str(i - 1), [GX(i), GY(i) - .44, .2], .52, .42, 110, VERM if i >= 8 else "#0D1117", glow=.6, border=False, **({"fromMs": t} if t else {})))
    return out
LUZP = dict(ambient=.55, focus=[0, 2.2, 0], angle=.6, beam=.12)
def meses(i, b, p, q, objs, u=None, t=(0, 1.8, 0), **k): c.maq(i, b, p, q, list(t), objs, SEM, LUZP, u=u, fov=40, blur=.6, **k)
DEZ = lambda: [bloco([2.9, .9, .5], [0, 1.75, 0], OCRE), placa("DEZEMBRO", [0, 1.52, .27], 2.7, .5, 110, "#0D1117", glow=.5), bloco([1.6, 1.2, .8], [0, .62, 0], "#333B47")]
HOOK = dict(radius=2.3, color=CHAO), dict(ambient=.5, focus=[0, 1.6, 0], angle=.6)

c.maq("gancho", 4050, [-.7, 1.9, 10.6], [.4, 1.9, 9.2], [0, 1.4, 0], [*DEZ(), placa("= 10", [-.75, 2.55, .1], 1.35, .8, 170, "#0D1117", glow=.7), placa("MÊS 12", [.8, 2.55, .1], 1.45, .8, 130, VERM, glow=.7), host("padrao", [.95, .02, 1.0], (0, "em_panico"), (1085, "apontando"), (3134, "em_panico"), scale=.62, lit=.2)], *HOOK, fov=38, blur=.8)
meses("inicio", 6350, [-1.2, 2.8, 13.0], [.5, 2.6, 12.2], [*parede(), placa("INÍCIO", [GX(0), GY(0) + .34, .3], 1.05, .4, 80, VERDE, glow=.7, moves=[dict(atMs=4000, position=[GX(0), GY(0) + .34, .3]), dict(atMs=5312, position=[GX(0), GY(0) + .34, .3]), dict(atMs=5700, position=[GX(2), GY(2) + .34, .3])])])
c.foto("marte", 8850, "marte", (.5, .3, 1.05), (.5, .27, 1.3), look="contraste")
CONTA = [(2, 9531), (3, 11015), (4, 12100), (5, 12350), (6, 12600), (7, 12850), (8, 13730), (9, 15478), (10, 17138), (11, 18867)]
meses("conta1", 13000, [1.0, 3.0, 13.4], [-.5, 2.8, 13.9], parede(CONTA), t=(0, 1.62, 0), u=[0, 1.6, 0])
meses("conta2", 20150, [-.7, 2.6, 14.0], [.8, 2.4, 13.4], parede([(i, 0) for i, t in CONTA if i < 8] + [x for x in CONTA if x[0] >= 8]), t=(0, 1.6, 0), u=[0, 1.55, 0])
meses("somem", 25000, [-.9, 3.0, 13.8], [.5, 2.8, 13.2], parede([(i, 0) for i, _ in CONTA], some=23600), t=(0, 1.6, 0), u=[0, 1.55, 0])
c.foto("inverno", 28000, "campo_holanda", (.15, .9, 1.3), (.35, .9, 1.5))
c.maq("limbo", 31650, [.9, 1.8, 8.4], [-.4, 1.7, 7.4], [0, .75, 0],
      [modelo("furn.loungeSofa", [-.1, .02, -.4], 1.05), host("padrao", [-.1, .34, .15], (0, "segurando"), (30322, "em_panico"), scale=.72, lit=.2), modelo("furn.tableCoffee", [.75, .02, .95], .4), modelo("lp.cake", [.7, .42, .95], .32), modelo("lp.tree_pine", [-1.35, .02, -.9], 2.2), placa("DIA ?", [.88, .02, -.8], .95, .55, 96, VERM, glow=.6, post=True), luz([-1.4, 1.3, .5], "#FFB35C", 4)],
      dict(radius=2.4, color="#33402E"), dict(ambient=.5, focus=[0, .8, 0]), fov=38, blur=1.0)
c.foto("guerra", 34150, "luta", (.35, .5, 1.1), (.6, .5, 1.3), look="sepia")
c.maq("muro", 36250, [-1.4, 4.6, 10.0], [.8, 4.2, 9.2], [0, .1, 0], [*ALDEIA(), *muralha(22, 1.85, 0, 0, falta=(13, 14, 15, 16)), luz([0, .9, .2], "#FFB35C", 4, 3)], dict(radius=2.5, color="#5A4A34"), dict(ambient=.5, key="#FFC98A", focus=[0, .4, 0], angle=.62), fov=38, blur=.8, reconstruction=True)
c.maq("fim", 38600, [.6, 2.2, 9.4], [-.6, 2.2, 10.4], [0, 1.85, 0], [*DEZ(), placa("= 10", [-.75, 2.55, .1], 1.35, .8, 170, "#0D1117", glow=.7), placa("MÊS 12", [.8, 2.55, .1], 1.45, .8, 130, VERM, glow=.7), host("padrao", [-1.2, .02, .8], (0, "apontando"), scale=.5, lit=.2)], *HOOK, fov=38, blur=.8)
c.tx = [topo(6500, 8750, "Março: mês 1", eyebrow="Marte, deus da guerra", size=60), topo(8950, 12900, "Contando de março", size=50), topo(19050, 20100, "Certinho", size=62, color="accent"), topo(20350, 23400, "E estes dois?", size=56), topo(23600, 24950, "Não existiam", size=56, color="primary"),
        topo(25200, 27850, "≈ 60 dias sem nome", eyebrow="Inverno", size=54), topo(30322, 31550, "Que dia é hoje?", size=54), topo(32000, 34050, "Uma guerra mudou isso", eyebrow="153 a.C.", size=46), topo(34400, 36150, "Por causa de um muro", eyebrow="Segeda, Espanha", size=48), topo(36300, 38600, "1º de janeiro", eyebrow="Vídeo completo", size=56)]
c.so = [S("impacto", 0, volume=.8), S("impacto", 3134), S("clique", 5700), S("passagem", 6250), *[S("clique", t, volume=.8) for _, t in CONTA], S("toque", 19101), S("impacto", 23600), S("vento", 25000, durationMs=3000, volume=.6), S("clique", 30322), S("passagem", 31600), S("impacto", 34746), S("toque", 37353)]
c.salva()

# ================================================================== depois do longo: a estrada para o ano passado
c = Short("ponte", "Dava para ir a cavalo até o ano passado", [("passado", "primary"), ("1244", "primary"), ("1245", "accent"), ("1246", "accent"), ("não", "accent"), ("catorze", "accent")], dict(id="bgm_quirky", volume=.13))
def estrada(ano, t0=None, extra=()):
    return [bloco([1.5, .03, 5.0], [-.2, .04, 0], "#7A6648"), *[bloco([.08, .01, .4], [-.2, .065, -2.0 + i * .8], "#CDBE9C") for i in range(6)], modelo("lp.tree_oak", [-1.75, .02, -1.2], 2.1), modelo("lp.tree_pine", [1.75, .02, -1.6], 2.4), modelo("lp.rock_small", [1.5, .02, .9], .3),
            cil(.06, 2.3, .07, [.75, 1.15, -.4], "#5A3E22"), placa("ANO PASSADO", [.1, 2.25, -.3], 2.5, .62, 90, VERDE, glow=.45), placa(ano, [.1, 1.5, -.3], 1.5, .66, 130, "#0D1117", glow=.7, **({"fromMs": t0} if t0 else {})), *extra]
RUA = dict(shape="box", size=[4.6, 5.2], color="#33402E"), dict(ambient=.45, beam=.2, focus=[0, 1.1, 0], angle=.6)
c.maq("gancho", 2730, [-1.3, 1.7, 9.6], [.3, 1.8, 7.6], [0, 1.05, 0], [*estrada("1244"), host("explorador", [0, .06, 0], (0, "andando"), (1900, "apontando"), scale=.8, lit=.18, moves=[dict(atMs=0, position=[-1.05, .06, 1.3]), dict(atMs=1900, position=[-.6, .06, .8])])], *RUA, fov=38, blur=1.0)
c.foto("cavalo", 4350, "cavaleiro", (.5, .5, 1.0), (.48, .4, 1.2))
c.globo("partida", 6500, gc((4000, 10, 44, 1.5, .1), (6800, 12.3, 45.2, .4, .35)), (30, 5), clouds=lv((0, .1)), exposure=1.15, countries=["Italy"], pins=[dict(at=VENEZA, text="Veneza", atMs=5600, size=32, side="left")])
c.foto("veneza", 10500, "veneza", (.45, .5, 1.05), (.55, .45, 1.25), look="vivo")
c.globo("trecho1", 12100, gc((10200, 12.2, 44.9, .32, .3), (12400, 11.5, 44.1, .26, .3)), (30, 5), clouds=lv((0, .05)), exposure=1.15, pins=[dict(at=VENEZA, text="Veneza", atMs=10300, size=26, side="left"), dict(at=FLOR, text="Florença", atMs=11600, size=32)], routes=[dict(points=[VENEZA, [11.6, 44.6], FLOR], startMs=10500, endMs=11700, color=AMB)])
c.foto("florenca", 15800, "florenca", (.5, .5, 1.05), (.68, .45, 1.25), look="vivo")
c.foto("florenca2", 18200, "florenca2", (.6, .5, 1.3), (.6, .4, 1.5), look="vivo")
c.maq("chegou", 20100, [.9, 1.7, 8.2], [-.5, 1.8, 7.2], [0, 1.05, 0], [*estrada("1244"), host("explorador", [-.7, .06, .9], (0, "em_panico"), scale=.7, lit=.18)], *RUA, fov=38, blur=1.0)
c.globo("trecho2", 21300, gc((19800, 11.2, 43.9, .24, .3), (21600, 10.8, 43.75, .2, .3)), (30, 5), clouds=lv((0, .05)), exposure=1.15, pins=[dict(at=FLOR, text="Florença", atMs=19900, size=26), dict(at=PISA, text="Pisa", atMs=20300, size=32, side="left")], routes=[dict(points=[FLOR, PISA], startMs=20200, endMs=21000, color=AMB)])
c.foto("pisa", 26850, "pisa", (.5, .55, 1.0), (.55, .3, 1.3), look="vivo")
c.globo("franca", 32250, gc((26500, 9, 44.2, .6, .2), (29400, 4.5, 47, .75, .2), (32500, 2.5, 48.3, .5, .25)), (30, 5), clouds=lv((0, .08)), exposure=1.15, countries=["France"], pins=[dict(at=PISA, text="Pisa", atMs=26600, untilMs=29200, size=26), dict(at=PARIS, text="França", atMs=28900, size=34)], routes=[dict(points=[PISA, [7.5, 44.3], [4.8, 45.8], PARIS], startMs=26900, endMs=29200, color=AMB)])
PAR = [("VENEZA", "1245"), ("FLORENÇA", "1244"), ("PISA", "1246"), ("FRANÇA", "1244")]
c.maq("paradas", 35250, [-1.0, 2.8, 11.0], [.6, 2.6, 10.0], [0, 1.75, 0], [cil(.07, 4.8, .08, [0, 2.4, -.2], "#5A3E22"), *[o for i, (n, a) in enumerate(PAR) for t in [32300 + i * 330] for o in (placa(n, [-.62, 3.95 - i * .92, 0], 1.5, .62, 74, VERDE, glow=.45, fromMs=t), placa(a, [.78, 3.95 - i * .92, .02], 1.2, .62, 120, VERM if a == "1244" else "#0D1117", glow=.7, fromMs=t))],
      host("explorador", [-1.05, .06, 1.1], (0, "em_panico"), scale=.54, lit=.18)], dict(radius=2.3, color="#33402E"), dict(ambient=.5, focus=[0, 2, 0], angle=.62, beam=.12), fov=40, blur=.6)
c.foto("inventada", 38850, "cal_junho", (.5, .3, 1.05), (.5, .45, 1.35), look="escuro")
c.globo("cada", 41150, gc((38800, 7.5, 45.6, .85, .15), (41200, 7.5, 46, .75, .2)), (30, 5), clouds=lv((0, .05)), exposure=1.15, pins=[dict(at=VENEZA, text="1º de março", atMs=38950, size=26, side="left"), dict(at=FLOR, text="25 de março", atMs=39300, size=26, side="left"), dict(at=PARIS, text="Páscoa", atMs=39650, size=30)])
c.foto("rei", 45500, "carlos", (.5, .3, 1.05), (.5, .25, 1.4))
c.maq("fecha", 48600, [.4, 2.0, 9.0], [-.8, 1.9, 9.8], [0, 1.5, 0], [*estrada("1244", extra=[placa("VAI FECHAR", [.3, .5, 1.3], 1.7, .5, 90, VERM, glow=.7, fromMs=47031), cil(.04, .5, .04, [-.3, .28, 1.25], "#5A3E22", fromMs=47031), cil(.04, .5, .04, [.9, .28, 1.25], "#5A3E22", fromMs=47031)]), host("explorador", [-1.02, .06, 1.6], (0, "parado"), (47031, "em_panico"), scale=.62, lit=.18)], *RUA, fov=38, blur=1.0)
ANO = lambda a, b, n, e, **k: topo(a, b, n, eyebrow=e, size=104, **k)
c.tx = [T(2850, 4250, "Cavaleiro de c. 1250", x=40, y=985, size=36), topo(4500, 6350, "Março de 1245", size=54), ANO(8085, 10350, "1245", "Ano em Veneza"), topo(13000, 15700, "Só vira dia 25", eyebrow="Florença", size=54), ANO(16230, 18100, "1244", "Ano em Florença", color="primary"), topo(21450, 24400, "Um ano a mais", eyebrow="Pisa", size=54), ANO(24843, 26750, "1246", "Ano em Pisa", color="accent"),
        topo(28359, 29850, "Vira na Páscoa", eyebrow="França", size=54), ANO(30050, 32150, "1244", "Ano na França", color="primary"), topo(35450, 36950, "Viagem inventada", size=50), topo(37150, 38750, "Regras de verdade", eyebrow="Calendário do século 13", size=50), topo(39000, 41000, "Cada lugar, um ano novo", size=44), topo(41400, 43400, "14 anos", eyebrow="Carlos IX, rei da França", size=80), topo(43600, 45400, "1º de janeiro", eyebrow="A ordem de 1564", size=56), topo(45700, 48600, "Por que janeiro?", eyebrow="Vídeo completo no canal", size=56)]
c.so = [S("impacto", 1641), S("passagem", 2700), S("passagem", 4300), S("impacto", 8085, volume=.7), S("passagem", 10450), S("impacto", 16230), S("impacto", 18261, volume=.6), S("passagem", 20100), S("impacto", 24843), S("passagem", 26900, durationMs=1900), S("impacto", 30050), *[S("clique", 32300 + i * 330) for i in range(4)], S("toque", 37275), S("impacto", 41816, volume=.8), S("carimbo", 47031)]
c.salva()
print("2 Shorts")
