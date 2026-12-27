#!/usr/bin/env python3
"""Fundos das capas (fotos reais + montagem) e thumbnail.json. Rode da raiz do repositório."""
import json, random
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageChops
S = "tetris-uniao-sovietica"; D = f"episodes/{S}/imagens/"; W, H = 1920, 1080
def viv(i, c, b, k=1.05): return ImageEnhance.Contrast(ImageEnhance.Brightness(ImageEnhance.Color(i).enhance(c)).enhance(b)).enhance(k)
def enche(f, cx=.5, cy=.5, z=1.0):
    i = Image.open(D + f + ".jpg").convert("RGB"); e = max(W / i.width, H / i.height) * z; w, h = W / e, H / e
    x = min(max(cx * i.width - w / 2, 0), i.width - w); y = min(max(cy * i.height - h / 2, 0), i.height - h)
    return i.crop((int(x), int(y), int(x + w), int(y + h))).resize((W, H), Image.LANCZOS)
FORMAS = dict(I=((0, 0), (1, 0), (2, 0), (3, 0)), O=((0, 0), (1, 0), (0, 1), (1, 1)), T=((0, 1), (1, 1), (2, 1), (1, 0)), S=((0, 1), (1, 1), (1, 0), (2, 0)), Z=((0, 0), (1, 0), (1, 1), (2, 1)), L=((0, 1), (1, 1), (2, 1), (2, 0)), J=((0, 0), (0, 1), (1, 1), (2, 1)))
CORP = dict(I=(40, 205, 240), O=(255, 205, 30), T=(190, 80, 230), S=(70, 200, 90), Z=(238, 60, 48), L=(255, 140, 35), J=(60, 110, 235))
def bloco(d, x, y, u, c):
    esc, cla = tuple(int(v * .6) for v in c), tuple(min(255, int(v * 1.15 + 45)) for v in c); b = u * .15
    d.rectangle((x, y, x + u, y + u), fill=c); d.polygon([(x, y), (x + u, y), (x + u - b, y + b), (x + b, y + b), (x + b, y + u - b), (x, y + u)], fill=cla); d.polygon([(x + u, y + u), (x + u, y), (x + u - b, y + b), (x + u - b, y + u - b), (x + b, y + u - b), (x, y + u)], fill=esc); d.rectangle((x, y, x + u, y + u), outline=(10, 12, 24), width=max(3, int(u * .04)))
def peca(f, nome, x, y, u, rastro=False):
    if rastro:
        r = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(r); xs = sorted({a for a, _ in FORMAS[nome]})
        for a in xs: d.rectangle((x + a * u + 8, 0, x + a * u + u - 8, y + u), fill=CORP[nome] + (90,))
        f.paste(r.convert("RGB"), (0, 0), r.split()[3].filter(ImageFilter.GaussianBlur(10)))
    s = Image.new("L", (W, H)); d = ImageDraw.Draw(s)
    for a, b in FORMAS[nome]: d.rectangle((x + a * u + 14, y + b * u + 18, x + a * u + u + 14, y + b * u + u + 18), fill=170)
    f.paste((0, 0, 0), (0, 0), s.filter(ImageFilter.GaussianBlur(14))); d = ImageDraw.Draw(f)
    for a, b in FORMAS[nome]: bloco(d, x + a * u, y + b * u, u, CORP[nome])
def escurece(f, cor=(20, 6, 40), forca=.8, ate=.62):
    m = Image.new("L", (W, 1)); m.putdata([int(255 * forca * max(0, 1 - x / (W * ate))) for x in range(W)]); return Image.composite(Image.new("RGB", (W, H), cor), f, m.resize((W, H)))
# a: o criador real, na cozinha de casa, e as peças caindo em volta
f = escurece(viv(enche("cozinha", .1, .28, 1.0), 1.55, 1.12, 1.08), (60, 8, 20), .92, .72); u = 118
for n, x, y, r in (("Z", 1560, 60, 1), ("O", 60, 800, 0), ("L", 300, 800, 0), ("I", 700, 918, 0), ("S", 1180, 800, 0), ("T", 1540, 800, 0)): peca(f, n, x, y + (H - 1036 if y >= 800 else 0), u, r)
f.save(D + "capa_paj.jpg", quality=93)
# b: a Praça Vermelha real com as peças caindo
f = escurece(viv(enche("basil", .75, .5, 1.25), 1.5, 1.05, 1.08), (10, 14, 70), .75, .7)
for n, x, y, r in (("T", 1480, 120, 1), ("I", 1020, 330, 1), ("O", 60, 844, 0), ("J", 300, 844, 0), ("S", 660, 844, 0), ("L", 1090, 844, 0), ("Z", 1520, 844, 0)): peca(f, n, x, y, u, r)
f.save(D + "capa_praca.jpg", quality=93)
# c: a caixa vermelha real nas mãos do funcionário soviético
escurece(viv(enche("b_caixa3", .28, .5, 1.15), 1.55, 1.3, 1.1), (4, 10, 40), .6, .5).save(D + "capa_caixa.jpg", quality=93)
im = lambda f: dict(kind="image", src=f"{D}{f}.jpg")
def L(size, off): return {"16x9": dict(anchor="left", size=size, maxWidth=.6, badge=False, textStyle="flat", vignette=.1, textOffset=off)}
tag = dict(text="TETRIS", scale=.8)
v = [dict(id="a", note="gatilho: injustiça; arquétipo: o criador real cercado pelas próprias peças", background=im("capa_paj"), lines=[dict(text="NINGUÉM"), dict(text="PAGOU", color="accent")], tag=tag, layouts=L(175, [0, -.045])),
     dict(id="b", note="gatilho: absurdo; arquétipo: lugar real invadido pelo jogo", background=im("capa_praca"), lines=[dict(text="SEM"), dict(text="DONO", color="accent")], tag=tag, layouts=L(195, [0, -.045])),
     dict(id="c", note="gatilho: acusação; arquétipo: objeto do crime nas mãos de quem acusou", background=im("capa_caixa"), lines=[dict(text="É"), dict(text="PIRATA!", color="accent")], tag=tag, layouts=L(170, [0, -.04]))]
json.dump(dict(slug=S, subject="tetris", videoTitle="Tetris: o jogo que saiu da União Soviética", promise="Como um jogo sem dono saiu da União Soviética, e por que o criador passou mais de dez anos sem ganhar nada.", storyboard=f"episodes/{S}-c01/storyboard.json", chosen="a", variants=v), open(f"episodes/{S}/thumbnail.json", "w"), ensure_ascii=False, indent=2)
