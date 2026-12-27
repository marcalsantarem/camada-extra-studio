#!/usr/bin/env python3
"""Fundos das capas (fotos reais + montagem) e thumbnail.json. Rode da raiz do repositório."""
import json, random
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageChops
S = "tumba-qin"; D = f"episodes/{S}/imagens/"; W, H = 1920, 1080
def viv(i, c, b, k=1.05): return ImageEnhance.Contrast(ImageEnhance.Brightness(ImageEnhance.Color(i).enhance(c)).enhance(b)).enhance(k)
def enche(f, cx=.5, cy=.5, z=1.0, w0=W, h0=H):
    i = Image.open(D + f + ".jpg").convert("RGB"); e = max(w0 / i.width, h0 / i.height) * z; w, h = w0 / e, h0 / e
    x = min(max(cx * i.width - w / 2, 0), i.width - w); y = min(max(cy * i.height - h / 2, 0), i.height - h)
    return i.crop((int(x), int(y), int(x + w), int(y + h))).resize((w0, h0), Image.LANCZOS)
def escurece(f, cor=(20, 6, 40), forca=.8, ate=.62):
    m = Image.new("L", (W, 1)); m.putdata([int(255 * forca * max(0, 1 - x / (W * ate))) for x in range(W)]); return Image.composite(Image.new("RGB", (W, H), cor), f, m.resize((W, H)))
def soldado(f, x, y, h, brilho=1.12):
    """recorta o rosto de terracota do fundo preto e cola com contorno claro"""
    i = Image.open(D + "tk13.jpg").convert("RGB"); k = 4; w0, h0 = i.width // k, i.height // k; g = i.convert("L").resize((w0, h0)).point(lambda v: 255 if v > 26 else 0).filter(ImageFilter.MedianFilter(5)); px = g.load(); m = Image.new("L", (w0, h0)); d = ImageDraw.Draw(m); ant = None
    for yy in range(h0):  # em cada linha, preenche do primeiro ao último ponto claro perto do meio
        xs = [xx for xx in range(w0) if px[xx, yy] and (xx < (.8 + 1.6 * (yy / h0 - .63)) * w0 if yy > h0 * .62 else .2 * w0 < xx < .8 * w0)]
        if len(xs) < 8: continue
        c = (xs[len(xs) // 50], xs[-1 - len(xs) // 50]); ant = c if ant is None else (ant[0] * .6 + c[0] * .4, ant[1] * .6 + c[1] * .4); d.line((ant[0], yy, ant[1], yy), fill=255)
    m = m.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.MinFilter(7)).filter(ImageFilter.GaussianBlur(3)).point(lambda v: 255 if v > 127 else 0).resize(i.size, Image.LANCZOS).filter(ImageFilter.GaussianBlur(3))
    e = h / i.height; t = (int(i.width * e), h); i, m = viv(i, 1.5, brilho, 1.05).resize(t, Image.LANCZOS), m.resize(t, Image.LANCZOS)
    o = Image.merge("RGB", [c.point(lambda v, q=q: min(255, int(v * q))) for c, q in zip(i.split(), (1.18, .98, .78))])
    q = Image.new("L", (W, H)); q.paste(m, (x, y)); f.paste((0, 0, 0), (0, 0), q.filter(ImageFilter.GaussianBlur(28)).point(lambda v: int(v * .8)))
    f.paste((255, 244, 214), (0, 0), q.filter(ImageFilter.MaxFilter(17)).filter(ImageFilter.GaussianBlur(2))); f.paste(o, (x, y), m); return f
def rio(f, pts, larg):
    """rio de mercúrio prateado com brilho"""
    m = Image.new("L", (W, H)); d = ImageDraw.Draw(m)
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        for k in range(60): t = k / 59; x, y = x1 + (x2 - x1) * t, y1 + (y2 - y1) * t; r = larg * (.55 + .6 * (y - 560) / 520); d.ellipse((x - r * 1.9, y - r * .55, x + r * 1.9, y + r * .55), fill=255)
    f.paste((190, 220, 255), (0, 0), m.filter(ImageFilter.GaussianBlur(30)).point(lambda v: int(v * .7)))
    g = Image.new("RGB", (W, H)); gd = ImageDraw.Draw(g)
    for y in range(H): v = 150 + int(85 * abs(((y * 2) % 200) / 100 - 1)); gd.line((0, y, W, y), fill=(v - 12, v, min(255, v + 14)))
    f.paste(g, (0, 0), m.filter(ImageFilter.GaussianBlur(3))); d = ImageDraw.Draw(f); r = random.Random(4)
    for _ in range(26):
        (x1, y1), (x2, y2) = r.choice(list(zip(pts, pts[1:]))); t = r.random(); x, y = x1 + (x2 - x1) * t + r.uniform(-larg, larg), y1 + (y2 - y1) * t; l = r.uniform(18, 60); d.ellipse((x - l, y - 4, x + l, y + 4), fill=(255, 255, 255))
    return f
# a: o morro real, cortado; embaixo, a câmara com rios de mercúrio; o soldado real na frente
ceu = viv(enche("monte2", .5, .3, 1.0, W, 620), 1.7, 1.12, 1.1); f = Image.new("RGB", (W, H), (70, 26, 12)); f.paste(ceu, (0, 0)); d = ImageDraw.Draw(f); r = random.Random(2)
for y in range(560, H): t = (y - 560) / 520; d.line((0, y, W, y), fill=(int(150 - 92 * t), int(66 - 44 * t), int(24 - 12 * t)))
borda = [(x, 556 + int(16 * (((x // 60) * 37 % 11) / 11))) for x in range(0, W + 60, 60)]; d.polygon([*borda, (W, 600), (0, 600)], fill=(150, 66, 24)); d.line(borda, fill=(60, 120, 30), width=22)
for _ in range(170): x, y, q = r.randrange(W), r.randrange(600, H), r.randrange(3, 12); d.ellipse((x - q, y - q * .7, x + q, y + q * .7), fill=r.choice(((112, 50, 22), (172, 92, 42), (84, 34, 16))))
f = rio(f, [(-40, 1000), (330, 900), (700, 985), (1050, 880), (1400, 960), (1980, 850)], 60)
soldado(f, 1130, 60, 1080).save(D + "capa_morro.jpg", quality=93)
# b: a fileira pintada (réplicas reais) dividindo com o rosto de barro
f = escurece(viv(enche("color1", .62, .4, 1.05), 1.35, 1.12, 1.05), (70, 6, 14), .85, .66); f.save(D + "capa_cor.jpg", quality=93)
# c: o imperador, retrato antigo, sobre vermelho
f = Image.new("RGB", (W, H), (176, 18, 22)); g = Image.radial_gradient("L").resize((3000, 3000)); f.paste((250, 150, 40), (0, -960), ImageChops.invert(g).point(lambda v: int(v * .75)))
i = viv(Image.open(D + "queima.jpg").convert("RGB"), 1.25, 1.03); i = i.crop((0, 330, 1280, 1870)); m = i.convert("L").point(lambda v: 0 if v > 238 else 255); b = Image.new("L", (m.width + 2, m.height + 2), 0); b.paste(m, (1, 1)); ImageDraw.floodfill(b, (0, 0), 128); m = b.point(lambda v: 0 if v == 128 else 255).crop((1, 1, m.width + 1, m.height + 1)).filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(1.5))
e = 1150 / i.height; t = (int(i.width * e), 1150); f.paste(i.resize(t, Image.LANCZOS), (960, 20), m.resize(t, Image.LANCZOS)); f.save(D + "capa_imp.jpg", quality=93)
im = lambda f: dict(kind="image", src=f"{D}{f}.jpg")
def L(size, off): return {"16x9": dict(anchor="left", size=size, maxWidth=.6, badge=False, textStyle="flat", vignette=.1, textOffset=off)}
tag = lambda t: dict(text=t, scale=.8)
v = [dict(id="a", note="gatilho: proibição; arquétipo: o lugar real cortado, mostrando o que há embaixo", background=im("capa_morro"), lines=[dict(text="NINGUÉM"), dict(text="ENTRA", color="accent")], tag=tag("TUMBA DO IMPERADOR"), layouts=L(172, [0, -.045])),
     dict(id="b", note="gatilho: surpresa; arquétipo: o que todos viram, com a cor que sumiu", background=im("capa_cor"), lines=[dict(text="A COR"), dict(text="SUMIU", color="accent")], tag=tag("TUMBA DO IMPERADOR"), layouts=L(165, [0, -.045])),
     dict(id="c", note="gatilho: segredo; arquétipo: o rosto de quem está trancado", background=im("capa_imp"), lines=[dict(text="NUNCA"), dict(text="ABERTA", color="accent")], tag=tag("TUMBA DO IMPERADOR"), layouts=L(180, [0, -.045]))]
json.dump(dict(slug=S, subject="tumba do imperador", videoTitle="A tumba que a China não abre", promise="O que existe debaixo do morro do primeiro imperador da China, e por que ninguém abre.", storyboard=f"episodes/{S}-c01/storyboard.json", chosen="a", variants=v), open(f"episodes/{S}/thumbnail.json", "w"), ensure_ascii=False, indent=2)
