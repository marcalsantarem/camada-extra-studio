#!/usr/bin/env python3
"""Fundos das capas (imagens do jogo + montagem) e thumbnail.json. Rode da raiz do repositório."""
import json, glob
from PIL import Image, ImageChops, ImageEnhance, ImageFilter
S = "silent-hill"; D = f"episodes/{S}/imagens/"; W, H = 1920, 1080
def viv(i, c, b, k=1.05): return ImageEnhance.Contrast(ImageEnhance.Brightness(ImageEnhance.Color(i).enhance(c)).enhance(b)).enhance(k)
def enche(f, cx=.5, cy=.5, z=1.0, w0=W, h0=H):
    i = Image.open(glob.glob(D + f + ".*")[0]).convert("RGB"); e = max(w0 / i.width, h0 / i.height) * z; w, h = w0 / e, h0 / e
    x = min(max(cx * i.width - w / 2, 0), i.width - w); y = min(max(cy * i.height - h / 2, 0), i.height - h)
    return i.crop((int(x), int(y), int(x + w), int(y + h))).resize((w0, h0), Image.LANCZOS)
def tinge(f, cor, a=1.0): return Image.blend(f, ImageChops.multiply(f, Image.new("RGB", f.size, cor)), a)
# a: o Pyramid Head saindo da névoa vermelha
tinge(viv(enche("r21", .42, .36, 1.3), 2.0, 2.0, 1.12), (255, 165, 135), .4).save(D + "capa_ph.jpg", quality=93)
# b: antes e depois da mesma rua
e = viv(enche("orua", .5, .5, 1.05), 1.4, 1.5, 1.05); d = viv(enche("hrua", .5, .5, 1.05), 2.0, 1.55, 1.25)
b = e.copy(); m = Image.new("L", (W, H), 0); m.paste(255, (W // 2, 0, W, H)); b.paste(d, (0, 0), m); b.paste((255, 255, 255), (W // 2 - 7, 0, W // 2 + 7, H)); b.save(D + "capa_rua.jpg", quality=93)
# c: James diante da rua que some
tinge(viv(enche("r9", .62, .5, 1.2).transpose(Image.FLIP_LEFT_RIGHT), 1.8, 1.7, 1.12), (255, 190, 120), .55).save(D + "capa_james.jpg", quality=93)
im = lambda f: dict(kind="image", src=f"{D}{f}.jpg")
def L(size, off, host=None, anchor="left"): return {"16x9": dict(anchor=anchor, size=size, maxWidth=.62, badge=False, textStyle="flat", vignette=.1, textOffset=off, **({"host": host} if host else {}))}
rosto = lambda x, h, r, v="padrao": dict(display="expression", outline="surface", variant=v, expression="chocado", at=[x, .98], height=h, rotate=r)
tag = dict(text="SILENT HILL", scale=.8)
v = [dict(id="a", note="gatilho: segredo; arquétipo: o monstro que todo mundo conhece", background=im("capa_ph"), lines=[dict(text="A NÉVOA"), dict(text="ESCONDIA", color="accent")], tag=tag, layouts=L(150, [0, -.08])),
     dict(id="b", note="gatilho: comparação; arquétipo: antes e depois", background=im("capa_rua"), lines=[dict(text="TIRARAM"), dict(text="A NÉVOA", color="accent")], tag=tag, layouts=L(150, [0, -.08], rosto(.85, .62, -4))),
     dict(id="c", note="gatilho: curiosidade; arquétipo: personagem diante do vazio", background=im("capa_james"), lines=[dict(text="ERA UM"), dict(text="DEFEITO", color="accent")], tag=tag, layouts=L(165, [0, -.06]))]
json.dump(dict(slug=S, subject="Silent Hill", videoTitle="A névoa de Silent Hill escondia um defeito", promise="Que defeito a névoa escondia, e o que aconteceu no dia em que a dona do jogo tirou a névoa.", storyboard=f"episodes/{S}-c01/storyboard.json", chosen="c", variants=v), open(f"episodes/{S}/thumbnail.json", "w"), ensure_ascii=False, indent=2)
