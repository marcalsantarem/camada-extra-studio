#!/usr/bin/env python3
"""Fundos das capas (fragmento real recortado + montagem) e thumbnail.json. Rode da raiz do repositório."""
import json, glob, random
from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter
S = "enigma-turing"; D = f"episodes/{S}/imagens/"; W, H = 1920, 1080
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
en = viv(Image.open(D + "rec_e15.png").convert("RGBA"), 1.5, 1.45, 1.12); en = en.crop(en.getbbox())
tu = Image.open(D + "rec_tur3.png").convert("RGBA"); tu = viv(tu.crop(tu.getbbox()), 1.25, 1.15, 1.1)
def letras(f, cor, sem=5, n=34, op=120):
    from PIL import ImageFont
    d = ImageDraw.Draw(f, "RGBA"); r = random.Random(sem); fo = [ImageFont.truetype(FONTE, q) for q in (44, 62, 84)]
    for _ in range(n): d.text((r.randint(1010, W), r.randint(0, H)), chr(65 + r.randint(0, 25)), font=r.choice(fo), fill=(*cor, r.randint(op // 2, op)))
    return f
FONTE = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
# a: a Enigma sob raios vermelhos, letras voando
f = letras(raios(grad((225, 40, 34), (90, 6, 14)), (255, 170, 90), 1380, 10, .5), (255, 235, 200))
cola(f, en, 1400, 545, 1000, giro=3).save(D + "capa_verm.jpg", quality=93)
# b: Turing grande, a máquina na frente
f = letras(raios(grad((20, 160, 190), (6, 44, 92)), (160, 240, 255), 1380, 10, .45, 8), (220, 250, 255), 9)
f = cola(f, tu, 1470, 560, 1060, brilho=(120, 230, 255)); f.save(D + "capa_turing.jpg", quality=93)
# c: a Enigma com o rosto rindo do erro
f = letras(raios(grad((20, 150, 190), (6, 40, 90)), (150, 235, 255), 1150, 11, .5, 4), (215, 248, 255), 3, 16)
cola(f, en, 1190, 500, 880, giro=-4).save(D + "capa_ouro.jpg", quality=93)
im = lambda f: dict(kind="image", src=f"{D}{f}.jpg")
def L(size, off, host=None, anchor="left", mw=.62): return {"16x9": dict(anchor=anchor, size=size, maxWidth=mw, badge=False, textStyle="flat", vignette=.1, textOffset=off, **({"host": host} if host else {}))}
v = [dict(id="a", note="gatilho: desafio; arquétipo: objeto proibido", background=im("capa_verm"), lines=[dict(text="CÓDIGO"), dict(text="NAZISTA", color="accent")], tag=dict(text="ERA INQUEBRÁVEL?", scale=.8), layouts=L(185, [0, -.05])),
     dict(id="b", note="gatilho: pessoa; arquétipo: retrato e feito", background=im("capa_turing"), lines=[dict(text="ELE"), dict(text="QUEBROU", color="accent")], tag=dict(text="O CÓDIGO NAZISTA", scale=.8), layouts=L(165, [0, -.05])),
     dict(id="c", note="gatilho: ironia; arquétipo: objeto e reação", background=im("capa_ouro"), lines=[dict(text="ERRO"), dict(text="BOBO", color="accent")], tag=dict(text="CÓDIGO NAZISTA", scale=.7), layouts=L(195, [0, -.08], dict(display="expression", outline="surface", variant="jornalista", expression="chocado", at=[.855, .98], height=.52, rotate=-4)))]
json.dump(dict(slug=S, subject="código nazista", videoTitle="A máquina nazista que perdeu para a preguiça", promise="Como quebraram a Enigma e por que ninguém pôde comemorar.", storyboard=f"episodes/{S}-c01/storyboard.json", chosen="c", variants=v), open(f"episodes/{S}/thumbnail.json", "w"), ensure_ascii=False, indent=2)
