#!/usr/bin/env python3
"""Fundos das capas: quadros parados com as peças do vídeo (kit.py).
  python3 episodes/ano-sem-verao/build_capas.py
  npx tsx scripts/qa_contact_sheet.ts ano-sem-verao-capas-16x9 --at 500,1500,2500
  npx tsx scripts/qa_contact_sheet.ts ano-sem-verao-capas-9x16 --at 500,1500
Copie os quadros (out/qa/<slug>/frames) para imagens/capa_a|b|c|previa|sol.jpg."""
from kit import *
CLARO = dict(DIA, ambient=1.0, background="#1B2A4A", focus=[0, 1.2, 0])
def cena(i, p, t, o, base, mood, fov):
    return dict(id=f"capa{i}", sceneType="maquette", startMs=i * 1000, endMs=(i + 1) * 1000, fov=fov, blur=0, base=base, mood=mood, objects=o,
                camera=[dict(atMs=0, position=p, target=t), dict(atMs=9000, position=[p[0] + .01, p[1], p[2]], target=t)])
def grava(slug, cenas, **x):
    d = ROOT / f"episodes/{slug}"; d.mkdir(exist_ok=True); a = f"episodes/{EP}-c01/audio/"
    (d / "storyboard.json").write_text(json.dumps(dict(slug=slug, title="Fundos das capas", formato="documental", badge="HISTORIA", arco="investigacao", durationMs=len(cenas) * 1000, audio=dict(narration=a + "narration.mp3", captions=a + "captions.json"), scenes=cenas, texts=[], sounds=[], **x), ensure_ascii=False, indent=1) + "\n")
def poe(o, dx, dy, dz): return [dict(i, position=[i["position"][0] + dx, i["position"][1] + dy, i["position"][2] + dz]) for i in o]
NEVE = lambda n, w, d, h, z=0: [bola(.035 + .03 * R(i, 5), [R(i, 37, -w / 2, w / 2), .2 + h * R(i, 17), z + R(i, 23, -d / 2, d / 2)], "#FFFFFF", glow=.8) for i in range(n)]
VULC = [*vulcao(0, 0, 1.0, topo=.42, h=2.3), *fogo(0, 0, 2.3, 1.5, .26), *fumaca(0, 0, 3.8, 1.9, 24, "#6B5A52"), *[bloco([.26, 1.5, .06], [q * .95, 1.35, .95 - abs(q) * .7], "#FF6A24", glow=2.2, tilt=[dict(atMs=0, value=q * .7)]) for q in (-.6, .05, .7)], lz(0, 0, 3.0, 2.2, 14, 8, "#FF7A2E")]
FRIO = dict(CLARO, key="#FFE9D0", rim="#8FB4FF", background="#1A2B52", ambient=1.15, focus=[0, 1.4, .5])
def FRANK(x, z, e):  # só na capa: cabeça grande, testa reta, parafusos e pontos, para reconhecer em miniatura
    V, K = "#8FC25F", "#15100C"; q = lambda t, p, c, **k: bloco([v * e for v in t], [x + p[0] * e, p[1] * e, z + p[2] * e], c, **k)
    return [q([1.0, 1.2, .5], [0, .95, 0], "#3B434E"), q([.24, 1.05, .3], [-.64, 1.0, .05], "#333A45"), q([.24, 1.05, .3], [.64, 1.0, .05], "#333A45"), q([.2, .22, .24], [-.64, .4, .08], V), q([.2, .22, .24], [.64, .4, .08], V), q([.36, .5, .36], [-.24, .22, 0], "#1F242B"), q([.36, .5, .36], [.24, .22, 0], "#1F242B"),
            q([.3, .2, .28], [0, 1.62, 0], V), q([.72, .8, .56], [0, 2.05, .05], V), q([.8, .2, .62], [0, 2.47, .04], K), q([.09, .3, .5], [-.38, 2.3, .02], K), q([.09, .3, .5], [.38, 2.3, .02], K), *[q([.12, .16, .05], [-.24 + i * .16, 2.36, .34], K) for i in range(4)],
            q([.62, .07, .06], [0, 2.2, .34], "#5E8A3C"), *[q([.17, .11, .03], [d, 2.1, .34], "#F4F1EA") for d in (-.17, .17)], *[q([.06, .08, .03], [d, 2.09, .36], K) for d in (-.17, .17)], q([.3, .04, .03], [0, 1.82, .34], K), q([.03, .26, .03], [.27, 1.9, .34], "#7A2A20"), *[q([.11, .025, .03], [.27, 1.82 + i * .08, .345], "#7A2A20") for i in range(3)], *[q([.16, .1, .1], [d, 1.72, .05], "#B9C2CC", glow=.3) for d in (-.42, .42)], q([.3, .3, .03], [.22, 1.15, .26], "#8A5A3A"), q([.22, .3, .03], [-.2, .72, .26], "#4A6A8B"), q([.7, .1, .5], [0, 2.6, .04], "#FFFFFF")]
a = cena(0, [.3, 1.9, 8.6], [-.1, 2.05, 0], [*poe(VULC, .2, 0, -1.6), *FRANK(1.95, 2.0, 1.3), *NEVE(70, 7, 3, 4.2, 1.6)], bx(9, 6, "#E9F0F8"), FRIO, 34)
def espiga(x, z, h, lado=1):  # pé de milho grande, com espiga amarela, folhas e neve em cima
    f = lambda y, q, l=.62: bloco([.09, l * .75, .03], [x + q * .17, y + .16, z - .02], "#3F9A34", tilt=[dict(atMs=0, value=-q * .75)])
    return [cil(.045, h, .06, [x, h / 2, z], "#4FA83A"), f(h * .3, 1), f(h * .42, -1), f(h * .62, 1, .55), f(h * .78, -1, .5), cil(.09, .5, .11, [x + lado * .15, h * .58, z + .1], "#FFC52E", glow=.8), cil(.12, .2, .06, [x + lado * .15, h * .58 - .24, z + .1], "#6DBB4A"), bola(.09, [x + lado * .15, h * .58 + .25, z + .1], "#FFFFFF"), bola(.1, [x, h, z], "#FFFFFF")]
b = cena(1, [1.2, 1.5, 5.4], [-.2, .85, 0], [bloco([9, .08, 5], [0, .05, 0], "#E9EEF4"), *milho(16, 5, .5, .55, h=.95, cor="#4FA83A", neve=0), *NEVE(90, 7, 4, 2.8), *[y for x, z, h, l in ((.55, 1.7, 1.5, 1), (1.2, 1.9, 1.6, 1), (1.85, 1.7, 1.5, 1), (-.2, 1.6, 1.0, 1)) for y in espiga(x, z, h, l)], lz(0, 0, 3, 2, 5, 6, "#FFFFFF")], bx(9.2, 5.2, "#E9F0F8"), dict(CLARO, background="#4A78B8"), 36)
gente_c = [y for i, x in enumerate((-2.6, -1.9, -.9, -.2, .7)) for y in poe(pessoa(0, 0, ["#7E3B32", "#C9B48A", "#3F5A6B", "#6B5A7E", "#8A7A4A"][i], i, 1.05), x, 0, 1.6 + .2 * (i % 2))]
c = cena(2, [0, 1.5, 7.2], [0, 1.7, 0], [*sol(1.5, 2.3, -.6, 1.55, "#FF4A2A", .9), *gente_c, *[bola(.45, [R(i, 37, -4, 4), .3 + .5 * R(i, 5), -1.6], "#5A2A22") for i in range(18)]], bx(9, 5, "#2B1512"), dict(FOGO, background="#4A1410", ambient=.7, level=lv((0, .8))), 36)
grava(f"{EP}-capas-16x9", [a, b, c])
v1 = cena(0, [0, 2.0, 11.4], [0, 3.3, 0], [*poe(VULC, 0, .1, -2.4), *soldados(3, -.95, 1.2, .95, "#C2362C"), *soldados(3, -.6, .3, .95, "#A8322B")], bx(5.4, 6, "#3C5A34"), dict(CLARO, key="#FFD9B0", background="#3A1A18", ambient=.9), 40)
v2 = cena(1, [0, 2.0, 10.4], [0, 3.0, 0], [*sol(0, 2.5, -.4, 1.5, "#FF4A2A", .9), *[y for i, x in enumerate((-1.1, -.35, .4, 1.15)) for y in poe([cil(.1, .5, .24, [0, .28, 0], ["#7E3B32", "#C9B48A", "#3F5A6B", "#6B5A7E"][i]), bola(.11, [0, .6, 0], PELE[i]), *[bloco([.06, .32, .06], [d, .62, .1], ["#7E3B32", "#C9B48A", "#3F5A6B", "#6B5A7E"][i]) for d in (-.11, .11)]], x, 0, 1.6)]], bx(4.6, 4.4, "#2B1512"), dict(FOGO, background="#4A1410", ambient=.8), 40)
grava(f"{EP}-capas-9x16", [v1, v2], format="vertical")
