#!/usr/bin/env python3
"""Fundos das capas (fotos reais + montagem) e thumbnail.json. Rode da raiz do repositório."""
import json, math, random
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter
S = "chernobyl"; D = f"episodes/{S}/imagens/"; W, H = 1920, 1080
def viv(i, c, b, k=1.05): return ImageEnhance.Contrast(ImageEnhance.Brightness(ImageEnhance.Color(i).enhance(c)).enhance(b)).enhance(k)
def enche(f, cx=.5, cy=.5, z=1.0):
    i = Image.open(D + f + ".jpg").convert("RGB"); e = max(W / i.width, H / i.height) * z; w, h = W / e, H / e
    x = min(max(cx * i.width - w / 2, 0), i.width - w); y = min(max(cy * i.height - h / 2, 0), i.height - h)
    return i.crop((int(x), int(y), int(x + w), int(y + h))).resize((W, H), Image.LANCZOS)
from PIL import ImageFont
def fonte(t):
    import glob
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", *glob.glob("/usr/share/fonts/**/*Bold*.ttf", recursive=True)):
        try: return ImageFont.truetype(p, t)
        except OSError: pass
def ceu(f, cor=(255, 70, 20), forca=.55):
    """tinge a foto real com luz de incêndio (mais forte em cima)"""
    g = Image.linear_gradient("L").rotate(180).resize((W, H)).point(lambda v: int(70 + v * .6 * forca / .55)); q = Image.new("RGB", (W, H), cor)
    from PIL import ImageChops
    return Image.composite(ImageChops.multiply(f, q), f, g)
def botao(f, cx, cy, r):
    """botão AZ-5 gigante, visto de frente e de cima"""
    s = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(s); e = .56
    d.ellipse((cx - r * 1.4, cy - r * .55, cx + r * 1.4, cy + r * 1.25), fill=(0, 0, 0, 200)); s = s.filter(ImageFilter.GaussianBlur(35)); d = ImageDraw.Draw(s)
    el = lambda x, y, a, c: d.ellipse((x - a, y - a * e, x + a, y + a * e), fill=c)
    el(cx, cy + r * .34, r * 1.33, (120, 84, 8, 255)); el(cx, cy + r * .24, r * 1.33, (255, 200, 30, 255)); el(cx, cy + r * .22, r * 1.08, (60, 12, 8, 255))
    for i in range(int(r * .52)): t = i / (r * .52); el(cx, cy + r * .2 - i, r, (int(120 + 60 * t), 4, 6, 255))
    y = cy + r * .2 - r * .52
    for i in range(60): t = i / 59; el(cx, y, r * (1 - .1 * t), (int(214 + 40 * t), int(12 + 26 * t), int(14 + 16 * t), 255))
    b = Image.new("RGBA", (W, H)); ImageDraw.Draw(b).ellipse((cx - r * .7, y - r * .42, cx + r * .1, y - r * .16), fill=(255, 255, 255, 120)); s.alpha_composite(b.filter(ImageFilter.GaussianBlur(16)))
    q = Image.new("RGBA", (int(r * 1.7), int(r * .9))); ImageDraw.Draw(q).text((q.width / 2, q.height / 2), "AZ-5", font=fonte(int(r * .56)), fill=(255, 255, 255, 255), anchor="mm"); q = q.resize((q.width, int(q.height * .72))); s.alpha_composite(q, (int(cx - q.width / 2), int(y - q.height / 2)))
    g = f.convert("RGBA"); g.alpha_composite(s); return g.convert("RGB")
# a: a usina real, luz de incêndio e o botão
a = ceu(viv(enche("reac1", .52, .3, 1.12), 1.5, 1.12, 1.12)); botao(a, 1400, 770, 400).save(D + "capa_botao.jpg", quality=93)
# b: Akimov na sala de controle
n = viv(enche("sala3", .35, .55, 1.1), 1.9, 1.25, 1.1); r = Image.open(D + "akim.jpg").convert("L"); r = r.crop((0, int(r.height * .08), r.width, int(r.height * .08 + r.width * 1.05)))
r = ImageEnhance.Contrast(ImageEnhance.Brightness(r.resize((800, 840), Image.LANCZOS)).enhance(1.12)).enhance(1.1); col = Image.merge("RGB", (r.point(lambda v: min(255, int(v * 1.05))), r.point(lambda v: int(v * .92)), r.point(lambda v: int(v * .74))))
q = Image.new("RGB", (828, 868), "white"); q.paste(col, (14, 14)); q = q.convert("RGBA").rotate(3, expand=True, resample=Image.BICUBIC); b = n.convert("RGBA"); b.alpha_composite(q.crop((0, 0, q.width, min(q.height, H - 90))), (W - q.width + 20, 90)); b.convert("RGB").save(D + "capa_akimov.jpg", quality=93)
# c: a roda-gigante de Pripyat
viv(enche("roda", .5, .3, 1.0), 1.5, 1.12, 1.1).save(D + "capa_roda.jpg", quality=93)
im = lambda f: dict(kind="image", src=f"{D}{f}.jpg")
def L(size, off, host=None): return {"16x9": dict(anchor="left", size=size, maxWidth=.62, badge=False, textStyle="flat", vignette=.1, textOffset=off, **({"host": host} if host else {}))}
rosto = lambda x, h, r, v="cientista": dict(display="expression", outline="surface", variant=v, expression="chocado", at=[x, .98], height=h, rotate=r)
tag = dict(text="CHERNOBYL", scale=.8)
v = [dict(id="a", note="gatilho: absurdo; arquétipo: objeto do crime (o botão) sobre o lugar real", background=im("capa_botao"), lines=[dict(text="APERTARAM"), dict(text="DESLIGAR", color="accent")], tag=tag, layouts=L(150, [0, -.1])),
     dict(id="b", note="gatilho: injustiça; arquétipo: retrato do acusado", background=im("capa_akimov"), lines=[dict(text="LEVOU"), dict(text="A CULPA", color="accent")], tag=tag, layouts=L(150, [0, -.06])),
     dict(id="c", note="gatilho: perda; arquétipo: lugar real vazio", background=im("capa_roda"), lines=[dict(text="SÓ"), dict(text="3 DIAS", color="accent")], tag=tag, layouts=L(170, [0, -.06], rosto(.84, .7, -4)))]
json.dump(dict(slug=S, subject="Chernobyl", videoTitle="Chernobyl: apertaram o botão de desligar", promise="Por que o botão de desligar fez o reator explodir, e o erro de três anos antes que ninguém corrigiu.", storyboard=f"episodes/{S}-c01/storyboard.json", chosen="a", variants=v), open(f"episodes/{S}/thumbnail.json", "w"), ensure_ascii=False, indent=2)
