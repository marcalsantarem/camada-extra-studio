#!/usr/bin/env python3
"""Fundos das capas (balcão e molde reais recortados + pinturas do Vesúvio) e thumbnail.json. Rode da raiz do repositório."""
import json, glob, random
from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter
S = "pompeia"; D = f"episodes/{S}/imagens/"; W, H = 1920, 1080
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
from PIL import ImageDraw as ID
def poli(f, pts, box=None):
    i = Image.open(D + f + ".jpg").convert("RGB"); m = Image.new("L", i.size); e = i.width / 900; ID.Draw(m).polygon([(x * e, y * e) for x, y in pts], fill=255); i.putalpha(m.filter(ImageFilter.GaussianBlur(1))); return i.crop(i.getchannel("A").getbbox())
balc = viv(poli("snack15", [(0, 212), (60, 200), (250, 186), (335, 176), (480, 180), (598, 180), (610, 162), (650, 166), (772, 186), (768, 205), (757, 262), (700, 390), (657, 478), (606, 440), (600, 432), (515, 402), (345, 312), (85, 383), (0, 236)]), 1.6, 1.25, 1.1)
# a: o balcão real diante do Vesúvio explodindo
f = viv(enche("wri", .5, .42, 1.05), 1.35, 1.35, 1.08)
g = Image.new("RGB", (W, H)); g.paste(f.crop((420, 0, W, H)), (0, 0)); f = enche("wri", .32, .36, 1.12); f = viv(f, 1.35, 1.35, 1.08)
cola(f, balc, 1250, 860, 560, contorno=10).save(D + "capa_balcao.jpg", quality=93)
# b: a pessoa de gesso sob a nuvem
mo = viv(Image.open(D + "rec_casts9.png").convert("RGBA"), 1.1, 1.35, 1.12); mo = mo.crop(mo.getbbox())
f = viv(enche("wri", .78, .42, 1.25), 1.35, 1.3, 1.08); cola(f, mo, 1400, 590, 900, brilho=(255, 190, 90)).save(D + "capa_molde.jpg", quality=93)
# c: o balcão de perto, com o rosto chocado
f = viv(enche("snack3", .5, .42, 1.0), 1.55, 1.22, 1.08); f.save(D + "capa_perto.jpg", quality=93)
im = lambda f: dict(kind="image", src=f"{D}{f}.jpg")
def L(size, off, host=None, anchor="left", mw=.62): return {"16x9": dict(anchor=anchor, size=size, maxWidth=mw, badge=False, textStyle="flat", vignette=.1, textOffset=off, **({"host": host} if host else {}))}
v = [dict(id="a", note="gatilho: contraste; arquétipo: lugar e catástrofe", background=im("capa_balcao"), lines=[dict(text="HORA DO"), dict(text="ALMOÇO", color="accent")], tag=dict(text="POMPEIA", scale=.65), layouts=L(170, [0, -.13])),
     dict(id="b", note="gatilho: mistério humano; arquétipo: vítima e pergunta", background=im("capa_molde"), lines=[dict(text="POR QUE"), dict(text="FICOU?", color="accent")], tag=dict(text="POMPEIA", scale=.8), layouts=L(190, [0, -.05])),
     dict(id="c", note="gatilho: absurdo; arquétipo: objeto real e reação", background=im("capa_perto"), lines=[dict(text="TINHA"), dict(text="COMIDA", color="accent")], tag=dict(text="LANCHONETE DE POMPEIA", scale=.7), layouts=L(185, [0, -.08], dict(display="expression", outline="surface", variant="explorador", expression="chocado", at=[.84, .98], height=.56, rotate=-4)))]
json.dump(dict(slug=S, subject="pompeia", videoTitle="O último almoço de Pompeia", promise="Quem eram, de verdade, as pessoas do último dia de Pompeia.", storyboard=f"episodes/{S}-c01/storyboard.json", chosen="b", variants=v), open(f"episodes/{S}/thumbnail.json", "w"), ensure_ascii=False, indent=2)
