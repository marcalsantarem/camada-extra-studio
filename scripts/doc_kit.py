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
def P(peca, x=.5, y=.5, s=1, ini=0, fim=None, **props):
    """peça da biblioteca. Tempos em props contam da ENTRADA DA PEÇA; `ini`/`fim` (quando ela entra e sai), do começo da cena: use c.r("palavra")"""
    return dict(piece=peca, props=props, x=x, y=y, scale=s, **({"fromMs": int(ini)} if ini else {}), **({"untilMs": int(fim)} if fim else {}))
def boneco(v="padrao", pose="parado", altura=400, flip=False): return {"$": "boneco", "variant": v, "pose": pose, "altura": altura, "flip": flip}
def txt(t, corpo=48, cor="#F4EFE6"): return {"$": "texto", "texto": t, "corpo": corpo, "cor": cor}
def fundo(cor): return {"$": "cor", "cor": cor}
def grupo(*itens): return {"$": "camadas", "itens": list(itens)}
def caminho(*k): return {"$": "caminho", "chaves": [dict(atMs=int(a), valor=v) for a, v in k]}
def valor(*k): return {"$": "valor", "chaves": [dict(atMs=int(a), valor=v) for a, v in k]}


def _n(p): return re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFD", p.lower()).encode("ascii", "ignore").decode())


class Short:
    """Junta cenas (sc), textos (tx) e sons (so) e grava episodes/<slug>/storyboard.json.

    Imagens: as do inventário do Short (broll/manifest.json), pelo nome do arquivo sem extensão.
    Short tirado de um vídeo longo: longo="<slug do longo>" usa episodes/<longo>/imagens + creditos.json.
    """
    def __init__(s, slug, titulo, arco, badge="HISTORIA", emphasis=(), bgm="bgm_quirky", volume=.13, longo=None, legenda="padrao"):
        s.slug, s.titulo, s.arco, s.badge, s.emphasis, s.longo = slug, titulo, arco, badge, emphasis, longo
        s.bgm = dict(id=bgm, volume=volume)
        s.sc, s.tx, s.so, s.usadas, s.sobre_, s.sfx, s.legenda = [], [], [], {}, [], [], legenda
        s.p = f"episodes/{slug}/"
        s.fala = json.loads((ROOT / s.p / "audio/captions.json").read_text())
        if longo and (ROOT / f"episodes/{longo}/creditos.json").exists():
            s.herdadas = True
            s.fotos = {k: dict(v, file=f"episodes/{longo}/imagens/{k}.jpg") for k, v in json.loads((ROOT / f"episodes/{longo}/creditos.json").read_text()).items()}
        else:
            s.herdadas, man = False, ROOT / s.p / "broll/manifest.json"
            s.fotos = {Path(k).stem: v for k, v in json.loads(man.read_text()).items()} if man.exists() else {}

    def t(s, palavra, n=1, fim=False):
        """instante (ms) em que a n-ésima ocorrência da palavra começa (ou termina) na narração"""
        achadas = [x for x in s.fala if _n(x["text"]) == _n(palavra)]
        if len(achadas) < n: raise SystemExit(f'{s.slug}: "{palavra}" ({n}ª vez) não está em captions.json')
        return achadas[n - 1]["endMs" if fim else "startMs"]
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
        return dict(image=s.fotos[f]["file"], credit={k: v for k, v in s.fotos[f].items() if k in ("title", "author", "source", "site", "license", "url", "year") and v})
    def foto(s, i, b, f, de=(.5, .5, 1.05), ate=(.5, .5, 1.18), **k):
        """foto real em tela cheia; layout="card" para foto larga que não aguenta o corte vertical. Item de filme do inventário toca sozinho."""
        d = s._img(f)
        if s.fotos[f].get("video") and "video" not in k: k["video"] = dict(src=s.fotos[f]["video"])
        s.add(i, b, "photo", **d, **{"from": dict(zip("xy", de), scale=de[2]), "to": dict(zip("xy", ate), scale=ate[2])}, **k)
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
    def salva(s):
        sb = dict(slug=s.slug, title=s.titulo, formato="documental", format="vertical", **({"longo": s.longo} if s.longo else {}), badge=s.badge, arco=s.arco, durationMs=s.sc[-1]["endMs"],
                  audio=dict(narration=s.p + "audio/narration.mp3", captions=s.p + "audio/captions.json", ambience=s.p + "audio/ambiente.wav"),
                  bgm=s.bgm, burnedCaptions=True, emphasis=[dict(word=w, color=c) for w, c in s.emphasis], scenes=s.sc, texts=s.tx, sounds=s.so, **({"captionStyle": s.legenda} if s.legenda != "padrao" else {}), **({"overlays": s.sobre_} if s.sobre_ else {}), **({"sfx": s.sfx} if s.sfx else {}))
        if s.herdadas:  # no Short independente o manifesto é o do inventário (fetch_broll.py): não mexer
            (ROOT / s.p / "broll").mkdir(exist_ok=True)
            (ROOT / s.p / "broll/manifest.json").write_text(json.dumps({f"{f}.jpg": c for f, c in s.usadas.items()}, ensure_ascii=False, indent=1) + "\n")
        novo, arq = json.dumps(sb, ensure_ascii=False, indent=1) + "\n", ROOT / s.p / "storyboard.json"
        if not arq.exists() or arq.read_text() != novo: arq.write_text(novo)  # o som só é refeito se algo mudou
        print(f"✔ {s.p}storyboard.json  {sb['durationMs'] / 1000:.1f}s, {len(s.sc)} cenas")
