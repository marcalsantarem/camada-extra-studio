"""Kit de montagem do estilo documental vertical, o padrão dos Shorts (docs/estilo-documental.md, "Shorts").

Cada Short tem um episodes/<slug>/build.py que importa daqui, descreve as cenas e chama salva():

    import sys; from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
    from doc_kit import *

    c = Short("<slug>", "<título>", arco="investigacao", emphasis=[("dez", "accent")], bgm="bgm_quirky")
    c.maq("gancho", c.t("porque"), [-.7, 1.9, 10.6], [.4, 1.9, 9.2], [0, 1.4, 0], [placa("= 10", [0, 2.5, 0], 1.4, .8, 170), host("padrao", [.9, .02, 1], (0, "em_panico"), scale=.62)], fov=38)
    c.foto("marte", c.t("março") , "marte_1", (.5, .3, 1.05), (.5, .27, 1.3))
    c.tx = [topo(100, 1800, "Mês 12", size=60)]
    c.so = [S("impacto", 0)]
    c.salva()

Cada cena recebe só o instante em que TERMINA (ms); ela começa onde a anterior acabou. Referência: episodes/ano-novo-origem/build_shorts.py.
"""
import json, math, re, unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FOV_LONGO = 32  # campo de visão padrão da maquete
# cores do cenário
AMB, AZ, VERM, VERDE, OCRE, OURO = "#FFC46B", "#2B4A6B", "#8E2B2B", "#0F4A2C", "#8E5A1C", "#E9B949"
MAD, PEDRA, CHAO, TINTA = "#6B4A2C", "#CFC6B4", "#2A313B", "#0D1117"


# ---- tempo, texto, som, câmera
def lv(*k): return [dict(atMs=a, value=v) for a, v in k]
def T(a, b, t, **k): return dict(startMs=a, endMs=b, text=t, **k)
def topo(a, b, t, **k): return T(a, b, t, position="top", **k)
def S(i, a, **k): return dict(id=i, atMs=a, **k)
def cam(a, b, p, q, t, u=None): return [dict(atMs=max(0, a - 300), position=p, target=t), dict(atMs=b + 300, position=q, target=u or t)]
def gc(*k): return [dict(atMs=a, lon=lo, lat=la, alt=al, tilt=ti) for a, lo, la, al, ti in k]


# ---- objetos da maquete
def host(v, pos, *poses, **k): return dict(type="host", variant=v, position=pos, poses=[dict(atMs=a, pose=p) for a, p in poses], **k)
def bloco(size, pos, cor, **k): return dict(type="block", size=size, position=pos, color=cor, **k)
def cil(r1, h, r2, pos, cor, **k): return bloco([r1, h, r2], pos, cor, shape="cylinder", **k)
def bola(r, pos, cor, **k): return bloco([r, 0, 0], pos, cor, shape="sphere", **k)
def modelo(m, pos, h, r=0, **k): return dict(type="model", model=m, position=pos, height=h, rotationY=r, **k)
def placa(t, pos, w, h=.44, px=60, cor=TINTA, **k):
    b = k.pop("border", w >= .8)  # placa pequena vai sem moldura; a letra encolhe até caber
    px = int(min(px * 1.6 if not b else px, (w * 256 - (64 if b else 10)) / (.66 * len(t)), (h * 256 - (52 if b else 6)) * .95))
    return dict(type="panel", text=t, position=pos, width=w, height=h, px=px, background=cor, border=b, **k)
def luz(pos, cor="#FFB35C", i=5, d=4, **k): return dict(type="light", position=pos, color=cor, intensity=i, distance=d, **k)
def casa(x, z, h=.42, cor="#C9B28A", r=0, **k): return [bloco([.5, h, .42], [x, .02 + h / 2, z], cor, rotationY=r, **k), cil(.0, .26, .42, [x, .15 + h, z], "#9A4B32", rotationY=r, **k)]
def muralha(n, raio, t0=0, dt=0, h=.5, falta=(), **k):
    """muro redondo de n blocos; com t0, os blocos aparecem um a cada dt ms"""
    out = []
    for i in range(n):
        if i in falta: continue
        a, tempo = math.tau * i / n + math.pi * .75, {"fromMs": int(t0 + i * dt)} if t0 else {}
        out.append(bloco([math.tau * raio / n * .97, h, .22], [raio * math.sin(a), .02 + h / 2, raio * math.cos(a)], PEDRA if i % 2 else "#B9AF9B", rotationY=a, **tempo, **k))
        if i % 2: out.append(bloco([.2, .16, .24], [raio * math.sin(a), .02 + h + .08, raio * math.cos(a)], PEDRA, rotationY=a, **tempo, **k))
    return out


# ---- motion graphics (docs/motion-graphics.md; nomes e parâmetros em docs/motion-catalogo.md)
def P(peca, x=.5, y=.5, s=1, ini=0, fim=None, boil=None, **props):
    """peça da biblioteca. Tempos em props contam da ENTRADA DA PEÇA; `ini`/`fim` (quando ela entra e sai), do começo da cena: use c.r("palavra"). `boil`: obj|paper|type|ink|print."""
    return dict(piece=peca, props=props, x=x, y=y, scale=s, **({"fromMs": int(ini)} if ini else {}), **({"untilMs": int(fim)} if fim else {}), **({"boil": boil} if boil else {}))
def boneco(v="padrao", pose="parado", altura=400, flip=False): return {"$": "boneco", "variant": v, "pose": pose, "altura": altura, "flip": flip}
def txt(t, corpo=48, cor="#F4EFE6"): return {"$": "texto", "texto": t, "corpo": corpo, "cor": cor}
def fundo(cor): return {"$": "cor", "cor": cor}
def grupo(*itens): return {"$": "camadas", "itens": list(itens)}
def caminho(*k): return {"$": "caminho", "chaves": [dict(atMs=int(a), valor=v) for a, v in k]}
def valor(*k): return {"$": "valor", "chaves": [dict(atMs=int(a), valor=v) for a, v in k]}


def digest_fala(captions_path, bloco_s=5.0):
    """Resumo compacto de captions.json em janelas de `bloco_s` segundos (evita jogar o JSON palavra por palavra inteiro no contexto)."""
    caps = json.loads(Path(captions_path).read_text(encoding="utf-8"))
    blocos, atual, ini = [], [], None
    for w in caps:
        t0 = w["startMs"] / 1000.0
        if ini is None:
            ini = t0
        if t0 - ini >= bloco_s and atual:
            blocos.append(f"[{ini:5.1f}s – {t0:5.1f}s] {''.join(atual).strip()}")
            atual, ini = [], t0
        atual.append(w["text"])
    if atual and ini is not None:
        fim = caps[-1]["endMs"] / 1000.0
        blocos.append(f"[{ini:5.1f}s – {fim:5.1f}s] {''.join(atual).strip()}")
    return "\n".join(blocos)


def _n(p): return re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFD", p.lower()).encode("ascii", "ignore").decode())


def neve(a, b, n=26, cor="#F4F8FF", w=1.6, h=3.4, z=(-1.2, 1.6), sem=1, r=.03):
    """flocos (ou cinza, com outra cor) caindo de a até b (ms)"""
    import random; g, o = random.Random(sem), []
    for i in range(n):
        x, zz, t0, y = g.uniform(-w, w), g.uniform(*z), g.uniform(0, 1), h * g.uniform(.5, 1)
        o.append(bola(round(r * g.uniform(.7, 1.3), 3), [round(x, 2), round(h * (1 - t0 * .9), 2), round(zz, 2)], cor, moves=[dict(atMs=int(a), position=[round(x, 2), round(h * (1 - t0 * .7), 2), round(zz, 2)]), dict(atMs=int(b), position=[round(x + g.uniform(-.3, .3), 2), round(h * (1 - t0 * .7) - y, 2), round(zz, 2)])]))
    return o


def _vertical(camadas, q):
    """peças de uma cena horizontal do longo refeitas para a tela em pé; q = quanto encolher os tempos (cena nova / cena antiga, no máx. 1)"""
    def tempo(v, chave=""):
        if isinstance(v, dict): return {k: tempo(x, k) for k, x in v.items()}
        if isinstance(v, list): return [tempo(x, chave if chave in ("em", "trocas", "pisca") else "") for x in v]
        return round(v * q) if isinstance(v, (int, float)) and not isinstance(v, bool) and (chave.endswith("Ms") or chave in ("em", "trocas", "pisca")) else v
    out = []
    for c in camadas:
        c = tempo(c); p, n = c["props"], c["piece"]
        cabe = lambda larg, alvo=600: c.update(scale=round(min(c["scale"], alvo / larg), 3))
        if n == "Contador" and p["valor"] < 1000: c.update(piece="Rolagem", props=dict(valores=["0", str(p["valor"])], em=[0, 350], tamanho=230), scale=1.5, y=.46)
        elif n == "Contador": p.pop("rotulo", None); p["largura"] = 520; c.update(scale=1.12, y=.47)
        elif n == "RedeNeural": c.update(x=.5, y=.46, scale=.85); p.pop("saida", None)
        elif n == "Baloes": p["largura"] = 470; p["corpo"] = 34; c.update(scale=1.3, y=min(c["y"], .47))
        elif n == "Calendario": c["y"] = .46
        elif n in ("AnelBrilho", "Rolagem", "Ampulheta", "Chave", "Relogio", "Balanca", "Barras3D", "Gente"): c["y"] = .46; cabe({"Gente": 560, "Balanca": 620}.get(n, 440), 620)
        elif n == "Passos": cabe(520, 610); c["y"] = .46
        elif n == "ListaRiscada": cabe(p.get("largura", 560), 610); c["y"] = .46
        elif n == "Dossie": c["y"] = .57
        elif n == "LinhaDoTempo": c.update(scale=.74, y=.5)
        elif n == "Espectro": p["largura"] = 460; p["barras"] = 28; c.update(y=.46)
        elif n == "Batimento": p["largura"] = 480
        elif n == "ArrastaPalavra" and len(p["cifra"]) > 9:
            k = max(len(p["palavra"]) + max(x["casa"] for x in p["paradas"]), 8); p["largura"] = round(p.get("largura", 1100) * k / len(p["cifra"])); p["cifra"] = p["cifra"][:k]; cabe(p["largura"], 640)
        elif n == "Fluxo":
            nos = p["nos"]
            if p.get("largura", 860) > 560 and len({x["y"] for x in nos}) == 1:
                for i, x in enumerate(sorted(nos, key=lambda x: x["x"])): x.update(x=230, y=60 + i * 135)
                p.update(largura=460, altura=120 + (len(nos) - 1) * 135); c.update(scale=1.15, y=.46)
            else: cabe(p.get("largura", 860), 660)
        elif n == "FotoImpressa": cabe(p["largura"], 560); c["x"] = .5
        elif n in ("Terminal", "Editor", "Janela"): cabe(p.get("largura", 820), 660); c["x"] = .5
        if n == "Rolagem" and len(p.get("rotulo") or "") > 14: p.pop("rotulo"); c.update(scale=1.9)  # o texto do alto diz o resto
        out.append(c)
    return out


class Short:
    """Junta cenas (sc), textos (tx) e sons (so) e grava episodes/<slug>/storyboard.json.

    Imagens: as do inventário do Short (broll/manifest.json), pelo nome do arquivo sem extensão.
    Short tirado de um vídeo longo: longo="<slug do longo>" usa episodes/<longo>/imagens + creditos.json.
    """
    def __init__(s, slug, titulo, arco, badge="HISTORIA", emphasis=(), bgm="bgm_quirky", volume=.13, longo=None, legenda="padrao", auto_sons=False, bgm_partes=None):
        s.slug, s.titulo, s.arco, s.badge, s.emphasis, s.longo = slug, titulo, arco, badge, emphasis, longo
        s.bgm = dict(id=bgm, volume=volume) if bgm else None
        s.bgm_partes = list(bgm_partes) if bgm_partes else []
        s.auto_sons = bool(auto_sons)
        s.sc, s.tx, s.so, s.usadas, s.sobre_, s.sfx, s.legenda = [], [], [], {}, [], [], legenda
        s.p = f"episodes/{slug}/"
        s.fala = json.loads((ROOT / s.p / "audio/captions.json").read_text())
        if longo and (ROOT / f"episodes/{longo}/creditos.json").exists():
            s.herdadas = True
            filme = lambda k: {"video": f"episodes/{longo}/imagens/{k}.mp4"} if (ROOT / f"episodes/{longo}/imagens/{k}.mp4").exists() else {}
            s.fotos = {k: dict(v, file=f"episodes/{longo}/imagens/{k}.jpg", **filme(k)) for k, v in json.loads((ROOT / f"episodes/{longo}/creditos.json").read_text()).items()}
        else:
            s.herdadas, man = False, ROOT / s.p / "broll/manifest.json"
            s.fotos = {Path(k).stem: v for k, v in json.loads(man.read_text()).items()} if man.exists() else {}

    def t(s, palavra, n=1, fim=False):
        """instante (ms) em que a n-ésima ocorrência da palavra começa (ou termina) na narração"""
        achadas = [x for x in s.fala if _n(x["text"]) == _n(palavra)]
        if len(achadas) < n: raise SystemExit(f'{s.slug}: "{palavra}" ({n}ª vez) não está em captions.json')
        return achadas[n - 1]["endMs" if fim else "startMs"]
    def e(s, frase, folga=130):
        """fim da cena que está sendo montada: `folga` ms antes da próxima vez que a frase (uma ou mais palavras) é dita"""
        p = [_n(x) for x in frase.split()]
        w = [(_n(q), x["startMs"]) for x in s.fala for q in x["text"].split()]
        for i, (_, a) in enumerate(w):
            if a - folga > s.ini() + 350 and [q for q, _ in w[i:i + len(p)]] == p: return a - folga
        raise SystemExit(f'{s.slug}: "{frase}" não é dita depois de {s.ini()} ms')
    def fim(s, resto=1300): return s.fala[-1]["endMs"] + resto
    def tit(s, *itens):
        """textos do alto, um por cena: (id da cena, texto[, eyebrow[, opções]]); entram 80 ms depois do corte e saem 120 ms antes do próximo"""
        cenas = {x["id"]: x for x in s.sc}
        for i, t, *r in itens:
            x = cenas[i]; k = dict(r[1]) if len(r) > 1 else {}
            s.tx.append(topo(x["startMs"] + (0 if x["startMs"] == 0 else 80), x["endMs"] - 120, t, **({"eyebrow": r[0]} if r and r[0] else {}), **{"size": 58 if len(t) <= 14 else 50 if len(t) <= 20 else 44, **k}))
    def sons(s, *itens):
        """(som, id da cena[, atraso ms])"""
        cenas = {x["id"]: x for x in s.sc}
        for i, q, *d in itens: s.so.append(S(i, cenas[q]["startMs"] + (d[0] if d else 0)))
    def trilha_partes(s, *partes):
        """trilha por partes: (startMs, id|"silencio"[, volume[, fromSec[, fadeMs]]])"""
        s.bgm_partes = [
            dict(startMs=int(p[0]), id=p[1], volume=p[2] if len(p) > 2 else .14, fromSec=p[3] if len(p) > 3 else 0, fadeMs=p[4] if len(p) > 4 else 600)
            for p in partes
        ]
    def ini(s): return s.sc[-1]["endMs"] if s.sc else 0
    def r(s, palavra, n=1, fim=False):
        """igual a t(), mas contado do começo da cena que está sendo montada (para os tempos dentro das peças)"""
        return s.t(palavra, n, fim) - s.ini()
    def add(s, i, b, tipo, entra=None, **k):
        if entra: k["enter"] = dict(type=entra) if isinstance(entra, str) else entra
        s.sc.append(dict(id=i, sceneType=tipo, startMs=s.ini(), endMs=b, **k))
    def _img(s, f):
        if f not in s.fotos: raise SystemExit(f'{s.slug}: imagem "{f}" não está no inventário ({", ".join(s.fotos) or "vazio"})')
        s.usadas[f] = s.fotos[f]
        return dict(image=s.fotos[f]["file"], credit={"author": s.fotos[f].get("source") or "autor não informado", **{k: v for k, v in s.fotos[f].items() if k in ("title", "author", "source", "site", "license", "url", "year") and v}})
    def foto(s, i, b, f, de=(.5, .5, 1.05), ate=(.5, .5, 1.18), **k):
        """foto real em tela cheia; layout="card" para foto larga que não aguenta o corte vertical. Item de filme do inventário toca sozinho."""
        d = s._img(f)
        if s.fotos[f].get("video") and "video" not in k: k["video"] = dict(src=s.fotos[f]["video"])
        s.add(i, b, "photo", **d, **{"from": dict(zip("xy", de), scale=de[2]), "to": dict(zip("xy", ate), scale=ate[2])}, **k)
    def retrato(s, i, b, f, lado="right", palavra=None, **k):
        """retrato em 2,5D (requer recorte_retrato.py); `palavra` = texto ou dict para palavra-camada atrás do sujeito."""
        d = s._img(f)
        pc = dict(text=palavra) if isinstance(palavra, str) else palavra
        s.add(i, b, "portrait", **d, side=lado, **({"palavraCamada": pc} if pc else {}), **k)
    def filme(s, i, b, f, de=(.5, .5, 1.02), ate=(.5, .5, 1.1), desde=0, corta=0, **k):
        """filme herdado do longo (imagens/<f>.mp4); desacelera sozinho quando o trecho é mais curto que a cena"""
        dur = json.loads((ROOT / f"episodes/{s.longo}/filmes.json").read_text())[f]
        s.foto(i, b, f, de, ate, video=dict(src=s.fotos[f]["video"], fromSec=desde, playbackRate=round(max(.25, min(1, (dur - desde - corta) / ((b - s.ini()) / 1000 + .8))), 3)), **k)
    def reusa(s, i, b, ref, w=3.2, alvo=None, lado=None, alto=None, zoom=.88, fov=38, extra=(), sem=None, corte=(0, 1), alt=1.5, desvio=(0, 0), poe=None, **k):
        """cena do longo ("c07:tropa") reenquadrada na vertical, com os tempos esticados para a cena nova.
        w = largura visível em unidades (até 1: fração da largura que se via no longo, e aí o ângulo e a altura da câmera também vêm de lá); desvio = (lon, lat) somados à câmera do globo; alvo = ponto do meio; lado = giro da câmera no começo e no fim (rad);
        corte = trecho aproveitado da cena original (0 a 1); sem = função que descarta objetos; extra = objetos a mais; poe = {"host" ou texto da placa: (x, y, z)} muda de lugar (None mantém o eixo)"""
        cap, nome = ref.split(":")
        o = next((x for x in json.loads((ROOT / f"episodes/{s.longo}-{cap}/storyboard.json").read_text())["scenes"] if x["id"] == nome), None)
        if not o: raise SystemExit(f"{s.slug}: cena {ref} não existe")
        a0, d0 = o["startMs"] + corte[0] * (o["endMs"] - o["startMs"]), (corte[1] - corte[0]) * (o["endMs"] - o["startMs"])
        a1, d1 = s.ini(), b - s.ini()
        def novo(v):
            if isinstance(v, dict): return {q: (max(0, round(a1 + (x - a0) * d1 / d0)) if q in ("atMs", "fromMs", "untilMs", "startMs", "endMs") and isinstance(x, (int, float)) else novo(x)) for q, x in v.items()}
            if isinstance(v, list): return [novo(x) for x in v]
            if isinstance(v, str) and re.match(rf"episodes/{s.longo}-c\d\d/broll/", v): return f"episodes/{s.longo}/imagens/" + v.split("/")[-1]
            return v
        tipo = o["sceneType"]
        n = {q: (x if tipo == "motion" else novo(x)) for q, x in o.items() if q not in ("id", "sceneType", "startMs", "endMs", "enter")}
        if tipo == "motion":
            n = json.loads(re.sub(rf"episodes/{s.longo}-c\d\d/broll/", f"episodes/{s.longo}/imagens/", json.dumps(n)))
            n["layers"] = _vertical(n["layers"], min(1, d1 / d0))
        for f in {Path(m).stem for m in re.findall(rf"episodes/{s.longo}/imagens/[\w-]+\.jpg", json.dumps(n))}: s.usadas[f] = s.fotos[f]
        if tipo == "globe":
            for q in n["camera"]: q["alt"] = round(q["alt"] * alt, 3); q["lon"] = round(q["lon"] + desvio[0], 2); q["lat"] = round(q["lat"] + desvio[1], 2)
            for q in n.get("pins", []):  # rótulo sempre virado para dentro da tela
                q["size"] = max(30, q.get("size", 0)); q["side"] = "left" if q["at"][0] > sum(z["lon"] for z in n["camera"][-2:]) / 2 + 1 else "right"
        if tipo == "maquette":
            if sem: n["objects"] = [x for x in n["objects"] if not sem(x)]
            for q, novo_ in (poe or {}).items():
                for x in n["objects"]:
                    if q not in (x["type"], x.get("text")): continue
                    d_ = [(b_ - a_) if b_ is not None else 0 for a_, b_ in zip(x["position"], novo_)]
                    for y in [x, *x.get("moves", [])]: y["position"] = [round(a_ + b_, 3) for a_, b_ in zip(y["position"], d_)]
            n["objects"] += list(extra)
            if w <= 1: q = n["camera"][-1]; w = round(w * 2 * math.dist(q["position"], q["target"]) * math.tan(math.radians(n.get("fov", FOV_LONGO) / 2)) * 16 / 9, 2); v = [x - y for x, y in zip(q["position"], q["target"])]; g = math.atan2(v[0], v[2]); lado = lado or (g - .16, g + .12); alto = alto if alto is not None else max(.1, min(1.2, v[1] / math.hypot(v[0], v[2])))
            lado, alto = lado or (-.22, .16), .2 if alto is None else alto
            t = list(alvo or n["camera"][-1]["target"]); d = w / (2 * math.tan(math.radians(fov / 2)) * .5625); t[1] = round(t[1] - .1 * w, 3)
            pos = lambda g, e: [round(t[0] + d * e * math.sin(g), 3), round(t[1] + d * e * alto, 3), round(t[2] + d * e * math.cos(g), 3)]
            n["camera"], n["fov"] = cam(a1, b, pos(lado[0], 1), pos(lado[1], zoom), t), fov
        s.add(i, b, tipo, **{**n, **k})
    def fecho(s, a, texto=None):
        """últimos instantes: data do vídeo completo (vale antes e depois da estreia)"""
        from datetime import datetime, timedelta
        pub = ROOT / f"episodes/{s.longo}/publish.json"
        if pub.exists() or not texto:
            d = datetime.fromisoformat(json.loads(pub.read_text())["publishAt"].replace("Z", "+00:00")) - timedelta(hours=3)
            mes = "janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro".split()[d.month - 1]
            texto = f"{d.day}{'º' if d.day == 1 else ''} de {mes}"
        s.tx.append(topo(a, s.sc[-1]["endMs"], texto, eyebrow="Vídeo completo", size=56))
    def tabela(s, *linhas, data=None):
        """Short inteiro em linhas, para Short tirado de um longo: (id, começo da fala da cena, origem, texto do alto[, sobrancelha[, opções]]).
        origem: "c03:cena" (qualquer cena do longo) ou o nome de uma foto; "A // B" troca o texto no meio da cena; opções: x, y (ponto da foto), z (zoom), card, som, corpo (tamanho do texto), escala (motion) e as de reusa().
        A última linha recebe a data do vídeo completo (`data` enquanto o longo não está agendado)."""
        som = dict(maquette="toque", photo="passagem", motion="clique", globe="passagem", page="passagem")
        for n, (i, _, ref, texto, *r) in enumerate(linhas):
            b = s.e(linhas[n + 1][1]) if n + 1 < len(linhas) else s.fim(1900)
            k = dict(r[1]) if len(r) > 1 else {}; x, y, z, card, barulho, corpo, escala = (k.pop(q, None) for q in ("x", "y", "z", "card", "som", "corpo", "escala"))
            o = next((q for q in json.loads((ROOT / f"episodes/{s.longo}-{ref.split(':')[0]}/storyboard.json").read_text())["scenes"] if q["id"] == ref.split(":")[1]), None) if ":" in ref else None
            if ":" in ref and not o: raise SystemExit(f"{s.slug}: cena {ref} não existe")
            if not o or o.get("sceneType") in ("photo", "page"):
                f = Path(o["image"]).stem if o else ref; d = (o or {}).get("to") or {}; z = z or (1.0 if card else 1.05)
                x, y = d.get("x", .5) if x is None else x, d.get("y", .5) if y is None else y; j = (-1) ** n * .03
                a = ((x - j, y, z), (x + j, y, z * (1.08 if card else 1.17))); extra = dict(layout="card") if card else {}; k.setdefault("look", "claro")
                if s.fotos[f].get("video"): s.filme(i, b, f, *a, desde=((o or {}).get("video") or {}).get("fromSec", 0), **extra, **k)
                else: s.foto(i, b, f, *a, **extra, **k)
            else:
                if o["sceneType"] == "maquette" and "w" not in k:  # abre o quadro até as placas caberem
                    q = o["camera"][-1]; tudo = 2 * math.dist(q["position"], q["target"]) * math.tan(math.radians(o.get("fov", FOV_LONGO) / 2)) * 16 / 9; meio = k.get("alvo", q["target"])[0]
                    vale = [2.3 * (abs(z["position"][0] - meio) + z["width"] / 2) / tudo for z in o["objects"] if z["type"] == "panel" and not (k.get("sem") or (lambda _: False))(z)]
                    k["w"] = round(min(1, max([.62, *vale])), 3)
                s.reusa(i, b, ref, **{"w": .62, **k})
                if escala:  # peça de motion mais larga que a tela
                    for q in s.sc[-1]["layers"]: q["scale"] = round(q.get("scale", 1) * escala, 2)
            if texto and n + 1 < len(linhas):
                s.tit((i, texto.split(" // ")[0], r[0] if r else None, dict(size=corpo) if corpo else {}))
                if " // " in texto:  # troca no meio da cena
                    c, d = s.tx[-1], texto.split(" // ")[1]; m = (c["startMs"] + c["endMs"]) // 2
                    s.tx.append(topo(m + 100, c["endMs"], d, size=58 if len(d) <= 14 else 50 if len(d) <= 20 else 44)); c["endMs"] = m - 100
            s.sons((barulho or ("impacto" if n == 0 else som.get(s.sc[-1]["sceneType"], "toque")), i))
        s.fecho(s.sc[-1]["startMs"] + 700, data)
    def pag(s, i, b, f, p, q, t, u=None, **k): s.add(i, b, "page", **s._img(f), camera=cam(s.ini(), b, p, q, t, u), **k)
    def globo(s, i, b, camera, sol, **k):
        s.add(i, b, "globe", camera=camera, sun=[dict(atMs=x[2] if len(x) > 2 else 0, lon=x[0], lat=x[1]) for x in (sol if isinstance(sol, list) else [sol])], **k)
    def maq(s, i, b, p, q, t, objs, base=None, mood=None, u=None, **k):
        """maquete: a câmera vai de p a q olhando de t para u"""
        s.add(i, b, "maquette", camera=cam(s.ini(), b, p, q, t, u), objects=objs, **({"base": base} if base else {}), **({"mood": mood} if mood else {}), **k)
    def figura(s, f, x=.5, y=.5, zoom=1):
        """foto do inventário para usar dentro de uma peça (vai com o crédito)"""
        d = s._img(f)
        return {"$": "foto", "src": d["image"], "credit": d["credit"], "x": x, "y": y, "zoom": zoom}
    def motion(s, i, b, *camadas, fundo="escuro", **k):
        """cena de motion graphics: camadas P(...) em ordem, a última por cima"""
        s.add(i, b, "motion", background=fundo, layers=list(camadas), **k)
    def sobre(s, a, b, peca):
        """peça P(...) por cima das cenas, de a até b (ms do vídeo)"""
        s.sobre_.append(dict({k: v for k, v in peca.items() if k not in ("fromMs", "untilMs")}, startMs=int(a), endMs=int(b)))
    def efeito(s, arquivo, ms, volume=.25): s.sfx.append(dict(file=arquivo, atMs=max(0, int(ms)), volume=volume))
    def vinheta(s, i, b, sub, texto="QUIZ", **k):
        """abertura do quiz (docs/quiz.md): as letras caem como camadas; já legível no quadro 0"""
        a = s.ini()
        s.motion(i, b, P("FundoQuiz"), P("QuizAbertura", texto=texto, sub=sub), **k)
        s.efeito("quiz_vinheta", a, .5)
    def quiz(s, i, b, pergunta, opcoes, certa, em, tempo, revela, segundos=6, suspense=1400, destaque=(), nivel=None, atual=1, total=1, timer="hexagono", formato="lista", torcida="padrao", apaga=(), entra="zoom", figura=None):
        """pergunta completa numa cena só: cartão, alternativas, timer, suspense e resposta, com os sons (docs/quiz.md).
        Instantes em ms do vídeo: `em` = quando cada alternativa é lida; `tempo` = fim do timer (a palavra "Tempo!"); `revela` = a resposta.
        certa = índice (0 = A). opcoes = textos, ou dict(texto=, figura=c.figura(...)) com formato="grade". apaga = [(opção, ms)] para dica. torcida = figurino ou None. figura = c.figura(...) da pergunta (bandeira, objeto), no lugar do personagem."""
        a = s.ini(); q = lambda ms: int(ms - a); ini = int(tempo - segundos * 1000)
        if figura: torcida = None
        if ini < max(em): raise SystemExit(f"{s.slug}: o timer de {segundos}s começaria antes de ler a última alternativa; aumente a [pausa] no narration.txt")
        if revela - suspense < tempo: raise SystemExit(f"{s.slug}: o suspense de {suspense} ms começaria antes do fim do tempo; aumente a [pausa] antes da resposta")
        n, grade = len(opcoes), formato == "grade"
        alto = (n + 1) // 2 * 240 - 20 if grade else n * 112 - 20
        chao = 1053 - alto  # base da zona segura: as alternativas encostam nela e o personagem pisa na primeira
        hex_ = timer == "hexagono"
        s.motion(i, b,
                 P("FundoQuiz", tensao=[q(ini), q(tempo)], acertoMs=q(revela)),
                 P("QuizTopo", .48, 150 / 1280, atual=atual, total=total, **({"nivel": nivel} if nivel else {})),
                 P("QuizPergunta", .48, 283 / 1280, texto=pergunta, destaque=list(destaque), altura=180),
                 *([P("QuizImagem", .29, ((chao + 385) / 2 - 2) / 1280, figura=figura, modo="inteira", largura=300, altura=200)] if figura else []),
                 *([P("QuizTorcida", .25, (chao - 97) / 1280, variant=torcida, altura=200, poses=[dict(atMs=0, pose="apontando"), dict(atMs=q(ini), pose="parado"), dict(atMs=q(tempo - 3000), pose="em_panico"), dict(atMs=q(revela), pose="pulando")])] if torcida else []),
                 P("QuizTimer", (.72 if figura else .68 if torcida else .48) if hex_ else .48, ((chao + 385) / 2 - 2) / 1280, ini=max(0, q(ini) - 900), segundos=segundos, iniMs=min(900, q(ini)), formato=timer, tamanho=min(200, chao - 400) if hex_ else 580 if timer == "barra" else 220),
                 P("QuizOpcoes", .48, (chao + alto / 2) / 1280, opcoes=[dict(texto=o) if isinstance(o, str) else o for o in opcoes], certa=certa, em=[q(x) for x in em], suspenseMs=q(revela - suspense), revelaMs=q(revela), formato=formato, **({"apagaMs": [dict(opcao=o, emMs=q(ms)) for o, ms in apaga]} if apaga else {})),
                 P("QuizConfete", y=.6, ini=q(revela)), entra=entra)
        s.quiz_sons(tempo, revela, segundos, suspense, em, apaga)
    def quiz_vf(s, i, b, pergunta, verdade, tempo, revela, segundos=4, suspense=1200, destaque=(), nivel=None, atual=1, total=1, torcida="padrao", rotulos=("VERDADE", "FALSO"), pergunta_em=0, entra="zoom"):
        """verdadeiro ou falso numa cena só, com timer e sons; mesmos instantes do c.quiz. `pergunta_em` = quando a afirmação começa a ser lida (até lá, as chapas já estão na tela)"""
        a = s.ini(); q = lambda ms: int(ms - a); ini = int(tempo - segundos * 1000); em = max(0, q(pergunta_em))
        if revela - suspense < tempo: raise SystemExit(f"{s.slug}: o suspense de {suspense} ms começaria antes do fim do tempo; aumente a [pausa] antes da resposta")
        s.motion(i, b,
                 P("FundoQuiz", tensao=[q(ini), q(tempo)], acertoMs=q(revela)),
                 P("QuizTopo", .48, 150 / 1280, atual=atual, total=total, **({"nivel": nivel} if nivel else {})),
                 P("QuizPergunta", .48, 308 / 1280, texto=pergunta, destaque=list(destaque), altura=230, ini=em),
                 *([P("QuizTorcida", .25, 632 / 1280, variant=torcida, altura=220, poses=[dict(atMs=0, pose="apontando"), dict(atMs=q(ini), pose="parado"), dict(atMs=max(q(ini) + 600, q(tempo - 3000)), pose="em_panico"), dict(atMs=q(revela), pose="pulando")])] if torcida else []),
                 P("QuizTimer", .68 if torcida else .48, 588 / 1280, ini=max(0, q(ini) - 900), segundos=segundos, iniMs=min(900, q(ini)), tamanho=200),
                 P("QuizVF", .48, 903 / 1280, verdade=verdade, suspenseMs=q(revela - suspense), revelaMs=q(revela), rotulos=list(rotulos)),
                 P("QuizConfete", y=.6, ini=q(revela)), entra=entra)
        s.quiz_sons(tempo, revela, segundos, suspense)
    def quiz_pistas(s, i, b, pistas, resposta, em, tempo, revela, segundos=4, suspense=1200, nivel=None, atual=1, total=1, torcida="padrao", pergunta="Quem sou eu?", entra="zoom"):
        """"quem sou eu?" numa cena só: três pistas, timer e a chapa que vira a resposta; `em` = quando cada pista é lida, os outros instantes como no c.quiz. As pistas não valem pontos (o placar da série conta acertos)"""
        a = s.ini(); q = lambda ms: int(ms - a); ini = int(tempo - segundos * 1000)
        if ini < max(em): raise SystemExit(f"{s.slug}: o timer começaria antes da última pista; aumente a [pausa] no narration.txt")
        if revela - suspense < tempo: raise SystemExit(f"{s.slug}: o suspense de {suspense} ms começaria antes do fim do tempo; aumente a [pausa] antes da resposta")
        s.motion(i, b,
                 P("FundoQuiz", tensao=[q(ini), q(tempo)], acertoMs=q(revela)),
                 P("QuizTopo", .48, 150 / 1280, atual=atual, total=total, **({"nivel": nivel} if nivel else {})),
                 *([P("QuizTorcida", .25, 318 / 1280, variant=torcida, altura=220, poses=[dict(atMs=0, pose="apontando"), dict(atMs=q(ini), pose="parado"), dict(atMs=max(q(ini) + 600, q(tempo - 3000)), pose="em_panico"), dict(atMs=q(revela), pose="pulando")])] if torcida else []),
                 P("QuizTimer", .68 if torcida else .48, 300 / 1280, ini=max(0, q(ini) - 900), segundos=segundos, iniMs=min(900, q(ini)), tamanho=200),
                 P("QuizPistas", .48, 745 / 1280, pistas=list(pistas), resposta=resposta, em=[q(x) for x in em], revelaMs=q(revela), pergunta=pergunta, valePontos=False),
                 P("QuizConfete", y=.6, ini=q(revela)), entra=entra)
        s.quiz_sons(tempo, revela, segundos, suspense, em)
    def quiz_sons(s, tempo, revela, segundos=6, suspense=1400, em=(), apaga=()):
        """sons do timer, do suspense e da resposta; o c.quiz já chama. Use nos formatos montados à mão (QuizAno, QuizImagem, QuizPistas, QuizVF)"""
        ini = int(tempo - segundos * 1000)
        for x in em: s.efeito("pop_in", x, .22)
        for j in range(segundos):
            falta = segundos - j
            s.efeito("quiz_tique_final" if falta <= 3 else "quiz_taque" if j % 2 else "quiz_tique", ini + j * 1000, 1 if falta <= 3 else .85)
        s.efeito("quiz_tempo", tempo, .5); s.efeito("quiz_suspense", revela - suspense, .8); s.efeito("quiz_certo", revela, .6)
        for o, ms in apaga: s.efeito("quiz_errado", ms, .3)
    def salva(s):
        sb = dict(slug=s.slug, title=s.titulo, formato="documental", format="vertical", **({"longo": s.longo} if s.longo else {}), badge=s.badge, **({"arco": s.arco} if s.arco else {}), durationMs=s.sc[-1]["endMs"],
                  audio=dict(narration=s.p + "audio/narration.mp3", captions=s.p + "audio/captions.json", ambience=s.p + "audio/ambiente.wav"),
                  **({"bgm": s.bgm} if s.bgm else {}), **({"bgmParts": s.bgm_partes} if s.bgm_partes else {}), **({"autoSounds": True} if s.auto_sons else {}),
                  burnedCaptions=s.legenda != "nenhuma", emphasis=[dict(word=w, color=c) for w, c in s.emphasis], scenes=s.sc, texts=s.tx, sounds=s.so, **({"captionStyle": s.legenda} if s.legenda not in ("padrao", "nenhuma") else {}), **({"overlays": s.sobre_} if s.sobre_ else {}), **({"sfx": s.sfx} if s.sfx else {}))
        if s.herdadas:  # no Short independente o manifesto é o do inventário (fetch_broll.py): não mexer
            (ROOT / s.p / "broll").mkdir(exist_ok=True)
            (ROOT / s.p / "broll/manifest.json").write_text(json.dumps({f"{f}.jpg": c for f, c in s.usadas.items()}, ensure_ascii=False, indent=1) + "\n")
        novo, arq = json.dumps(sb, ensure_ascii=False, indent=1) + "\n", ROOT / s.p / "storyboard.json"
        if not arq.exists() or arq.read_text() != novo: arq.write_text(novo)  # o som só é refeito se algo mudou
        print(f"✔ {s.p}storyboard.json  {sb['durationMs'] / 1000:.1f}s, {len(s.sc)} cenas")
