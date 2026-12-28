#!/usr/bin/env python3
"""Fundos das capas (retrato falado do FBI, jato e notas reais) e thumbnail.json. Rode da raiz do repositório."""
import json, glob, random, re
import numpy as np, cv2
from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter
S = "db-cooper"
D, W, H = f"episodes/{S}/imagens/", 1920, 1080; src = open("episodes/pompeia/capas.py").read(); exec(src[src.index("def viv("):src.index("from PIL import ImageDraw as ID")])
def corta(nome, caixa, it=6):
    """recorte por GrabCut: caixa = x0,y0,x1,y1 em frações da foto"""
    i = Image.open(D + nome + ".jpg").convert("RGB"); w, h = i.size; i = i.crop((int(caixa[0] * w), int(caixa[1] * h), int(caixa[2] * w), int(caixa[3] * h)))
    if i.width < 900: i = i.resize((900, int(i.height * 900 / i.width)), Image.LANCZOS)
    return i
def rosto(nome, caixa, fundo):
    """retrato em fundo liso: tira o que se parece com o fundo e está ligado à borda"""
    i = corta(nome, caixa); a = np.array(i); m = np.zeros((a.shape[0] + 2, a.shape[1] + 2), np.uint8); b = cv2.GaussianBlur(a, (5, 5), 0)
    for x in list(range(2, a.shape[1] - 2, 9)):
        for y in (2,): cv2.floodFill(b.copy(), m, (x, y), 0, (fundo,) * 3, (fundo,) * 3, 4 | cv2.FLOODFILL_MASK_ONLY | cv2.FLOODFILL_FIXED_RANGE | (255 << 8))
    for y in range(2, int(a.shape[0] * .72), 9):
        for x in (2, a.shape[1] - 3): cv2.floodFill(b.copy(), m, (x, y), 0, (fundo,) * 3, (fundo,) * 3, 4 | cv2.FLOODFILL_MASK_ONLY | cv2.FLOODFILL_FIXED_RANGE | (255 << 8))
    k = 255 - m[1:-1, 1:-1]; k = cv2.morphologyEx(k, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8))
    n, l, st, _ = cv2.connectedComponentsWithStats(k); k = np.where(l == 1 + st[1:, 4].argmax(), 255, 0).astype(np.uint8); k = cv2.erode(k, np.ones((5, 5), np.uint8))
    for y in range(int(k.shape[0] * .8), k.shape[0]):  # a camisa branca se confunde com o fundo: fecha entre as lapelas
        q = np.flatnonzero(k[y]); k[y, q[0]:q[-1]] = 255 if len(q) else 0
    i.putalpha(Image.fromarray(cv2.GaussianBlur(k, (3, 3), 0))); return i.crop(i.getchannel("A").getbbox())
homem = viv(rosto("compb2", (.49, .02, .985, .99), 26), 1.5, 1.12, 1.12)
def jato_real():
    i = corta("aviao", (0, .25, 1, 1)); a = np.array(i); hsv = cv2.cvtColor(a, cv2.COLOR_RGB2HSV); m = np.full(a.shape[:2], cv2.GC_PR_BGD, np.uint8); h, w = m.shape
    m[int(.1 * h):int(.95 * h), int(.02 * w):int(.98 * w)] = cv2.GC_PR_FGD; m[:4] = m[-4:] = 0
    cv2.grabCut(cv2.cvtColor(a, cv2.COLOR_RGB2BGR), m, None, np.zeros((1, 65)), np.zeros((1, 65)), 6, cv2.GC_INIT_WITH_MASK); k = np.where((m == 1) | (m == 3), 255, 0).astype(np.uint8)
    n, l, st, _ = cv2.connectedComponentsWithStats(k); k = np.where(l == 1 + st[1:, 4].argmax(), 255, 0).astype(np.uint8); i.putalpha(Image.fromarray(k)); return viv(i.crop(i.getchannel("A").getbbox()), 1.35, 1.2, 1.1)
jato = jato_real()
def nota(w=300):
    """nota desenhada (verde), só para voar ao fundo"""
    n = Image.new("RGBA", (w, int(w * .43)), (214, 232, 196, 255)); d = ImageDraw.Draw(n); h = n.height
    d.rectangle((8, 8, w - 9, h - 9), outline=(38, 110, 62), width=6); d.ellipse((w * .37, h * .16, w * .63, h * .84), fill=(74, 146, 92), outline=(38, 110, 62), width=5)
    for x in (.08, .8): d.rectangle((w * x, h * .3, w * (x + .12), h * .7), fill=(74, 146, 92))
    return n
def chuva(f, n, sem, area):
    r = random.Random(sem)
    for _ in range(n):
        q = nota(r.randint(150, 260)).rotate(r.randint(-60, 60), expand=True, resample=Image.BICUBIC); q = q.resize((q.width, int(q.height * r.uniform(.6, 1)))); f.paste(q.convert("RGB"), (r.randint(area[0], area[2]), r.randint(area[1], area[3])), q.getchannel("A"))
    return f
# a: o rosto do retrato falado, o jato de onde ele pulou
f = raios(grad((255, 120, 30), (150, 14, 30)), (255, 205, 90), 1300, 12, .5); f = cola(f, jato, 560, 165, 235, contorno=8); cola(f, homem, 1420, 600, 1000).save(D + "capa_a.jpg", quality=93)
# b: o rosto entre as notas que voam
f = raios(grad((20, 150, 230), (10, 40, 120)), (170, 235, 255), 1350, 12, .5, 5); f = chuva(f, 16, 8, (850, -40, 1800, 900)); cola(f, homem, 1400, 610, 980).save(D + "capa_b.jpg", quality=93)
# c: as notas verdadeiras, achadas na areia
f = viv(enche("notas", .5, .4, 1.15), 1.7, 1.08, 1.2); f.save(D + "capa_c.jpg", quality=93)
im = lambda f: dict(kind="image", src=f"{D}{f}.jpg")
def L(size, off, host=None, anchor="left", mw=.62): return {"16x9": dict(anchor=anchor, size=size, maxWidth=mw, badge=False, textStyle="flat", vignette=.1, textOffset=off, **({"host": host} if host else {}))}
v = [dict(id="a", note="gatilho: mistério humano; arquétipo: rosto e pergunta", background=im("capa_a"), lines=[dict(text="NUNCA"), dict(text="ACHADO", color="accent")], tag=dict(text="SEQUESTROU UM AVIÃO", scale=.66), layouts=L(165, [0, .1])),
     dict(id="b", note="gatilho: ousadia; arquétipo: rosto e dinheiro", background=im("capa_b"), lines=[dict(text="PULOU"), dict(text="COM TUDO", color="accent")], tag=dict(text="SEQUESTRO DO AVIÃO", scale=.7), layouts=L(142, [0, -.02])),
     dict(id="c", note="gatilho: prova real; arquétipo: objeto e reação", background=im("capa_c"), lines=[dict(text="SÓ SOBROU"), dict(text="ISTO", color="accent")], tag=dict(text="SEQUESTRO DO AVIÃO", scale=.7), layouts=L(160, [0, -.08], dict(display="expression", outline="surface", variant="jornalista", expression="chocado", at=[.84, .98], height=.6, rotate=-4)))]
json.dump(dict(slug=S, subject="avião", videoTitle="Ele pulou do avião com o resgate e sumiu", promise="O que as pistas dizem: ele chegou vivo ao chão?", storyboard=f"episodes/{S}-c01/storyboard.json", chosen="a", variants=v), open(f"episodes/{S}/thumbnail.json", "w"), ensure_ascii=False, indent=2)
