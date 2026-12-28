#!/usr/bin/env python3
"""Fundos das capas (fotos reais do Commons + montagem) e thumbnail.json. Rode da raiz do repositório."""
import json, math, random
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter
S = "misterios-do-egito"; D = f"episodes/{S}/imagens/"; W, H = 1920, 1080
def viv(i, c, b, k=1.05): return ImageEnhance.Contrast(ImageEnhance.Brightness(ImageEnhance.Color(i).enhance(c)).enhance(b)).enhance(k)
def rec(f, x, y, w): i = Image.open(D + f + ".jpg").convert("RGB"); return i.crop((x, y, x + w, y + int(w * 9 / 16))).resize((W, H), Image.LANCZOS)
def brilho(f, box, cor, r): g = Image.new("RGBA", f.size, cor[:3] + (0,)); ImageDraw.Draw(g).ellipse(box, fill=cor); return Image.alpha_composite(f.convert("RGBA"), g.filter(ImageFilter.GaussianBlur(r)))
def adesivo(f, webp, larg, x, y, borda=14):
    a = Image.open(D + webp).convert("RGBA"); a = a.crop(a.getbbox()); a = a.resize((larg, int(a.height * larg / a.width)), Image.LANCZOS)
    c = viv(a.convert("RGB"), 1.25, 1.18, 1.08); c.putalpha(a.getchannel("A")); m = Image.new("L", (a.width + 80, a.height + 80)); m.paste(a.getchannel("A"), (40, 40))
    m = m.point(lambda v: 255 if v > 90 else 0).filter(ImageFilter.MaxFilter(2 * borda + 1)).filter(ImageFilter.GaussianBlur(2)); b = Image.new("RGBA", m.size, (247, 243, 234, 255)); b.putalpha(m)
    f = f.convert("RGBA"); q = Image.new("RGBA", f.size); q.paste(b, (x - 40, y - 40), b); q.paste(c, (x, y), c); return Image.alpha_composite(f, q)
def corte(f, tri, sala, corr):
    """abre a pirâmide: rasgo escuro, corredores claros e a sala vermelha acesa"""
    r = random.Random(5); p = []
    for (x1, y1), (x2, y2) in zip(tri, tri[1:] + tri[:1]):
        n = 11; p += [(x1 + (x2 - x1) * i / n + r.uniform(-13, 13), y1 + (y2 - y1) * i / n + r.uniform(-13, 13)) for i in range(n)]
    f = f.convert("RGBA"); d = ImageDraw.Draw(f); d.polygon(p, fill=(255, 226, 160, 255)); cx = sum(a for a, _ in p) / len(p); cy = sum(b for _, b in p) / len(p)
    d.polygon([(cx + (x - cx) * .965, cy + (y - cy) * .965) for x, y in p], fill=(38, 18, 12, 255))
    for c, l in corr: d.line(c, fill=(214, 160, 92, 255), width=l, joint="curve")
    xs = [x for x, _ in sala]; ys = [y for _, y in sala]; f = brilho(f, (min(xs) - 60, min(ys) - 60, max(xs) + 60, max(ys) + 60), (255, 60, 30, 210), 46); d = ImageDraw.Draw(f)
    d.polygon(sala, fill=(255, 44, 26, 255)); d.line(sala + sala[:2], fill=(255, 240, 220, 255), width=9, joint="curve"); return f
def seta(f, x1, y1, x2, y2, l=34):
    a = math.atan2(y2 - y1, x2 - x1); q = lambda t, u: (x2 - t * math.cos(a) - u * math.sin(a), y2 - t * math.sin(a) + u * math.cos(a)); d = ImageDraw.Draw(f)
    for e, c in ((12, (20, 14, 12, 255)), (0, (255, 214, 40, 255))): d.line([(x1, y1), q(80, 0)], fill=c, width=l + 2 * e); d.polygon([q(-e * 1.6, 0), q(100 + e, 80 + e * 1.6), q(100 + e, -80 - e * 1.6)], fill=c)
    return f
# a: pirâmide aberta com a sala vermelha
def desloca(im, dx):
    """empurra a foto para a direita e completa o céu à esquerda"""
    f = im.crop((0, 0, 10, H)).resize((dx + 80, H)); o = Image.new("RGB", (W, H)); o.paste(f, (0, 0)); m = Image.linear_gradient("L").rotate(90).resize((60, H)); m2 = Image.new("L", im.size, 255); m2.paste(m, (0, 0)); o.paste(im, (dx, 0), m2); e = im.crop((0, 885, dx, H)).transpose(Image.FLIP_LEFT_RIGHT); g = Image.new("L", e.size, 255); g.paste(Image.linear_gradient("L").resize((dx, 40)), (0, 0)); o.paste(e, (0, 885), g); return o
a = desloca(viv(rec("gp1", 0, 0, 1280), 1.5, 1.14, 1.08), 420)
a = corte(a, [(1362, 190), (1790, 800), (960, 800)], [(1230, 380), (1500, 500), (1500, 640), (1230, 520)], [([(1770, 775), (1560, 742), (1360, 660), (1180, 600)], 26), ([(1360, 660), (1180, 664)], 22)])
a = seta(a, 650, 400, 1200, 480, 40); from PIL import ImageFont
fo = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 170); ImageDraw.Draw(a).text((1366, 512), "?", font=fo, fill=(255, 244, 225, 255), anchor="mm", stroke_width=6, stroke_fill=(40, 10, 8, 255)); a.convert("RGB").save(D + "capa_piramide.jpg", quality=93)
# b: Nefertiti na frente da parede da tumba
b = viv(rec("kv6", 145, 0, 990), 1.35, 1.0).filter(ImageFilter.GaussianBlur(5)); b = brilho(b, (900, 80, 1900, 1080), (255, 190, 70, 150), 120)
adesivo(b, "nef1_fg.webp", 1010, 880, -40).convert("RGB").save(D + "capa_nefertiti.jpg", quality=93)
# c: pirâmides + máscara de Tutancâmon
c = viv(rec("giza1", 0, 60, 1280), 1.5, 1.12, 1.08); c = brilho(c, (1000, 60, 1960, 1060), (255, 200, 80, 120), 110)
adesivo(c, "mascara2_fg.webp", 760, 1110, 20).convert("RGB").save(D + "capa_mascara.jpg", quality=93)
im = lambda f: dict(kind="image", src=f"{D}{f}.jpg")
def L(size, off, host=None): return {"16x9": dict(anchor="left", size=size, maxWidth=.7, badge=False, textStyle="flat", vignette=.1, textOffset=off, **({"host": host} if host else {}))}
rosto = lambda x, h, r: dict(display="expression", outline="surface", variant="explorador", expression="chocado", at=[x, .98], height=h, rotate=r)
v = [dict(id="a", note="gatilho: curiosidade; arquétipo: corte de raio X (a sala dentro da pirâmide)", background=im("capa_piramide"), lines=[dict(text="TEM ALGO"), dict(text="AQUI", color="accent")], tag=dict(text="DENTRO DA PIRÂMIDE", scale=.5), layouts=L(140, [0, -.14])),
     dict(id="b", subjectInImage="o busto de Nefertiti diante da parede pintada da tumba",  note="gatilho: mistério; arquétipo: rosto real (Nefertiti)", background=im("capa_nefertiti"), lines=[dict(text="CADÊ"), dict(text="ELA?", color="accent")], tag=dict(text="A RAINHA SUMIU", scale=.62), layouts=L(170, [0, -.02])),
     dict(id="c", subjectInImage="as pirâmides de Gizé e a máscara de Tutancâmon",  note="gatilho: lista; arquétipo: ícones do assunto", background=im("capa_mascara"), lines=[dict(text="3 MISTÉRIOS"), dict(text="EGITO", color="accent")], tag=dict(text="AINDA FECHADOS", scale=.62), layouts=L(122, [0, -.02]))]
json.dump(dict(slug=S, subject="pirâmide", videoTitle="Tem um espaço escondido na pirâmide. Ninguém entrou", promise="Onde fica o espaço vazio da Grande Pirâmide, como foi achado e por que ninguém abriu.", storyboard=f"episodes/{S}-c01/storyboard.json", chosen="a", variants=v), open(f"episodes/{S}/thumbnail.json", "w"), ensure_ascii=False, indent=2)
