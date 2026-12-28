#!/usr/bin/env python3
"""Fundos das capas (fragmento real recortado + montagem) e thumbnail.json. Rode da raiz do repositório."""
import json, glob, random
from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter
S = "maquina-anticitera"; D = f"episodes/{S}/imagens/"; W, H = 1920, 1080
def viv(i, c, b, k=1.05):
    a = i.getchannel("A") if i.mode == "RGBA" else None; r = ImageEnhance.Contrast(ImageEnhance.Brightness(ImageEnhance.Color(i.convert("RGB")).enhance(c)).enhance(b)).enhance(k)
    if a: r.putalpha(a)
    return r
def enche(f, cx=.5, cy=.5, z=1.0, w0=W, h0=H):
    i = Image.open(glob.glob(D + f + ".*")[0]).convert("RGB"); e = max(w0 / i.width, h0 / i.height) * z; w, h = w0 / e, h0 / e
    x = min(max(cx * i.width - w / 2, 0), i.width - w); y = min(max(cy * i.height - h / 2, 0), i.height - h)
    return i.crop((int(x), int(y), int(x + w), int(y + h))).resize((w0, h0), Image.LANCZOS)
def grad(a, b):
    g = Image.linear_gradient("L").resize((W, H)); return Image.composite(Image.new("RGB", (W, H), b), Image.new("RGB", (W, H), a), g)
def raios(f, cor, ox, n, forca, sem=3):
    r = random.Random(sem); m = Image.new("L", (W, H)); d = ImageDraw.Draw(m)
    for i in range(n): x = ox + (i - n / 2) * 150 + r.randint(-50, 50); q = r.randint(50, 150); d.polygon([(x, -60), (x + q * .5, -60), (x + (x - ox) * 1.1 + q * 2.4, H + 60), (x + (x - ox) * 1.1 - q, H + 60)], fill=r.randint(90, 200))
    return Image.composite(Image.new("RGB", (W, H), cor), f, m.filter(ImageFilter.GaussianBlur(26)).point(lambda v: int(v * forca)))
def cola(f, rec, x, y, alt, cor=(255, 255, 255), contorno=13, brilho=(255, 214, 120), giro=0):
    r = rec.resize((int(rec.width * alt / rec.height), alt), Image.LANCZOS)
    if giro: r = r.rotate(giro, expand=True, resample=Image.BICUBIC)
    c = Image.new("RGBA", (W, H)); c.paste(r, (int(x - r.width / 2), int(y - r.height / 2)), r); a = c.getchannel("A").point(lambda v: 255 if v > 110 else 0)
    b = a.filter(ImageFilter.GaussianBlur(70)); f = Image.composite(Image.new("RGB", (W, H), brilho), f, b.point(lambda v: int(min(255, v * 1.1))))
    f.paste(cor, (0, 0), a.filter(ImageFilter.MaxFilter(contorno * 2 + 1)).filter(ImageFilter.GaussianBlur(2))); f.paste(c.convert("RGB"), (0, 0), c.getchannel("A")); return f
rec = viv(Image.open(D + "rec_a1.png").convert("RGBA"), 1.6, 1.6, 1.12)
# a: o fragmento no fundo do mar, com luz
f = raios(grad((20, 150, 205), (4, 38, 84)), (150, 230, 255), 1250, 9, .5); d = ImageDraw.Draw(f, "RGBA"); r = random.Random(4)
for _ in range(46): x, y, q = r.randint(0, W), r.randint(0, H), r.randint(4, 17); d.ellipse([x, y, x + q, y + q], outline=(225, 248, 255, 190), width=3)
cola(f, rec, 1390, 540, 930, giro=-4).save(D + "capa_mar.jpg", quality=93)
# b: o fragmento e, do lado, a máquina refeita
f = viv(enche("r2", .5, .42, 1.0, W, H), 1.6, 1.35, 1.1); f = Image.blend(f, Image.new("RGB", f.size, (120, 60, 10)), .15)
cola(raios(grad((250, 160, 30), (150, 40, 10)), (255, 225, 130), 1200, 11, .55, 8), rec, 1240, 560, 860, giro=5).save(D + "capa_ouro.jpg", quality=93)
# c: metade pedra, metade máquina refeita
m = viv(enche("r10", .5, .45, 1.02, 960, H), 1.7, 1.9, 1.05); p = viv(enche("a11", .55, .48, 1.15, 960, H), 1.9, 1.35, 1.1)
c = Image.new("RGB", (W, H)); c.paste(p, (0, 0)); c.paste(m, (960, 0)); c.paste((255, 255, 255), (953, 0, 967, H)); c.save(D + "capa_meio.jpg", quality=93)
im = lambda f: dict(kind="image", src=f"{D}{f}.jpg")
def L(size, off, host=None, anchor="left", mw=.62): return {"16x9": dict(anchor=anchor, size=size, maxWidth=mw, badge=False, textStyle="flat", vignette=.1, textOffset=off, **({"host": host} if host else {}))}
rosto = lambda x, h, r, v="padrao": dict(display="expression", outline="surface", variant=v, expression="chocado", at=[x, .98], height=h, rotate=r)
v = [dict(id="a", note="gatilho: anacronismo; arquétipo: objeto impossível", background=im("capa_mar"), lines=[dict(text="2 MIL"), dict(text="ANOS", color="accent")], tag=dict(text="É UM COMPUTADOR", scale=.8), layouts=L(215, [0, -.05])),
     dict(id="b", note="gatilho: mistério; arquétipo: objeto e reação", background=im("capa_ouro"), lines=[dict(text="QUEM"), dict(text="FEZ ISSO?", color="surface")], tag=dict(text="COMPUTADOR GREGO", scale=.7), layouts=L(170, [0, -.08], rosto(.87, .6, -4, "explorador"))),
     dict(id="c", note="gatilho: comparação; arquétipo: antes e depois", background=im("capa_meio"), lines=[dict(text="ERA UM"), dict(text="COMPUTADOR", color="accent")], tag=dict(text="COM 2 MIL ANOS", scale=.8), layouts=L(140, [0, .1]))]
json.dump(dict(slug=S, subject="computador", videoTitle="O computador de 2 mil anos achado no mar", promise="O que a máquina fazia, por que ninguém acreditou nela e por que só sobrou uma.", storyboard=f"episodes/{S}-c01/storyboard.json", chosen="a", variants=v), open(f"episodes/{S}/thumbnail.json", "w"), ensure_ascii=False, indent=2)
