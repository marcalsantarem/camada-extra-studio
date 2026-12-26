#!/usr/bin/env python3
"""Fundos das capas (fotos reais + montagem) e thumbnail.json. Rode da raiz do repositório."""
import json, random
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageChops
S = "cesio-137"; D = f"episodes/{S}/imagens/"; W, H = 1920, 1080
def viv(i, c, b, k=1.05): return ImageEnhance.Contrast(ImageEnhance.Brightness(ImageEnhance.Color(i).enhance(c)).enhance(b)).enhance(k)
def enche(f, cx=.5, cy=.5, z=1.0):
    i = Image.open(D + f + ".jpg").convert("RGB"); e = max(W / i.width, H / i.height) * z; w, h = W / e, H / e
    x = min(max(cx * i.width - w / 2, 0), i.width - w); y = min(max(cy * i.height - h / 2, 0), i.height - h)
    return i.crop((int(x), int(y), int(x + w), int(y + h))).resize((W, H), Image.LANCZOS)
def soma(f, camada): return ImageChops.screen(f, camada)
def po(f, cx, cy, r):
    """monte de pó aceso (montagem) com o brilho azul em volta"""
    g = Image.new("RGB", (W, H)); d = ImageDraw.Draw(g)
    for k, c in ((2.4, (0, 24, 90)), (1.6, (0, 60, 170)), (1.0, (0, 120, 235))): d.ellipse((cx - r * k, cy - r * k * .7, cx + r * k, cy + r * k * .6), fill=c)
    g = g.filter(ImageFilter.GaussianBlur(120)); f = soma(f, g); n = Image.new("RGB", (W, H)); d = ImageDraw.Draw(n); q = random.Random(4)
    for i in range(2600):
        t = q.random(); x = q.gauss(0, .42) * r * (1.25 - .75 * t); y = -t * r * .72 * max(0, 1 - abs(x) / (r * 1.25)) + q.random() * r * .1; a = q.uniform(3, 11)
        d.ellipse((cx + x - a, cy + y - a, cx + x + a, cy + y + a), fill=q.choice(((0, 150, 255), (60, 200, 255), (200, 246, 255), (0, 110, 235))))
    for i in range(170):
        x, y, a = q.gauss(0, 1.1) * r, -abs(q.gauss(0, .9)) * r, q.uniform(2, 7); d.ellipse((cx + x - a, cy + y - a, cx + x + a, cy + y + a), fill=(150, 230, 255))
    return soma(soma(f, n), n.filter(ImageFilter.GaussianBlur(22)))
# a: a equipe real de 1987 (à direita) e o pó azul na frente
e = viv(enche("equipe", .5, .5, 1.0), 1.5, 1.0, 1.1); f = e.filter(ImageFilter.GaussianBlur(40)); f = ImageEnhance.Brightness(f).enhance(.55)
g = e.resize((1500, 844), Image.LANCZOS); m = Image.new("L", g.size, 255); ImageDraw.Draw(m).rectangle((0, 0, 110, 844), fill=0); ImageDraw.Draw(m).rectangle((0, 760, 1500, 844), fill=0); f.paste(g, (520, 0), m.filter(ImageFilter.GaussianBlur(50)))
t = Image.linear_gradient("L").resize((W, 520)); esc = Image.new("L", (W, H)); esc.paste(t, (0, 560)); f = Image.composite(Image.new("RGB", (W, H), (2, 14, 48)), f, esc.point(lambda v: min(255, int(v * 1.5))))
po(f, 1310, 1040, 330).save(D + "capa_po.jpg", quality=93)
# b: a multidão real no enterro
viv(enche("mult", .5, .5, 1.0), 1.5, 1.12, 1.08).save(D + "capa_mult.jpg", quality=93)
# c: menino sendo medido na fila
viv(enche("medir", .5, .42, 1.0), 1.5, 1.08, 1.08).save(D + "capa_fila.jpg", quality=93)
im = lambda f: dict(kind="image", src=f"{D}{f}.jpg")
def L(size, off, host=None): return {"16x9": dict(anchor="left", size=size, maxWidth=.62, badge=False, textStyle="flat", vignette=.1, textOffset=off, **({"host": host} if host else {}))}
tag = dict(text="CÉSIO-137", scale=.9)
v = [dict(id="a", note="gatilho: perigo bonito; arquétipo: objeto do crime (o pó) com a equipe real de 1987", background=im("capa_po"), lines=[dict(text="NÃO"), dict(text="TOQUE", color="accent")], tag=tag, layouts=L(200, [0, -.04])),
     dict(id="b", note="gatilho: medo coletivo; arquétipo: multidão real", background=im("capa_mult"), lines=[dict(text="CIDADE"), dict(text="COM MEDO", color="accent")], tag=tag, layouts=L(150, [0, -.06])),
     dict(id="c", note="gatilho: injustiça; arquétipo: prova real (criança sendo medida)", background=im("capa_fila"), lines=[dict(text="ERA"), dict(text="SÓ PÓ", color="accent")], tag=tag, layouts=L(170, [0, -.06]))]
json.dump(dict(slug=S, subject="césio-137", videoTitle="O pó azul que envenenou Goiânia", promise="Como dezenove gramas de um pó bonito contaminaram uma cidade, e quem parou aquilo.", storyboard=f"episodes/{S}-c01/storyboard.json", chosen="a", variants=v), open(f"episodes/{S}/thumbnail.json", "w"), ensure_ascii=False, indent=2)
