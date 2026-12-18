"""Gera storyboard.json do episódio varig-254-zero (arco cronologico, formato curto).

Itens do inventário que vieram `faltando` mudam a cena (plano B) em vez de ganhar substituto.
Uso: python3 episodes/varig-254-zero/build_storyboard.py
"""
import json, os

SLUG = "varig-254-zero"
EP = f"episodes/{SLUG}"
man = json.load(open(f"{EP}/broll/manifest.json"))
CAP = json.load(open(f"{EP}/audio/captions.json"))


def wt(word, after=0):
    for w in CAP:
        if w["startMs"] >= after and w["text"].strip(" .,!?…:").lower() == word:
            return w["startMs"]
    raise KeyError(word)
HOST = "aviador"


def have(f):
    return f in man and os.path.exists(f"{EP}/broll/{f}")


def credit(f):
    m = man[f]
    c = {k: m[k] for k in ("title", "author", "source", "license", "url", "year") if m.get(k)}
    if m.get("site"):
        c["site"] = m["site"]
    return c


def cam(at, pos, look=(0, 1.3, 0), fov=45, ease="inOut"):
    return {"atMs": at, "position": list(pos), "lookAt": list(look), "fov": fov, "ease": ease}


def host(expr, mov, x=-1.0, z=0.0, facing="right", keys=None, variant=HOST):
    h = {"id": f"h{x}{z}", "species": "host", "hostVariant": variant, "position": [x, 0, z], "scale": 1.0,
         "facing": facing, "expressions": [{"atMs": 0, "expression": expr}], "movements": [{"atMs": 0, "movement": mov}]}
    for k in keys or []:
        if "expression" in k:
            h["expressions"].append(k)
        else:
            h["movements"].append(k)
    return h


def s3d(id_, s, e, biome, chars, sky="day", trans="whip", setting="field", push=(0.15, 1.5, 6.2), start=(0, 1.5, 6.6),
        props=None, models=None, labels=None, particles=None, note=None, look=(0, 1.3, 0)):
    d = {"id": id_, "sceneType": "three_3d", "startMs": s, "endMs": e, "transitionIn": trans, "setting": setting,
         "biome": biome, "sky": [{"atMs": s, "preset": sky}],
         "camera": [cam(s, start, look), cam(e, push, look, ease="linear")], "characters": chars}
    if props: d["props"] = props
    if models: d["models"] = models
    if labels: d["labels"] = labels
    if particles: d["particles"] = particles
    if note: d["note"] = note
    return d


def broll(id_, s, e, f, label, kb, trans="flash", hl=None, overlay=("curioso", "apontando"), note=None):
    d = {"id": id_, "sceneType": "archival_broll", "startMs": s, "endMs": e, "transitionIn": trans,
         "image": f"{EP}/broll/{f}", "label": label, "credit": credit(f),
         "kenBurns": {"from": dict(zip("xy", kb[0][:2]), scale=kb[0][2]), "to": dict(zip("xy", kb[1][:2]), scale=kb[1][2])},
         "highlights": hl or []}
    if overlay:
        d["hostOverlay"] = {"corner": "bottom-left", "hostVariant": HOST, "expression": overlay[0], "movement": overlay[1],
                            "display": "sprite", "scale": 1}
    if note: d["note"] = note
    return d



scenes, graphics, stamps, sfx = [], [], [], []
S = scenes.append


def stamp(at, to, text, color="primary", x=0.6, y=0.3, size=88, rot=-8):
    stamps.append({"atMs": at, "toMs": to, "text": text, "color": color, "x": x, "y": y, "rotation": rot, "size": size})
    sfx.append({"id": "stamp_hit", "atMs": at, "volume": 0.8})


JET_PARTS = [
    {"kind": "cylinder", "radiusTop": 0.22, "radiusBottom": 0.22, "height": 3.0, "rotation": [0, 0, 1.5708]},
    {"kind": "sphere", "radius": 0.22, "offset": [1.5, 0, 0]},
    {"kind": "cylinder", "radiusTop": 0.05, "radiusBottom": 0.22, "height": 0.6, "offset": [-1.8, 0.04, 0], "rotation": [0, 0, 1.5708]},
    {"kind": "box", "size": [3.0, 0.07, 0.46], "offset": [0, 0.03, 0], "color": "#1E40AF"},
    {"kind": "box", "size": [0.18, 0.08, 0.46], "offset": [1.2, 0.1, 0], "color": "#0F172A"},
    {"kind": "box", "size": [0.7, 0.05, 1.7], "offset": [0.05, -0.1, 0.9], "rotation": [0, 0.5, 0]},
    {"kind": "box", "size": [0.7, 0.05, 1.7], "offset": [0.05, -0.1, -0.9], "rotation": [0, -0.5, 0]},
    {"kind": "cylinder", "radiusTop": 0.1, "radiusBottom": 0.1, "height": 0.5, "offset": [0.35, -0.24, 0.7], "rotation": [0, 0, 1.5708], "color": "#9CA3AF"},
    {"kind": "cylinder", "radiusTop": 0.1, "radiusBottom": 0.1, "height": 0.5, "offset": [0.35, -0.24, -0.7], "rotation": [0, 0, 1.5708], "color": "#9CA3AF"},
    {"kind": "box", "size": [0.6, 0.75, 0.05], "offset": [-1.65, 0.45, 0], "rotation": [0, 0, 0.5], "color": "#1E40AF"},
    {"kind": "box", "size": [0.35, 0.04, 1.2], "offset": [-1.8, 0.08, 0]},
]


def plane(id_, pos, expr=None, rot=0.0, scale=1.0, move=None):
    p = {"type": "shape", "id": id_, "position": list(pos), "rotationY": rot, "scale": scale, "color": "#F4EFE6", "parts": JET_PARTS}
    if move:
        p.update({"moveTo": list(move[0]), "moveFromMs": move[1], "moveToMs": move[2]})
    return p


def sign(text, pos=(0.85, 1.55, -0.4), size=(1.5, 0.55), bg="#F4EFE6", fg="#0D1117", font="mono"):
    return {"text": text, "position": list(pos), "size": list(size), "bg": bg, "fg": fg, "font": font}


COPILOTO = lambda at=0, expr="neutro": {"id": "copiloto", "species": "stickbean", "position": [0.9, 0, -0.2], "facing": "left", "scale": 0.95,
                                        "outfit": "uniforme", "outfitColor": "#1E3A8A",
                                        "expressions": [{"atMs": 0, "expression": expr}], "movements": [{"atMs": 0, "movement": "parado"}]}
CRASH = plane("aviao_selva", (0.55, 0.3, -0.9), rot=-0.7, scale=0.85)
SMOKE = lambda at: {"atMs": at, "kind": "smoke", "position": [-0.2, 0.6, -1.8], "count": 14, "scale": 0.6}
V737 = "varig_737_1.jpg"
RADIO_P = {"type": "shape", "id": "radio0", "position": [0.85, 0.75, -0.3], "color": "#7C2D12",
           "parts": [{"kind": "box", "size": [0.8, 0.5, 0.25]},
                     {"kind": "cylinder", "radiusTop": 0.14, "radiusBottom": 0.14, "height": 0.05, "offset": [-0.18, 0, 0.13], "rotation": [1.5708, 0, 0], "color": "#1F2937"},
                     {"kind": "box", "size": [0.25, 0.12, 0.04], "offset": [0.2, 0.08, 0.13], "color": "#F59E0B"},
                     {"kind": "cylinder", "radiusTop": 0.012, "radiusBottom": 0.012, "height": 0.6, "offset": [0.3, 0.5, 0], "rotation": [0, 0, -0.4], "color": "#9CA3AF"}]}

# ── GANCHO: o avião na selva + o zero ──────────────────────────────────
S(s3d("gancho", 0, 1700, "selva", [host("chocado", "apontando")], sky="sunset", trans="cut", props=[CRASH],
      particles=[SMOKE(0)], note="Um zero derrubou um avião no Brasil."))
graphics.append({"kind": "stat", "startMs": 0, "endMs": 1700, "y": 0.2, "value": 0, "label": "UM ZERO DERRUBOU UM AVIÃO", "countMs": 1, "color": "primary"})
# ── 1989, dia de jogo ──────────────────────────────────────────────────
S(s3d("jogo", 1700, 4400, "estadio", [host("curioso", "andando")], sky="day", trans="whip", props=[RADIO_P], note="1989, dia de Brasil e Chile"))
graphics.append({"kind": "title_card", "startMs": 1750, "endMs": 4350, "y": 0.17, "title": "1989", "subtitle": "DIA DE BRASIL × CHILE", "color": "accent"})
if have(V737):
    S(broll("varig", 4400, 8150, V737, "[ VARIG · BOEING 737 ]", ((0.5, 0.5, 1.1), (0.55, 0.48, 1.35)), overlay=("curioso", "apontando")))
else:  # plano B: o avião em 3D no aeródromo
    S(s3d("varig", 4400, 8150, "aerodromo", [host("curioso", "apontando")], trans="whip", props=[plane("aviao_pista", (0.7, 0.45, -2.4), rot=-0.5, scale=0.9)]))
graphics.append({"kind": "stat", "startMs": 6650, "endMs": 8100, "y": 0.2, "value": 48, "suffix": " MIN", "label": "MARABÁ → BELÉM", "countMs": 600, "color": "accent"})
graphics.append({"kind": "title_card", "startMs": 4450, "endMs": 6550, "y": 0.17, "title": "VOO 254", "subtitle": "VARIG", "color": "primary"})
# ── o número ───────────────────────────────────────────────────────────
S(s3d("plano", 8150, 11550, "aerodromo", [host("curioso", "segurando")], trans="whip",
      labels=[sign("PLANO DE VOO  0270", pos=(0.6, 1.6, -0.4), size=(1.6, 0.5))], note="No plano de voo: zero, dois, sete, zero."))
for i, (w, at) in enumerate([("zero", 9196), ("dois", 9660), ("sete", 10187), ("zero", 10758)]):
    sfx.append({"id": "pop_in", "atMs": at, "volume": 0.6, "word": w})
S(s3d("decimal", 11550, 15300, "aviao", [host("curioso", "apontando")], trans="cut", start=(0.3, 1.5, 6.0), push=(0.35, 1.5, 5.7),
      labels=[sign("027,0", pos=(0.7, 1.55, -0.4), size=(1.2, 0.5), bg="#22C55E", fg="#0D1117")], note="O último zero era decimal. Vinte e sete graus: norte.", look=(0, 1.55, 0)))
graphics.append({"kind": "title_card", "startMs": 11650, "endMs": 15250, "y": 0.17, "title": "✔ 27° NORTE", "subtitle": "O CERTO: O ÚLTIMO ZERO ERA DECIMAL", "color": "secondary"})
sfx.append({"id": "ding_idea", "atMs": wt("decimal"), "volume": 0.7})
# ── o erro ─────────────────────────────────────────────────────────────
S(s3d("leu-270", 15300, 17950, "aviao", [host("desconfiado", "segurando")], trans="cut",
      labels=[sign("0270 → 270", pos=(0.6, 1.55, -0.4), size=(1.5, 0.5), bg="#EF4444", fg="#FFFFFF")], note="O comandante leu duzentos e setenta: oeste.", look=(0, 1.55, 0)))
graphics.append({"kind": "title_card", "startMs": 9300, "endMs": 11500, "y": 0.17, "title": "RUMO 0270", "subtitle": "O QUE ISSO QUER DIZER?", "color": "accent"})
graphics.append({"kind": "title_card", "startMs": 15400, "endMs": 17900, "y": 0.17, "title": "✘ 270° OESTE", "subtitle": "O QUE ELE LEU", "color": "primary"})
sfx.append({"id": "record_scratch", "atMs": wt("oeste"), "volume": 0.8})
S(s3d("copiou", 17950, 19600, "aviao", [host("curioso", "parado", x=-1.15, z=-1.0), {**COPILOTO(), "position": [1.0, 0, -1.0]}], trans="cut", start=(0, 1.2, 7.6), push=(0, 1.2, 7.3),
      note="O copiloto copiou.", look=(0, 1.55, 0)))
stamp(18150, 19550, "COPIOU", y=0.3)
# ── perdidos ───────────────────────────────────────────────────────────
S(s3d("descida", 19600, 21500, "selva", [], sky="night", trans="layer_wipe", props=[plane("aviao_desce", (1.8, 2.2, -2.2), rot=0.25, scale=0.8, move=((-1.0, 1.6, -2.2), 19600, 21500))], start=(0, 1.8, 6.6), push=(0, 1.8, 6.3), note="Na descida, nada de Belém."))
graphics.append({"kind": "title_card", "startMs": 19650, "endMs": 21450, "y": 0.17, "title": "CADÊ BELÉM?", "subtitle": "SÓ FLORESTA LÁ EMBAIXO", "color": "accent"})
S(s3d("sem-luz", 21500, 24150, "aviao", [host("suando_frio", "segurando")], sky="night", trans="cut", start=(0.2, 1.5, 5.8), push=(0.3, 1.5, 5.5),
      note="Ele pergunta à torre: a cidade está sem luz?", look=(0, 1.55, 0)))
graphics.append({"kind": "title_card", "startMs": 21550, "endMs": 24100, "y": 0.17, "title": "BELÉM SEM LUZ?", "subtitle": "O PILOTO PERGUNTA À TORRE", "color": "accent"})
S(s3d("torre", 24150, 26800, "aerodromo", [host("desconfiado", "apontando")], sky="night", trans="cut", labels=[sign("TORRE BELÉM", pos=(0.8, 1.8, -1.2), size=(1.4, 0.45), bg="#0F172A", fg="#F59E0B")], note="Sem radar, a torre não via onde ele estava."))
graphics.append({"kind": "title_card", "startMs": 24200, "endMs": 26750, "y": 0.17, "title": "TORRE DE BELÉM", "subtitle": "SEM RADAR: NÃO VIA O AVIÃO", "color": "accent"})
S(s3d("autoriza", 26800, 28250, "aerodromo", [host("chocado", "segurando", x=-0.8)], sky="night", trans="cut", note="E autoriza o pouso."))
stamp(26950, 28200, "PODE POUSAR", color="secondary", y=0.3, size=80)
# ── a queda ────────────────────────────────────────────────────────────
S(s3d("pane-seca", 28250, 29800, "selva", [], sky="night", trans="whip",
      props=[plane("aviao_voo", (1.8, 2.0, -2.0), rot=0.25, scale=0.8, move=((-0.6, 0.9, -2.0), 28300, 29800))],
      start=(0, 1.8, 6.6), push=(0, 1.7, 6.3), note="Acaba o combustível."))
graphics.append({"kind": "volume", "startMs": 28300, "endMs": 29750, "y": 0.14, "label": "COMBUSTÍVEL", "color": "#EF4444",
                 "keys": [{"atMs": 28300, "value": 3}, {"atMs": 29300, "value": 0}]})
S(s3d("pouso", 29800, 31100, "selva", [host("chocado", "caindo", x=-0.55)], sky="night", trans="cut", props=[CRASH],
      particles=[{"atMs": 29850, "kind": "dust", "position": [0.6, 0.2, -1.4], "count": 20, "scale": 0.8}, SMOKE(29900)], note="Pouso na selva."))
sfx.append({"id": "crash_car", "atMs": 29850, "volume": 0.8})
if have("amazonia_aerea_1.jpg"):
    S(broll("selva-real", 31100, 33550, "amazonia_aerea_1.jpg", "[ AMAZÔNIA ]", ((0.5, 0.5, 1.1), (0.5, 0.5, 1.3)), overlay=None))
else:
    S(s3d("selva-real", 31100, 33550, "selva", [host("suando_frio", "parado")], sky="day", trans="whip", props=[CRASH]))
graphics.append({"kind": "title_card", "startMs": 31150, "endMs": 33500, "y": 0.17, "title": "12 MORTOS", "subtitle": "42 SOBREVIVENTES", "color": "primary"})
S(s3d("caminhada", 33550, 36250, "selva", [host("suando_frio", "andando", facing="right")], sky="day", trans="layer_wipe",
      note="Quatro andam quarenta quilômetros pra pedir socorro."))
graphics.append({"kind": "stat", "startMs": 33650, "endMs": 36200, "y": 0.2, "value": 40, "suffix": " KM", "label": "4 SOBREVIVENTES A PÉ", "countMs": 900, "color": "accent"})
# ── a culpa ────────────────────────────────────────────────────────────
RADIO = {"type": "shape", "id": "radio", "position": [0.85, 0.75, -0.3], "color": "#7C2D12",
         "parts": [{"kind": "box", "size": [0.8, 0.5, 0.25]},
                   {"kind": "cylinder", "radiusTop": 0.14, "radiusBottom": 0.14, "height": 0.05, "offset": [-0.18, 0, 0.13], "rotation": [1.5708, 0, 0], "color": "#1F2937"},
                   {"kind": "box", "size": [0.25, 0.12, 0.04], "offset": [0.2, 0.08, 0.13], "color": "#F59E0B"},
                   {"kind": "cylinder", "radiusTop": 0.012, "radiusBottom": 0.012, "height": 0.6, "offset": [0.3, 0.5, 0], "rotation": [0, 0, -0.4], "color": "#9CA3AF"}]}
if have("radio_antigo_1.jpg"):
    S(broll("futebol", 36250, 39500, "radio_antigo_1.jpg", "[ RÁDIO · ANOS 80 ]", ((0.5, 0.5, 1.1), (0.5, 0.5, 1.3)), overlay=("desconfiado", "apontando")))
else:
    S(s3d("futebol", 36250, 39500, "estadio", [host("desconfiado", "apontando")], trans="cut", props=[RADIO]))
stamp(36450, 39450, "OUVIAM O JOGO?", y=0.3, size=76)
# ── LOOP ───────────────────────────────────────────────────────────────
S(s3d("culpado", 39500, 42700, "selva", [host("furioso", "apontando")], sky="sunset", trans="flash", props=[CRASH], particles=[SMOKE(39500)],
      note="O jogo era inocente. O culpado era um zero."))
graphics.append({"kind": "title_card", "startMs": 39550, "endMs": 41000, "y": 0.17, "title": "O JOGO: INOCENTE", "color": "secondary"})
graphics.append({"kind": "title_card", "startMs": 41100, "endMs": 42650, "y": 0.2, "title": "CULPADO: O ZERO", "color": "primary"})

for sc in scenes[1:]:
    sfx.append({"id": "camera_click" if sc["sceneType"] == "archival_broll" else "whoosh_fast", "atMs": sc["startMs"], "volume": 0.5})
sfx.append({"id": "tension_riser", "atMs": 26900, "volume": 0.6})
sfx.sort(key=lambda c: c["atMs"])

sb = {
    "slug": SLUG, "title": "Um zero derrubou esse avião",
    "format": "vertical", "fps": 30, "badge": "HISTORIA", "hostVariant": HOST, "brandWatermark": True,
    "arco": "cronologico", "moldura": "nenhuma", "formato": "curto", "durationMs": 42700,
    "audio": {"narration": f"{EP}/audio/narration.mp3", "captions": f"{EP}/audio/captions.json", "bgm": {"id": "bgm_mystery", "volume": 0.2}},
    "emphasis": [{"word": w, "color": c} for w, c in [("zero", "accent"), ("1989", "accent"), ("decimal", "accent"), ("norte", "accent"),
                                                        ("oeste", "primary"), ("luz", "accent"), ("radar", "primary"), ("doze", "primary"),
                                                        ("quilômetros", "accent"), ("futebol", "accent"), ("inocente", "accent")]],
    "graphics": graphics, "stamps": stamps, "scenes": scenes, "sfx": sfx,
}
json.dump(sb, open(f"{EP}/storyboard.json", "w"), ensure_ascii=False, indent=1)
print("cenas:", len(scenes), "· gráficos:", len(graphics), "· carimbos:", len(stamps), "· sfx:", len(sfx))
print("plano B:", [f for f in (V737, "amazonia_aerea_1.jpg", "radio_antigo_1.jpg") if not have(f)])
