#!/usr/bin/env python3
"""Fundos das capas: quadros parados feitos com as peças do vídeo (kit.py).
  python3 episodes/tunel-banco-central/build_capas.py
  npx tsx scripts/qa_contact_sheet.ts tunel-banco-central-capas-16x9 --at 500,1500,2500
  npx tsx scripts/qa_contact_sheet.ts tunel-banco-central-capas-9x16 --at 500,1500
Copie os quadros (out/qa/<slug>/frames) para imagens/capa_a|b|c|previa|bones.jpg."""
import sys
from pathlib import Path
sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parents[2] / "scripts")]
from kit import *
CLARO = dict(DIA, ambient=1.0, background="#1B2A4A", focus=[0, 1.2, 0])
def cena(i, p, t, o, base, mood, fov):
    return dict(id=f"capa{i}", sceneType="maquette", startMs=i * 1000, endMs=(i + 1) * 1000, fov=fov, blur=0, base=base, mood=mood, objects=o,
                camera=[dict(atMs=0, position=p, target=t), dict(atMs=9000, position=[p[0] + .01, p[1], p[2]], target=t)])
def grava(slug, cenas, **x):
    d = ROOT / f"episodes/{slug}"; d.mkdir(exist_ok=True); a = f"episodes/{EP}-c01/audio/"
    (d / "storyboard.json").write_text(json.dumps(dict(slug=slug, title="Fundos das capas", formato="documental", badge="HISTORIA", arco="investigacao", durationMs=len(cenas) * 1000, audio=dict(narration=a + "narration.mp3", captions=a + "captions.json"), scenes=cenas, texts=[], sounds=[], **x), ensure_ascii=False, indent=1) + "\n")
cx = [bloco([4.6, 2.0, .5], [.4, .9, -.55], "#B8823F"), bloco([4.6, .16, 1.6], [.4, 1.98, -.05], "#3A424D"), bloco([3.0, .62, .46], [.1, .95, -.24], "#160E08"), *[bloco([.08, .72, .52], [-1.3 + i * .56, .95, -.2], "#E0AE66") for i in range(6)], bloco([3.0, .07, .52], [.1, 1.28, -.2], "#E0AE66"), *[bola(.06, [-1.02 + i * .56, 1.16, .05], "#FFD58A", glow=4) for i in range(5)], *[lz(0, x, 1.0, .5, 3, 1.4) for x in (-1, .2, 1.3)],
      bloco([.5, 1.0, .46], [-1.35, 1.45, -.24], "#160E08"), bloco([1.75, 1.2, .8], [1.95, .95, .0], "#A9B1BA"), bloco([1.5, .95, .1], [1.95, .95, .38], "#FFE2A8", glow=1), *pilha(1.95, .62, 3, 6, 1, .52, e=1.1)]
LJ = [dict(i, position=[i["position"][0] * .8 - 1.0, i["position"][1] * .8 + 2.05, i["position"][2] * .8 - .1], size=[v * .8 for v in i["size"]]) for i in loja(0, 0, "")]
a = cena(0, [-1.3, 2.1, 9.7], [-1.6, 2.0, 0], [*cx, *LJ, placa("GRAMA SINTÉTICA", [-1.0, 3.72, .5], 2.5, .52, 60, "#2E9E3F", "#FFFFFF", glow=.45)], bx(5.4, 2.4), CLARO, 30)
b = cena(1, [.6, 3.4, 6.6], [.2, .55, .3], [*[i for i in sala() if i], *buraco(1.3, .9, .85, .12, 4), gente("lp.mini_male_c", 2.9, .2, 1.5, -.5), *bone(2.9, 1.6, .25, 1.3), *[nota(.2 + i * .37, 1.9 - (i % 3) * .3, i, .14) for i in range(7)]], bx(7.6, 4.6), CLARO, 34)
c = cena(2, [.4, 2.0, 6.6], [.2, .75, 0], [bloco([7.4, .8, 3.6], [0, .42, -.4], "#7A5530"), bloco([7.4, .1, 3.6], [0, .86, -.4], "#4F8F3A"), bloco([2.4, .82, 1.3], [1.3, .45, .8], "#2A1A0E"), *sobe(mala(1.3, .18, 1.35, 1.7), 0), *pilha(1.3, 1.62, 3, 2, 1, 1.28, e=.9), bola(.36, [2.75, 1.25, .9], "#F4F1EA"), *[bola(.12, [2.75 + x, 1.25 + y, .9 + .29], "#14171B") for x, y in ((0, 0), (.2, .16), (-.2, .14), (.05, -.24))], lz(0, 1.3, 2.4, 2.6, 5, 5)], bx(7.6, 4), CLARO, 34)
grava(f"{EP}-capas-16x9", [a, b, c])
M = dict(shape="box", size=[4.8, 4.2], color="#2A313B")
v1 = cena(0, [0, 1.15, 4.4], [0, 1.72, 0], [*tunel(False, 1.7, 1.9), gente("lp.soldier", 0, 1.2, 1.55, 0, .08), bola(.09, [0, 1.25, 1.55], "#FFFFFF", glow=4), lz(0, 0, 1.25, 2.6, 6, 4, "#EAF2FF"), lz(0, 0, 1.3, -2.5, 5, 5, "#FFB35C")], bx(3, 14.6), dict(CLARO, ambient=.5), 44)
RG = [bloco([3.2, 2.3, .06], [0, 1.4, 0], "#E6F0E4"), bloco([3.2, .42, .08], [0, 2.36, 0], "#2E9E3F"), placa("IDENTIDADE", [0, 2.19, .07], 2.2, .34, 60, "#2E9E3F", "#FFFFFF", glow=.4, border=False), bloco([1.2, 1.5, .07], [-.85, 1.32, .01], "#8FB9D8"), gente("lp.mini_male_c", -.85, .12, 1.45, 0, .6), *bone(-.85, 2.02, .16, 1.35),
      placa("NASCIMENTO", [.72, 1.87, .06], 1.4, .26, 46, "#E6F0E4", "#39424E", glow=.3, border=False), placa("05/08", [.75, 1.15, .08], 1.55, .66, 130, "#E02E24", "#FFFFFF", glow=.5, border=False)]
v2 = cena(1, [0, 1.9, 9.2], [0, 1.7, 0], RG, dict(radius=2.2, color="#242A33"), CLARO, 38)
grava(f"{EP}-capas-9x16", [v1, v2], format="vertical")
