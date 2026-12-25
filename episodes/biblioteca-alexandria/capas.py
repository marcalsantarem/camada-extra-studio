#!/usr/bin/env python3
"""Fundos das capas (gravura e fotos reais + montagem) e thumbnail.json. Rode da raiz do repositório."""
import json, math, random
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter
S = "biblioteca-alexandria"; D = f"episodes/{S}/imagens/"; W, H = 1920, 1080
def viv(i, c, b, k=1.05): return ImageEnhance.Contrast(ImageEnhance.Brightness(ImageEnhance.Color(i).enhance(c)).enhance(b)).enhance(k)
def enche(f, cx=.5, cy=.5, z=1.0):
    i = Image.open(D + f + ".jpg").convert("RGB"); e = max(W / i.width, H / i.height) * z; w, h = W / e, H / e
    x = min(max(cx * i.width - w / 2, 0), i.width - w); y = min(max(cy * i.height - h / 2, 0), i.height - h)
    return i.crop((int(x), int(y), int(x + w), int(y + h))).resize((W, H), Image.LANCZOS)
def sombra_esq(f, cor=(16, 8, 14), forca=170):
    m = Image.linear_gradient("L").rotate(90).resize((1150, H)).transpose(Image.FLIP_LEFT_RIGHT); g = Image.new("L", (W, H)); g.paste(m, (0, 0)); g = g.point(lambda v: int(v * forca / 255))
    return Image.composite(Image.new("RGB", (W, H), cor), f, g if g.getpixel((5, 5)) > g.getpixel((1100, 5)) else g.transpose(Image.FLIP_LEFT_RIGHT))
def chama(d, x, y, h, cores=("#E8330A", "#FF7A12", "#FFD23A")):
    for n, c in enumerate(cores):
        k = 1 - n * .3; a, b = h * k, h * .36 * k; pts = []
        for i in range(41):
            t = i / 40; larg = b * math.sin(math.pi * min(1, t * 1.12) ** .8) * (1 - t) ** .35 * 1.35; pts.append((x + larg + math.sin(t * 5) * b * .22, y - a * t))
        for i in range(40, -1, -1):
            t = i / 40; larg = b * math.sin(math.pi * min(1, t * 1.12) ** .8) * (1 - t) ** .35 * 1.35; pts.append((x - larg + math.sin(t * 5) * b * .22, y - a * t))
        d.polygon(pts, fill=c)
def proibido(f, cx, cy, r):
    q = Image.new("RGBA", f.size); d = ImageDraw.Draw(q); d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(255, 250, 240, 235))
    chama(d, cx, cy + r * .68, r * 1.4)
    for e, c in ((14, (255, 255, 255, 255)), (0, (228, 24, 24, 255))):
        l = int(r * .17); d.ellipse((cx - r - e, cy - r - e, cx + r + e, cy + r + e), outline=c, width=l + 2 * e); k = r * .68; d.line((cx - k, cy - k, cx + k, cy + k), fill=c, width=l + 2 * e if e == 0 else l + 2 * e)
    return Image.alpha_composite(f.convert("RGBA"), q)
# a: a gravura do incêndio, com o fogo proibido
a = viv(enche("fogo1", .55, .5, 1.02), 1.7, 1.22, 1.1); a = sombra_esq(a); proibido(a, 1440, 500, 330).convert("RGB").save(D + "capa_fogo.jpg", quality=93)
# b: o rolo carbonizado
b = viv(enche("novo1", .5, .5, 1.0), 1.5, 1.1, 1.12); b.save(D + "capa_rolo.jpg", quality=93)
# c: a biblioteca em chamas, de perto
c = viv(enche("fogo1", .45, .42, 1.6), 1.8, 1.25, 1.1); sombra_esq(c).save(D + "capa_incendio.jpg", quality=93)
im = lambda f: dict(kind="image", src=f"{D}{f}.jpg")
rosto = lambda x, h, r, v="explorador": dict(display="expression", outline="surface", variant=v, expression="chocado", at=[x, .98], height=h, rotate=r)
def L(size, off, host=None): return {"16x9": dict(anchor="left", size=size, maxWidth=.6, badge=False, textStyle="flat", vignette=.1, textOffset=off, **({"host": host} if host else {}))}
v = [dict(id="a", note="gatilho: contradição; arquétipo: mito riscado (o fogo proibido sobre o incêndio)", background=im("capa_fogo"), lines=[dict(text="NÃO FOI"), dict(text="FOGO", color="accent")], tag=dict(text="BIBLIOTECA DE ALEXANDRIA", scale=.5), layouts=L(168, [0, -.06])),
     dict(id="b", subjectInImage="um rolo de livro carbonizado de Herculano", note="gatilho: surpresa; arquétipo: prova real (o rolo queimado que foi lido)", background=im("capa_rolo"), lines=[dict(text="É UM"), dict(text="LIVRO", color="accent")], tag=dict(text="QUEIMOU E FOI LIDO", scale=.56), layouts=L(170, [0, -.06])),
     dict(id="c", note="gatilho: suspeita; arquétipo: cena do crime", background=im("capa_incendio"), lines=[dict(text="QUEM"), dict(text="QUEIMOU?", color="accent")], tag=dict(text="BIBLIOTECA DE ALEXANDRIA", scale=.5), layouts=L(160, [0, -.06], rosto(.82, .7, -4)))]
json.dump(dict(slug=S, subject="Alexandria", videoTitle="O que matou a Biblioteca de Alexandria?", promise="Quem são os três suspeitos, por que a conta não fecha e como uma biblioteca antiga foi salva pelo fogo.", storyboard=f"episodes/{S}-c01/storyboard.json", chosen="a", variants=v), open(f"episodes/{S}/thumbnail.json", "w"), ensure_ascii=False, indent=2)
