#!/usr/bin/env python3
"""Piloto santos-dumont-14bis v2 (estrutura transmissao): Wright × Santos Dumont narrado como jogo, com o explicador aviador."""
import json, pathlib
HERE = pathlib.Path(__file__).parent
S = "episodes/santos-dumont-14bis"
B = f"{S}/broll"

WRIGHT = {"title": "Wright Brothers' Flight, 1909 (filme)", "author": "U.S. Army Signal Corps / National Archives (ID 2038)", "source": "Internet Archive",
          "license": "Domínio público (governo dos EUA)", "url": "https://archive.org/details/WrightBrothersFlight1909", "year": "1909"}
SD1901 = {"title": "Santos Dumont Explaining His Air Ship to the Hon. C. S. Rolls (filme)", "author": "Acervo do Museu Paulista da USP", "source": "Internet Archive",
          "license": "Domínio público", "url": "https://archive.org/details/explaininghisairshiptothehon.c.s.rollsacervodomuseupaulistadausp", "year": "1901"}
FOTO = {"title": "Santos Dumont voa em seu 14-bis - Campo de Bagatelle", "author": "José Rosael/Hélio Nobre/Museu Paulista da USP", "source": "Wikimedia Commons",
        "license": "Domínio público", "url": "https://commons.wikimedia.org/wiki/File:Santos_Dumont_voa_em_seu_14-bis_-_Campo_de_Bagatelle_(cropped).jpg", "year": "1906"}

E = lambda *a: [{"atMs": t, "expression": e} for t, e in zip(a[::2], a[1::2])]
A = lambda *a: [{"atMs": t, "action": e} for t, e in zip(a[::2], a[1::2])]
M = lambda *a: [{"atMs": t, "movement": e} for t, e in zip(a[::2], a[1::2])]
def host(pos, ex, mv, **kw):
    return {"id": kw.pop("id", "host"), "species": "host", "hostVariant": "aviador", "position": pos, "facing": kw.pop("facing", "camera"),
            "scale": kw.pop("scale", 1.0), "expressions": ex, "movements": mv, **kw}
def npc(id, pos, color, ex, ac, **kw):
    return {"id": id, "species": "stickbean", "position": pos, "bodyColor": color, "facing": kw.pop("facing", "camera"), "expressions": ex, "actions": ac, **kw}
wright = lambda id, pos, ex, ac, **kw: npc(id, pos, "#E5E7EB", ex, ac, accessories=["chapeu_coco"], outfit="colete", outfitColor="#374151", scale=0.9, **kw)
juiz = lambda id, pos, ex, ac, **kw: npc(id, pos, "#F4EFE6", ex, ac, accessories=["cartola", "bigode"], outfit="gravata", outfitColor="#111827", scale=0.9, **kw)
def fp(id, kind, pos, color, ex, **kw):
    if kind == "airplane": kw.setdefault("rotationY", -0.75)
    return {"type": "face_prop", "id": id, "kind": kind, "position": pos, "color": color, "expressions": ex, **kw}
cam = lambda t, p, l, fov=45, ease="inOut": {"atMs": t, "position": p, "lookAt": l, "fov": fov, "ease": ease}
lbl = lambda text, pos, size, **kw: {"text": text, "position": pos, "size": size, **kw}
glow = lambda text, pos, size, c="#F59E0B", **kw: lbl(text, pos, size, bg="#0D1117", fg=c, border=c, glow=True, font="mono", **kw)
OLD = {"saturation": -0.25, "contrast": 0.12, "vignette": 0.6, "bloom": 0.6}
STAGE_Y = 0.5  # o cenário "stage" é um palco de 0,5 m
def _up(v, dy): return [v[0], v[1] + dy, v[2]]
def d3(id, t0, t1, setting, note, camera, sky="day", **kw):
    if setting == "stage":
        camera = [{**k, "position": _up(k["position"], STAGE_Y), "lookAt": _up(k["lookAt"], STAGE_Y)} for k in camera]
        for key in ("characters", "props", "labels", "particles", "models"):
            for it in kw.get(key, []):
                it["position"] = _up(it["position"], STAGE_Y)
                if "moveTo" in it: it["moveTo"] = _up(it["moveTo"], STAGE_Y)
    return {"id": id, "sceneType": "three_3d", "startMs": t0, "endMs": t1, "setting": setting, "note": note,
            "sky": [{"atMs": t0, "preset": sky}], "camera": camera, **kw}
def br(id, t0, t1, clip, credit, label, note, kb, hl=(), video=True, **kw):
    d = {"id": id, "sceneType": "archival_broll", "startMs": t0, "endMs": t1, "note": note, "image": f"{B}/{clip}.jpg",
         "credit": credit, "label": label, "kenBurns": kb, "highlights": list(hl), **kw}
    if video: d["video"] = {"src": f"{B}/{clip}.mp4", "fromSec": 0}
    return d
KB = lambda x=0.5, y=0.5, s0=1.15, s1=1.35: {"from": {"x": x, "y": y, "scale": s0}, "to": {"x": x, "y": y, "scale": s1}}
# trilho de lançamento dos Wright (1903): viga de madeira comprida no chão
TRILHO = {"type": "block", "id": "trilho", "shape": "box", "position": [0, 0.06, 0.4], "size": [4.2, 0.12, 0.16], "color": "#8A5A30"}

sc = []
# 1 abertura: o explicador anuncia a disputa
sc.append(d3("abertura", 0, 3800, "stage", "Quem inventou o avião? Essa disputa tem placar.",
  camera=[cam(0, [0, 1.5, 6.0], [0, 1.35, 0]), cam(1985, [0.2, 1.45, 4.8], [0, 1.35, 0], 44, "whip"), cam(3800, [0.2, 1.45, 4.6], [0, 1.35, 0], 44, "linear")],
  props=[fp("aviao", "airplane", [0.5, 0.9, -0.5], "#F4EFE6", E(0, "pensativo", 1985, "chocado"), scale=0.6)],
  characters=[host([-0.4, 0, 0.2], E(0, "curioso"), M(0, "parado", 1985, "apontando"), facing="right")]))
# 2 primeiro tempo: Kitty Hawk 1903 (os Wright e o trilho)
sc.append(d3("tempo1", 3800, 7400, "field", "Primeiro tempo: Estados Unidos, 1903.", transitionIn="whip", look=OLD,
  camera=[cam(3800, [0, 1.6, 7.4], [0, 1.0, 0]), cam(5655, [0.3, 1.4, 6.2], [0, 0.9, 0], 44, "whip"), cam(7400, [0.3, 1.4, 6.0], [0, 0.9, 0], 44, "linear")],
  props=[TRILHO, fp("flyer", "airplane", [-1.2, 0.12, 0.4], "#E9D8B4", E(3800, "neutro"), scale=0.55)],
  characters=[wright("wilbur", [-0.55, 0, -0.5], E(3800, "pensativo"), A(3800, "idle")), wright("orville", [0.6, 0, -0.5], E(3800, "sorrindo"), A(3800, "point"), facing="left")]))
# 3 voam primeiro: ponto pra eles
sc.append(d3("voam", 7400, 10800, "field", "Os irmãos Wright voam primeiro. Ponto pra eles.", transitionIn="cut", look=OLD,
  camera=[cam(7400, [0, 1.5, 6.4], [0, 1.3, 0], 46), cam(9336, [0.4, 1.7, 5.6], [0.6, 1.5, 0], 45, "whip"), cam(10800, [0.4, 1.7, 5.4], [0.6, 1.5, 0], 45, "linear")],
  props=[TRILHO, fp("flyer", "airplane", [-1.4, 0.12, 0.4], "#E9D8B4", E(7400, "neutro", 8106, "sorrindo"), scale=0.55, moveTo=[1.2, 1.3, 0.4], moveFromMs=7900, moveToMs=9600)],
  characters=[wright("wilbur", [-0.7, 0, -0.6], E(7400, "olhar_fixo", 8304, "sorrindo"), A(7400, "idle", 8304, "cheer")),
              wright("orville", [0.5, 0, -0.6], E(7400, "olhar_fixo", 8304, "sorrindo"), A(7400, "idle", 8304, "cheer"))]))
# 4 quase sem testemunhas, decolando de um trilho
sc.append(d3("trilho", 10800, 13950, "field", "Mas quase sem testemunhas, e decolando de um trilho.", transitionIn="whip", look=OLD,
  camera=[cam(10800, [0, 2.6, 9.0], [0, 1.0, -1.0], 48), cam(12441, [1.2, 0.55, 2.6], [0, 0.15, 0.4], 44, "whip"), cam(13950, [1.0, 0.55, 2.4], [-0.2, 0.15, 0.4], 44, "linear")],
  props=[TRILHO, fp("flyer", "airplane", [-0.3, 0.12, 0.4], "#E9D8B4", E(10800, "suando_frio"), scale=0.42)],
  characters=[npc(f"t{i}", [x, 0, -2.6], c, E(10800, "neutro"), A(10800, "idle"), scale=0.7)
              for i, (x, c) in enumerate([(-1.6, "#9CA3AF"), (-0.8, "#A8A29E"), (0.0, "#9CA3AF"), (0.8, "#D6D3D1"), (1.6, "#A8A29E")])]))
# 5 depois: a cartela do filme oficial (torre com peso)
sc.append(br("cartela", 13950, 15450, "wright_cartela", WRIGHT, "[ FILME OFICIAL · EUA · 1909 ]", "Depois, usavam",
  KB(0.5, 0.5, 1.15, 1.25), hl=[{"atMs": 14150, "rect": [0.12, 0.25, 0.76, 0.32], "color": "accent", "style": "lens"}],
  hostOverlay={"corner": "bottom-left", "hostVariant": "aviador", "movement": "apontando", "expression": "curioso", "display": "sprite", "scale": 0.75}))
# 6 a torre-catapulta de verdade
sc.append(br("torre", 15450, 17600, "wright_torre", WRIGHT, "[ FORT MYER, EUA · 1909 ]", "até uma torre com peso pra lançar o avião.",
  KB(0.32, 0.45, 1.2, 1.45), hl=[{"atMs": 15520, "rect": [0.18, 0.0, 0.3, 0.75], "color": "primary", "style": "circle", "label": "TORRE + PESO"}]))
# 7 segundo tempo
sc.append(d3("tempo2", 17600, 19300, "stage", "Segundo tempo:", transitionIn="flash",
  camera=[cam(17600, [0, 1.5, 5.6], [0, 1.35, 0]), cam(19300, [0, 1.5, 5.0], [0, 1.35, 0], 44, "linear")],
  characters=[host([0, 0, 0], E(17600, "curioso"), M(17600, "correndo"), facing="right")]))
# 8 Paris: o próprio Santos Dumont em filme (1901)
sc.append(br("sd1901", 19300, 21900, "sd1901", SD1901, "[ SANTOS DUMONT · PARIS · 1901 ]", "Paris, 1906. Santos Dumont",
  KB(0.4, 0.45, 1.1, 1.3)))
# 9 decola sozinho, sobre rodas, na frente da multidão e dos juízes
crowd = [npc(f"c{i}", [x, 0, z], c, E(21900, "olhar_fixo", 22064, "chocado", 24028, "sorrindo"), A(21900, "idle", 24028, "cheer"), scale=0.8)
         for i, (x, z, c) in enumerate([(-1.7, -2.2, "#60A5FA"), (-0.9, -2.6, "#F472B6"), (0.9, -2.6, "#34D399"), (1.7, -2.2, "#FBBF24")])]
sc.append(d3("decola", 21900, 25700, "field", "decola sozinho, sobre rodas, na frente de uma multidão e de juízes.", transitionIn="whip", look=OLD,
  camera=[cam(21900, [0, 1.2, 5.6], [0, 1.0, 0], 46), cam(24028, [0, 1.8, 7.4], [0, 1.15, -1.2], 48, "whip"), cam(25700, [0, 1.8, 7.0], [0, 1.15, -1.2], 48, "linear")],
  props=[fp("14bis", "airplane", [-1.0, 0, 0.8], "#F4EFE6", E(21900, "olhar_fixo", 22064, "sorrindo"), scale=0.6, moveTo=[0.9, 1.9, 0.0], moveFromMs=22100, moveToMs=24500)],
  labels=[glow("BAGATELLE · 1906", [0, 3.1, -3.4], [2.2, 0.4])],
  characters=crowd + [juiz("juiz1", [-0.4, 0, -3.0], E(21900, "desconfiado", 24634, "chocado"), A(21900, "idle", 24634, "point")),
                      juiz("juiz2", [0.4, 0, -3.0], E(21900, "desconfiado", 24634, "sorrindo"), A(21900, "idle"))]))
# 10 a foto real: 220 m, primeiro recorde oficial
sc.append(br("foto", 25700, 28900, "voo14bis_1", FOTO, "[ BAGATELLE, PARIS · 1906 ]", "Duzentos e vinte metros: o primeiro recorde oficial da aviação.",
  KB(0.5, 0.45, 1.05, 1.3), video=False,
  hl=[{"atMs": 25850, "rect": [0.22, 0.22, 0.52, 0.38], "color": "primary", "style": "circle", "label": "14-BIS NO AR"}],
  hostOverlay={"corner": "bottom-left", "hostVariant": "aviador", "movement": "apontando", "expression": "chocado",
               "movements": [{"atMs": 25700, "movement": "apontando"}, {"atMs": 27947, "movement": "pulando"}], "display": "sprite", "scale": 0.9}))
# 11 empate? depende de onde você assiste
sc.append(d3("empate", 28900, 32800, "stage", "Empate? Depende de onde você assiste.", transitionIn="zoom",
  camera=[cam(28900, [0, 1.5, 5.4], [0, 1.4, 0]), cam(30784, [0.1, 1.5, 4.6], [0, 1.4, 0], 44, "whip"), cam(32800, [0.1, 1.5, 4.4], [0, 1.4, 0], 44, "linear")],
  characters=[host([0, 0, 0], E(28900, "desconfiado"), M(28900, "parado", 30784, "segurando"))]))
# 12 aqui, o pai da aviação é brasileiro
sc.append(d3("final", 32800, 36700, "field", "Aqui, o pai da aviação é brasileiro.", transitionIn="flash", sky="sunset",
  camera=[cam(32800, [0, 1.5, 6.2], [0, 1.35, 0], 46), cam(34376, [0.1, 1.45, 5.0], [0, 1.35, 0], 44, "whip"), cam(36700, [0.1, 1.45, 4.8], [0, 1.35, 0], 44, "linear")],
  props=[fp("14bis", "airplane", [0.9, 0, -0.8], "#F4EFE6", E(32800, "sorrindo"), scale=0.45)],
  labels=[glow("PAI DA AVIAÇÃO", [0, 2.55, -1.8], [2.0, 0.38], "#22C55E")],
  characters=[host([-0.3, 0, 0], E(32800, "curioso"), M(32800, "apontando", 34376, "pulando"))]))

graphics = [
  {"kind": "title_card", "startMs": 3820, "endMs": 7300, "title": "1º TEMPO", "subtitle": "EUA · 1903", "y": 0.2, "color": "secondary"},
  {"kind": "stat", "startMs": 11628, "endMs": 12900, "value": 5, "label": "TESTEMUNHAS", "countMs": 400, "y": 0.2, "color": "accent"},
  {"kind": "callout", "startMs": 13050, "endMs": 13900, "text": "TRILHO", "x": 0.5, "targetY": 0.6, "y": 0.3, "side": "right"},
  {"kind": "title_card", "startMs": 17669, "endMs": 19250, "title": "2º TEMPO", "subtitle": "PARIS · 1906", "y": 0.22, "color": "primary"},
  {"kind": "before_after", "startMs": 22064, "endMs": 25650, "y": 0.22, "title": "DECOLAGEM", "switchAtMs": 22898,
   "before": {"label": "1903", "value": "TRILHO", "color": "#06B6D4"}, "after": {"label": "1906", "value": "RODAS PRÓPRIAS", "color": "#EF4444"}},
  {"kind": "stat", "startMs": 25824, "endMs": 27500, "value": 220, "suffix": " m", "label": "EM VOO · 12/11/1906", "countMs": 700, "y": 0.58, "color": "primary"},
  {"kind": "before_after", "startMs": 30784, "endMs": 32750, "y": 0.22, "title": "QUEM INVENTOU?", "switchAtMs": 31816,
   "before": {"label": "NOS EUA", "value": "WRIGHT", "color": "#06B6D4"}, "after": {"label": "NO BRASIL", "value": "SANTOS DUMONT", "color": "#EF4444"}},
]
stamps = [{"atMs": 27570, "toMs": 28880, "text": "RECORDE\nOFICIAL", "color": "accent", "x": 0.55, "y": 0.56, "rotation": -8, "size": 92}]
scoreboard = {"left": "WRIGHT", "right": "SANTOS DUMONT", "leftColor": "#06B6D4", "rightColor": "#EF4444", "fromMs": 2798, "toMs": 35450, "live": True,
  "keys": [{"atMs": 2798, "left": 0, "right": 0, "caption": "PRÉ-JOGO"},
           {"atMs": 3820, "left": 0, "right": 0, "caption": "1º TEMPO"},
           {"atMs": 9336, "left": 1, "right": 0, "caption": "1º A VOAR"},
           {"atMs": 17669, "left": 1, "right": 0, "caption": "2º TEMPO"},
           {"atMs": 27947, "left": 1, "right": 1, "caption": "1º RECORDE OFICIAL"},
           {"atMs": 29584, "left": 1, "right": 1, "caption": "EMPATE?"},
           {"atMs": 34376, "left": 1, "right": 1, "caption": "FIM DE JOGO · AQUI: SANTOS DUMONT", "final": True}]}
sfx = [
  {"id": "pop_in", "atMs": 934, "volume": 0.55, "word": "avião"},
  {"id": "whoosh_fast", "atMs": 1950, "volume": 0.5},
  {"id": "pop_in", "atMs": 2798, "volume": 0.6, "word": "placar"},
  {"id": "whoosh_heavy", "atMs": 3760, "volume": 0.5}, {"id": "ding_idea", "atMs": 3820, "volume": 0.45, "word": "Primeiro"},
  {"id": "whoosh_fast", "atMs": 5620, "volume": 0.45},
  {"id": "slide_whistle_up", "atMs": 8106, "volume": 0.45, "word": "voam"},
  {"id": "cash_register", "atMs": 9336, "volume": 0.6, "word": "Ponto"}, {"id": "crowd_gasp", "atMs": 9500, "volume": 0.3},
  {"id": "whoosh_fast", "atMs": 10760, "volume": 0.45}, {"id": "pop_in", "atMs": 11628, "volume": 0.5, "word": "testemunhas"},
  {"id": "whoosh_fast", "atMs": 12400, "volume": 0.45}, {"id": "wood_splinter", "atMs": 13116, "volume": 0.4, "word": "trilho"},
  {"id": "camera_click", "atMs": 13920, "volume": 0.6},
  {"id": "camera_click", "atMs": 15430, "volume": 0.6}, {"id": "metal_clang", "atMs": 15923, "volume": 0.5, "word": "peso"},
  {"id": "whoosh_heavy", "atMs": 17560, "volume": 0.5}, {"id": "sub_bass_drop", "atMs": 17669, "volume": 0.5, "word": "Segundo"},
  {"id": "camera_click", "atMs": 19280, "volume": 0.6}, {"id": "pop_in", "atMs": 21122, "volume": 0.5, "word": "Santos"},
  {"id": "whoosh_fast", "atMs": 21860, "volume": 0.5}, {"id": "slide_whistle_up", "atMs": 22064, "volume": 0.5, "word": "sozinho"},
  {"id": "pop_in", "atMs": 22898, "volume": 0.5, "word": "rodas"}, {"id": "crowd_gasp", "atMs": 24028, "volume": 0.45, "word": "multidão"},
  {"id": "camera_click", "atMs": 25680, "volume": 0.6}, {"id": "cash_tick", "atMs": 25900, "volume": 0.45}, {"id": "cash_tick", "atMs": 26200, "volume": 0.4},
  {"id": "stamp_hit", "atMs": 27570, "volume": 0.85, "word": "recorde"}, {"id": "cash_register", "atMs": 27947, "volume": 0.55, "word": "oficial"},
  {"id": "record_scratch", "atMs": 29584, "volume": 0.55, "word": "Empate"},
  {"id": "whoosh_fast", "atMs": 30750, "volume": 0.45}, {"id": "ding_idea", "atMs": 31816, "volume": 0.45, "word": "assiste"},
  {"id": "whoosh_heavy", "atMs": 32760, "volume": 0.5}, {"id": "vine_boom_soft", "atMs": 34376, "volume": 0.6, "word": "brasileiro"},
  {"id": "crowd_gasp", "atMs": 34500, "volume": 0.35},
]
sb = {"slug": "santos-dumont-14bis", "title": "Wright × Santos Dumont: quem inventou o avião? (piloto v2)", "badge": "HISTORIA", "estrutura": "transmissao",
      "hostVariant": "aviador", "brandWatermark": True, "brandOutro": {"durationMs": 1200, "tagline": "@camadaextratv"}, "durationMs": 36700,
      "audio": {"narration": f"{S}/audio/narration.mp3", "captions": f"{S}/audio/captions.json", "bgm": {"id": "bgm_quirky", "volume": 0.18}},
      "emphasis": [{"word": w, "color": c} for w, c in [("avião", "primary"), ("placar", "accent"), ("wright", "accent"), ("ponto", "primary"),
                   ("testemunhas", "accent"), ("trilho", "primary"), ("torre", "accent"), ("peso", "primary"), ("paris", "accent"),
                   ("santos", "primary"), ("dumont", "primary"), ("sozinho", "accent"), ("rodas", "primary"), ("juízes", "accent"),
                   ("vinte", "primary"), ("recorde", "accent"), ("empate", "primary"), ("brasileiro", "primary")]],
      "scoreboard": scoreboard, "stamps": stamps, "graphics": graphics, "scenes": sc, "sfx": sfx}
(HERE / "storyboard.json").write_text(json.dumps(sb, ensure_ascii=False, indent=1))
print("ok", len(sc), "cenas")
