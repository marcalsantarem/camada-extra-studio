#!/usr/bin/env python3
"""Fundos das capas (gravura e fotos reais + montagem) e thumbnail.json. Rode da raiz do repositório."""
import json, math, random
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter
S = "torre-eiffel-vendida"; D = f"episodes/{S}/imagens/"; W, H = 1920, 1080
def viv(i, c, b, k=1.05): return ImageEnhance.Contrast(ImageEnhance.Brightness(ImageEnhance.Color(i).enhance(c)).enhance(b)).enhance(k)
def enche(f, cx=.5, cy=.5, z=1.0):
    i = Image.open(D + f + ".jpg").convert("RGB"); e = max(W / i.width, H / i.height) * z; w, h = W / e, H / e
    x = min(max(cx * i.width - w / 2, 0), i.width - w); y = min(max(cy * i.height - h / 2, 0), i.height - h)
    return i.crop((int(x), int(y), int(x + w), int(y + h))).resize((W, H), Image.LANCZOS)
def sombra_esq(f, cor=(16, 8, 14), forca=170):
    m = Image.linear_gradient("L").rotate(90).resize((1150, H)).transpose(Image.FLIP_LEFT_RIGHT); g = Image.new("L", (W, H)); g.paste(m, (0, 0)); g = g.point(lambda v: int(v * forca / 255))
    return Image.composite(Image.new("RGB", (W, H), cor), f, g if g.getpixel((5, 5)) > g.getpixel((1100, 5)) else g.transpose(Image.FLIP_LEFT_RIGHT))
from PIL import ImageFont
def fonte(t):
    import glob
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", *glob.glob("/usr/share/fonts/**/*Bold*.ttf", recursive=True)):
        try: return ImageFont.truetype(p, t)
        except OSError: pass
def placa(f, texto, cx, cy, larg, alt, giro=-7):
    q = Image.new("RGBA", (larg + 80, alt + 80)); d = ImageDraw.Draw(q)
    d.rounded_rectangle((28, 34, larg + 60, alt + 66), 22, fill=(0, 0, 0, 130)); d.rounded_rectangle((20, 20, larg + 50, alt + 50), 22, fill=(255, 255, 255, 255)); d.rounded_rectangle((36, 36, larg + 34, alt + 34), 14, fill=(222, 22, 26, 255))
    t = 40
    while fonte(t + 4).getlength(texto) < larg - 60 and t < alt * .82: t += 4
    d.text(((larg + 70) / 2, (alt + 70) / 2), texto, font=fonte(t), fill=(255, 255, 255, 255), anchor="mm")
    q = q.rotate(-giro, expand=True, resample=Image.BICUBIC); g = f.convert("RGBA"); g.alpha_composite(q, (int(cx - q.width / 2), int(cy - q.height / 2))); return g.convert("RGB")
def torre_dir(f, cx, alt, topo=0, fundo=None):
    """torre inteira à direita; o céu da foto continua para a esquerda"""
    i = Image.open(D + f + ".jpg").convert("RGB"); e = alt / i.height; i = i.resize((int(i.width * e), alt), Image.LANCZOS)
    x = int(cx - i.width / 2); o = i.resize((W, alt)).filter(ImageFilter.GaussianBlur(60)); esq = i.crop((0, 0, 6, alt)).resize((max(1, x + 200), alt)).filter(ImageFilter.GaussianBlur(5)); di = i.crop((i.width - 6, 0, i.width, alt)).resize((W, alt)).filter(ImageFilter.GaussianBlur(5))
    g = Image.new("RGB", (W, alt)); g.paste(di, (0, 0)); g.paste(esq, (0, 0))
    m = Image.new("L", i.size, 255); r = Image.linear_gradient("L").rotate(90).resize((180, alt)); m.paste(r, (0, 0)); m.paste(r.transpose(Image.FLIP_LEFT_RIGHT), (i.width - 180, 0))
    g.paste(i, (x, 0), m); return g.crop((0, topo, W, topo + H))
# a: a torre de dia, com a placa VENDIDA
a = viv(torre_dir("t1", 1465, 1500, 60), 1.45, 1.12, 1.1); placa(a, "VENDIDA", 1465, 600, 800, 235).save(D + "capa_vendida.jpg", quality=93)
# b: o retrato real de Lustig sobre a torre
n = viv(torre_dir("noite", 620, 1700, 200), 1.6, 1.05, 1.1); r = Image.open(D + "lus1.jpg").convert("L"); r = r.crop((0, 0, r.width, int(r.width * 1.05)))
r = r.resize((1010, int(1010 * r.height / r.width)), Image.LANCZOS); r = ImageEnhance.Contrast(ImageEnhance.Brightness(r).enhance(1.75)).enhance(1.15); col = Image.merge("RGB", (r.point(lambda v: min(255, int(v * 1.1))), r.point(lambda v: int(v * .9)), r.point(lambda v: int(v * .68))))
q = Image.new("RGB", (1010 + 28, r.height + 28), "white"); q.paste(col, (14, 14)); q = q.convert("RGBA").rotate(3, expand=True, resample=Image.BICUBIC); b = n.convert("RGBA"); b.alpha_composite(q.crop((0, 0, q.width, min(q.height, H - 20))), (W - q.width + 40, 20)); b.convert("RGB").save(D + "capa_lustig.jpg", quality=93)
# c: a torre acesa
viv(torre_dir("noite", 1180, 1500, 120), 1.6, 1.15, 1.08).save(D + "capa_noite.jpg", quality=93)
im = lambda f: dict(kind="image", src=f"{D}{f}.jpg")
rosto = lambda x, h, r, v="explorador": dict(display="expression", outline="surface", variant=v, expression="chocado", at=[x, .98], height=h, rotate=r)
def L(size, off, host=None): return {"16x9": dict(anchor="left", size=size, maxWidth=.6, badge=False, textStyle="flat", vignette=.1, textOffset=off, **({"host": host} if host else {}))}
tag = dict(text="TORRE EIFFEL", scale=.8)
v = [dict(id="a", note="gatilho: absurdo; arquétipo: placa impossível (a torre com VENDIDA)", background=im("capa_vendida"), lines=[dict(text="SEM"), dict(text="RECIBO", color="accent")], tag=tag, layouts=L(176, [0, -.06])),
     dict(id="b", note="gatilho: personagem real; arquétipo: retrato do culpado", background=im("capa_lustig"), lines=[dict(text="ELE"), dict(text="VENDEU", color="accent")], tag=dict(text="TORRE EIFFEL", scale=.7), layouts=L(150, [0, -.06])),
     dict(id="c", note="gatilho: curiosidade; arquétipo: pergunta com rosto", background=im("capa_noite"), lines=[dict(text="QUEM"), dict(text="COMPROU?", color="accent")], tag=tag, layouts=L(150, [0, -.06], rosto(.84, .7, -4)))]
json.dump(dict(slug=S, subject="Torre Eiffel", videoTitle="Ele vendeu a Torre Eiffel. Cadê o recibo?", promise="Como o golpe da torre foi montado, por que a vítima ficou quieta e o que sobra quando a gente confere.", storyboard=f"episodes/{S}-c01/storyboard.json", chosen="a", variants=v), open(f"episodes/{S}/thumbnail.json", "w"), ensure_ascii=False, indent=2)
