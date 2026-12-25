#!/usr/bin/env python3
"""Fundos das capas (fotos reais do cofre) e thumbnail.json. Rode da raiz do repositório."""
import json, glob, random
from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter
S = "cofre-sementes"; D, W, H = f"episodes/{S}/imagens/", 1920, 1080
src = open("episodes/pompeia/capas.py").read(); exec(src[src.index("def viv("):src.index("from PIL import ImageDraw as ID")])
def brilho(f, x, y, r, cor, forca=.8):
    m = Image.new("L", (W, H)); ImageDraw.Draw(m).ellipse((x - r, y - r, x + r, y + r), fill=int(255 * forca)); return Image.composite(Image.new("RGB", (W, H), cor), f, m.filter(ImageFilter.GaussianBlur(r * .55)))
def esquerda(f, cor, forca=.75):
    g = Image.linear_gradient("L").rotate(90).resize((W, H)).point(lambda v: int(max(0, v * 1.5 - 130) * forca)); return Image.composite(Image.new("RGB", (W, H), cor), f, g)
# a: a entrada do cofre, enorme, no pôr do sol
f = viv(enche("entrada", .5, .5, 1.0), 1.8, 1.05, 1.15); g = Image.new("RGB", (W, H)); g.paste(f.resize((2100, 1181), Image.LANCZOS).crop((60, 60, 1980, 1140)), (0, 0)); f = raios(g, (255, 236, 170), 1380, 9, .28); f.save(D + "capa_a.jpg", quality=93)
# b: as prateleiras de verdade
f = viv(enche("dentro", .62, .5, 1.1), 1.6, 1.3, 1.15); f.save(D + "capa_b.jpg", quality=93)
# c: o cofre aceso na noite do Ártico
f = viv(enche("vault12", .42, .45, 1.35), 1.9, 1.2, 1.15)
import math
m = Image.new("L", (W, H)); d = ImageDraw.Draw(m); d.polygon([(0, H)] + [(x, int(850 + 26 * math.sin(x / 95) + 14 * math.sin(x / 37))) for x in range(0, W + 20, 20)] + [(W, H)], fill=215)
agua = grad((60, 190, 255), (5, 60, 170)); e = ImageDraw.Draw(agua)
for i in range(26): x, y = (i * 397) % W, 880 + (i * 61) % 190; e.line([(x, y), (x + 150, y - 5)], fill=(190, 238, 255), width=5)
f = Image.composite(agua, f, m); f.save(D + "capa_c.jpg", quality=93)
im = lambda f: dict(kind="image", src=f"{D}{f}.jpg")
def L(size, off, host=None, anchor="left", mw=.62): return {"16x9": dict(anchor=anchor, size=size, maxWidth=mw, badge=False, textStyle="flat", vignette=.1, textOffset=off, **({"host": host} if host else {}))}
H1 = lambda v, x=.84, h=.56, e="chocado": dict(display="expression", outline="surface", variant=v, expression=e, at=[x, .98], height=h, rotate=-4)
v = [dict(id="a", note="gatilho: mistério; arquétipo: lugar proibido e pergunta", background=im("capa_a"), lines=[dict(text="QUEM"), dict(text="ABRIU?", color="accent")], tag=dict(text="COFRE DO APOCALIPSE", scale=.8), layouts=L(195, [0, -.06], H1("explorador", .87, .44))),
     dict(id="b", note="gatilho: identificação; arquétipo: bastidor real", background=im("capa_b"), lines=[dict(text="TEM"), dict(text="O BRASIL", color="accent")], tag=dict(text="COFRE DO APOCALIPSE", scale=.8), layouts=L(180, [0, -.08], H1("explorador"))),
     dict(id="c", note="gatilho: ameaça; arquétipo: lugar e desastre", background=im("capa_c"), lines=[dict(text="ENTROU"), dict(text="ÁGUA", color="accent")], tag=dict(text="COFRE DO APOCALIPSE", scale=.8), layouts=L(185, [0, -.08], H1("cientista", .88, .5)))]
json.dump(dict(slug=S, subject="cofre", videoTitle="O cofre do fim do mundo já foi aberto", promise="Quem mandou abrir o cofre que guarda as sementes do planeta.", storyboard=f"episodes/{S}-c01/storyboard.json", chosen="a", variants=v), open(f"episodes/{S}/thumbnail.json", "w"), ensure_ascii=False, indent=2)
