#!/usr/bin/env python3
"""Fundos das capas (identidade falsa, Hitler e cílio reais) e thumbnail.json. Rode da raiz do repositório."""
src = open("episodes/pompeia/capas.py").read().split("# a: o balcão")[0].split("balc = viv(")[0].replace('S = "pompeia"', 'S = "operacao-mincemeat"'); exec(src)
from PIL import ImageOps
import numpy as np, cv2
def tinta(i, a, m, b): return ImageOps.colorize(ImageOps.autocontrast(i.convert("L"), cutoff=1), a, b, mid=m)
# a: a identidade falsa real, enorme
card = Image.open(D + "major.jpg").convert("L"); card = card.crop((int(card.width * .5), int(card.height * .02), card.width, int(card.height * .8)))
card = ImageOps.colorize(ImageOps.autocontrast(card, cutoff=1), "#14202E", "#FFE9B8", mid="#B08A5A").convert("RGBA")
f = raios(grad((210, 40, 30), (120, 10, 20)), (255, 150, 40), 1300, 9, .75)
cola(f, card, 1430, 560, 900, contorno=14, brilho=(255, 200, 90), giro=-5).save(D + "capa_major.jpg", quality=93)
# b: Hitler recortado, colorido
i = Image.open(D + "doenitz.jpg").convert("RGB").crop((60, 0, 600, 700)); a = cv2.cvtColor(np.array(i), cv2.COLOR_RGB2BGR); m = np.full(a.shape[:2], cv2.GC_PR_BGD, np.uint8)
m[:, 480:] = cv2.GC_BGD; m[0:320, 330:] = cv2.GC_BGD; m[0:270, :48] = cv2.GC_BGD; m[200:300, :70] = cv2.GC_BGD
cv2.ellipse(m, (165, 150), (115, 135), 0, 0, 360, cv2.GC_PR_FGD, -1); cv2.ellipse(m, (175, 170), (85, 105), 0, 0, 360, cv2.GC_FGD, -1); cv2.fillPoly(m, [np.array([[60, 300], [190, 320], [290, 480], [300, 699], [0, 699], [0, 400]])], cv2.GC_FGD)
cv2.grabCut(a, m, None, np.zeros((1, 65)), np.zeros((1, 65)), 6, cv2.GC_INIT_WITH_MASK)
al = Image.fromarray(np.where((m == 1) | (m == 3), 255, 0).astype("uint8")).filter(ImageFilter.MedianFilter(7)).filter(ImageFilter.GaussianBlur(1.2))
h = tinta(i, "#1A1410", "#8A6E50", "#FFE6CC").convert("RGBA"); h.putalpha(al); h = ImageOps.mirror(h)
f = raios(grad((20, 120, 170), (10, 50, 100)), (90, 220, 255), 1300, 9, .8)
h = h.crop((0, 0, h.width - 12, h.height)); cola(f, h, W - 440, 620, 1060, contorno=12, brilho=(255, 230, 130)).save(D + "capa_hitler.jpg", quality=93)
# c: o cílio de perto
viv(enche("cilio", .42, .5, 1.05), 1.7, 1.15, 1.15).save(D + "capa_cilio.jpg", quality=93)
im = lambda f: dict(kind="image", src=f"{D}{f}.jpg")
def L(size, off, host=None, anchor="left", mw=.6): return {"16x9": dict(anchor=anchor, size=size, maxWidth=mw, badge=False, textStyle="flat", vignette=.1, textOffset=off, **({"host": host} if host else {}))}
H = lambda x, e="chocado", h=.5: dict(display="expression", outline="surface", variant="jornalista", expression=e, at=[x, .99], height=h, rotate=-4)
v = [dict(id="a", note="gatilho: mistério; arquétipo: prova real (a identidade falsa) e rosto", background=im("capa_major"), lines=[dict(text="NUNCA"), dict(text="EXISTIU", color="accent")], tag=dict(text="ENGANOU HITLER", scale=.72), layouts=L(178, [0, -.06])),
     dict(id="b", note="gatilho: absurdo; arquétipo: vilão enganado", background=im("capa_hitler"), lines=[dict(text="HITLER"), dict(text="ACREDITOU", color="accent")], tag=dict(text="NUM MORTO", scale=.8), layouts=L(170, [0, -.06])),
     dict(id="c", note="gatilho: detalhe impossível; arquétipo: objeto minúsculo gigante e reação", background=im("capa_cilio"), lines=[dict(text="ESTE"), dict(text="CÍLIO", color="accent")], tag=dict(text="ENGANOU HITLER", scale=.72), layouts=L(200, [0, -.08], H(.85)))]
json.dump(dict(slug=S, subject="hitler", videoTitle="O morto que enganou Hitler", promise="Quem era, de verdade, o homem dentro do uniforme.", storyboard=f"episodes/{S}-c01/storyboard.json", chosen="a", variants=v), open(f"episodes/{S}/thumbnail.json", "w"), ensure_ascii=False, indent=2)
