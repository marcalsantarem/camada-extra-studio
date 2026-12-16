#!/usr/bin/env python3
"""Piloto torre-eiffel-antena (estrutura fim_primeiro, 25s): a Torre Eiffel ia ser desmontada em 1909 e foi salva por virar antena de rádio."""
import json, pathlib
HERE = pathlib.Path(__file__).parent
S = "episodes/torre-eiffel-antena"
B = f"{S}/broll"
def edison(t): return {"title": t, "author": "James H. White / Edison Manufacturing Co.", "source": "Internet Archive",
                       "license": "Domínio público", "url": "", "year": "1900"}
PANO = {**edison("Panorama of Eiffel Tower"), "url": "https://archive.org/details/silent-panorama-of-eiffel-tower"}
TROC = {**edison("Eiffel Tower from Trocadero Palace"), "url": "https://archive.org/details/silent-eiffel-tower-from-trocadero-palace"}
ELEV = {**edison("Scene from the Elevator Ascending Eiffel Tower"), "url": "https://archive.org/details/silent-scene-from-the-elevator-ascending-eiffel-tower"}
E = lambda *a: [{"atMs": t, "expression": e} for t, e in zip(a[::2], a[1::2])]
A = lambda *a: [{"atMs": t, "action": e} for t, e in zip(a[::2], a[1::2])]
M = lambda *a: [{"atMs": t, "movement": e} for t, e in zip(a[::2], a[1::2])]
def host(pos, ex, mv, **kw):
    return {"id": kw.pop("id", "host"), "species": "host", "hostVariant": "cientista", "position": pos, "facing": kw.pop("facing", "camera"),
            "scale": kw.pop("scale", 1.0), "expressions": ex, "movements": mv, **kw}
def npc(id, pos, color, ex, ac, **kw):
    return {"id": id, "species": "stickbean", "position": pos, "bodyColor": color, "facing": kw.pop("facing", "camera"), "expressions": ex, "actions": ac, **kw}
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

FERRO = "#7A4E2D"
def torre(x=0.0, z=-3.0, s=1.0, antena=False):
    """Torre Eiffel estilizada em blocos (base larga, 1º andar, corpo afunilado, agulha)."""
    p = lambda id, shape, y, size, c=FERRO: {"type": "block", "id": f"{id}", "shape": shape, "position": [x, y * s, z], "size": [v * s for v in size], "color": c}
    out = [p("t_base", "cone", 1.0, [2.6, 2.0, 2.6]), p("t_and1", "box", 2.05, [1.5, 0.14, 1.5]),
           p("t_corpo", "cone", 3.3, [1.1, 2.6, 1.1]), p("t_and2", "box", 3.1, [0.75, 0.1, 0.75]),
           p("t_topo", "box", 4.62, [0.26, 0.22, 0.26])]
    if antena:
        out += [p("t_antena", "cylinder", 5.15, [0.05, 0.9, 0.05], "#D1D5DB"), p("t_luz", "sphere", 5.62, [0.16, 0.16, 0.16], "#EF4444")]
    return out
SOLDADO = lambda id, pos, ex, ac: npc(id, pos, "#E5E7EB", ex, ac, accessories=["quepe"], outfit="uniforme", outfitColor="#4B5320", scale=0.85)

sc = []
# 1 o fim primeiro: a torre real... que era pra ter sido desmontada
sc.append(br("abre", 0, 3000, "torre_sobe", PANO, "[ PARIS · 1900 ]", "Essa torre era pra ter sido desmontada.",
  KB(0.5, 0.45, 1.1, 1.35), hl=[{"atMs": 600, "rect": [0.22, 0.05, 0.56, 0.9], "color": "primary", "style": "circle"}],
  hostOverlay={"corner": "bottom-left", "hostVariant": "cientista", "movement": "apontando", "expression": "chocado", "display": "sprite", "scale": 0.85}))
# 2 nasceu em 1889
sc.append(d3("nasce", 3000, 5400, "field", "A Torre Eiffel nasceu em 1889 com prazo de validade:", transitionIn="whip",
  camera=[cam(3000, [0, 1.8, 7.5], [0, 2.0, -2.5], 50), cam(4100, [0.6, 1.6, 6.4], [0, 1.8, -2.5], 48, "whip"), cam(5400, [0.6, 1.6, 6.1], [0, 1.8, -2.5], 48, "linear")],
  props=torre(), particles=[{"atMs": 4100, "kind": "sparkle", "position": [0, 3.5, -3], "count": 30}],
  characters=[host([1.0, 0, 0.6], E(3000, "curioso"), M(3000, "andando", 4100, "apontando"), facing="left")]))
# 3 prazo de validade: vinte anos (o contrato suando frio)
sc.append(d3("prazo", 5400, 8200, "stage", "prazo de validade: vinte anos.", transitionIn="cut",
  camera=[cam(5400, [0, 1.5, 5.8], [0, 1.45, 0]), cam(6846, [0.2, 1.5, 5.0], [0, 1.45, 0], 44, "whip"), cam(8200, [0.2, 1.5, 4.8], [0, 1.45, 0], 44, "linear")],
  props=[fp("contrato", "paper", [0.6, 0, -0.2], "#F4EFE6", E(5400, "neutro", 6846, "suando_frio"), scale=0.9)],
  characters=[host([-0.2, 0, 0.2], E(5400, "desconfiado", 6846, "suando_frio"), M(5400, "segurando"), facing="right")]))
# 4 1909: podia virar sucata
sc.append(d3("sucata", 8200, 11400, "field", "Em 1909, podia virar sucata.", transitionIn="whip", sky="storm",
  camera=[cam(8200, [0, 1.6, 7.0], [0, 1.9, -2.5], 50), cam(10328, [0.4, 1.3, 5.6], [0, 1.4, -1.0], 48, "whip"), cam(11400, [0.4, 1.3, 5.3], [0, 1.4, -1.0], 48, "linear")],
  props=torre(), particles=[{"atMs": 10328, "kind": "dust", "position": [0, 0.3, -2.4], "count": 40}],
  characters=[host([0.9, 0, 0.4], E(8200, "suando_frio", 10328, "chocado"), M(8200, "parado", 10328, "em_panico"))]))
# 5 Gustave Eiffel achou a saída (Paris de verdade, 1900)
sc.append(br("saida", 11400, 13300, "trocadero", TROC, "[ VISTA DO TROCADÉRO · 1900 ]", "Gustave Eiffel achou a saída:",
  KB(0.4, 0.3, 1.2, 1.45), hl=[{"atMs": 12672, "rect": [0.22, 0.0, 0.4, 0.45], "color": "accent", "style": "lens"}]))
# 6 transformou a torre numa antena gigante de rádio
sc.append(d3("antena", 13300, 16400, "field", "transformou a torre numa antena gigante de rádio.", transitionIn="flash", sky="sunset",
  camera=[cam(13300, [0, 2.2, 8.0], [0, 2.6, -2.5], 52), cam(14513, [0.3, 4.6, 3.6], [0, 4.9, -3.0], 44, "whip"), cam(16400, [0.3, 4.6, 3.3], [0, 4.9, -3.0], 44, "linear")],
  props=torre(antena=True), particles=[{"atMs": 14513, "kind": "sparkle", "position": [0, 5.6, -3], "count": 50, "scale": 0.7},
                                       {"atMs": 15417, "kind": "sparkle", "position": [0, 5.6, -3], "count": 40, "scale": 0.8}]))
# 7 o exército adorou
sc.append(d3("exercito", 16400, 18300, "field", "O exército adorou.", transitionIn="whip", sky="sunset",
  camera=[cam(16400, [0, 1.5, 5.6], [0, 1.25, 0], 46), cam(18300, [0, 1.45, 5.0], [0, 1.25, 0], 46, "linear")],
  props=torre(z=-5.0, antena=True),
  characters=[SOLDADO("s1", [-0.6, 0, 0], E(16400, "olhar_fixo", 17225, "sorrindo"), A(16400, "idle", 17225, "cheer")),
              SOLDADO("s2", [0.6, 0, 0], E(16400, "olhar_fixo", 17225, "sorrindo"), A(16400, "idle", 17225, "cheer"))]))
# 8 resultado: mais setenta anos
sc.append(d3("setenta", 18300, 21300, "stage", "Resultado: mais setenta anos de vida.", transitionIn="zoom",
  camera=[cam(18300, [0, 1.45, 5.0], [0, 1.35, 0]), cam(21300, [0, 1.45, 4.4], [0, 1.35, 0], 44, "linear")],
  characters=[host([0, 0, 0], E(18300, "curioso", 19435, "chocado"), M(18300, "parado", 19435, "pulando"))]))
# 9 o maior símbolo de Paris (a multidão de 1900 sob a torre)
sc.append(br("simbolo", 21300, 24100, "multidao", PANO, "[ EXPOSIÇÃO DE PARIS · 1900 ]", "Quem salvou o maior símbolo de Paris?",
  KB(0.5, 0.4, 1.1, 1.3),
  hostOverlay={"corner": "bottom-left", "hostVariant": "cientista", "movement": "parado", "expression": "desconfiado", "display": "sprite", "scale": 0.85}))
# 10 uma antena (loop: volta à torre)
sc.append(d3("fim", 24100, 26900, "field", "Uma antena.", transitionIn="flash", sky="sunset",
  camera=[cam(24100, [0, 2.6, 9.0], [0, 3.1, -2.5], 52), cam(26900, [0, 2.6, 8.4], [0, 3.1, -2.5], 52, "linear")],
  props=torre(antena=True), particles=[{"atMs": 24379, "kind": "sparkle", "position": [0, 5.6, -3], "count": 40, "scale": 0.7}],
  labels=[glow("UMA ANTENA", [1.3, 5.6, -3.0], [1.6, 0.34], "#EF4444")],
  characters=[host([1.1, 0, 1.6], E(24100, "curioso"), M(24100, "apontando"), facing="left")]))

graphics = [
  {"kind": "title_card", "startMs": 4100, "endMs": 5350, "title": "1889", "subtitle": "EXPOSIÇÃO UNIVERSAL", "y": 0.2, "color": "secondary"},
  {"kind": "stat", "startMs": 6846, "endMs": 8150, "value": 20, "suffix": " ANOS", "label": "PRAZO DA CONCESSÃO", "countMs": 400, "y": 0.25, "color": "accent"},
  {"kind": "title_card", "startMs": 8319, "endMs": 11350, "title": "1909", "subtitle": "FIM DO PRAZO", "y": 0.2, "color": "primary"},
  {"kind": "flow_nodes", "startMs": 13386, "endMs": 16350, "y": 0.2, "title": "O PLANO DE EIFFEL", "accentColor": "secondary",
   "nodes": [{"label": "TORRE", "atMs": 13386}, {"label": "ANTENA", "atMs": 14513}, {"label": "RÁDIO", "atMs": 15417}]},
  {"kind": "before_after", "startMs": 18364, "endMs": 21250, "y": 0.2, "title": "CONCESSÃO", "switchAtMs": 19435,
   "before": {"label": "1909", "value": "DESMONTAR", "color": "#EF4444"}, "after": {"label": "1910", "value": "+70 ANOS", "color": "#22C55E"}},
]
stamps = [{"atMs": 1617, "toMs": 2980, "text": "DESMONTAR", "color": "primary", "x": 0.5, "y": 0.56, "rotation": -8, "size": 88},
          {"atMs": 10328, "toMs": 11380, "text": "SUCATA?", "color": "primary", "x": 0.5, "y": 0.4, "rotation": 6, "size": 96},
          {"atMs": 17225, "toMs": 18280, "text": "APROVADO", "color": "accent", "x": 0.5, "y": 0.3, "rotation": -6, "size": 88}]
sfx = [
  {"id": "camera_click", "atMs": 0, "volume": 0.5},
  {"id": "stamp_hit", "atMs": 1617, "volume": 0.85, "word": "desmontada"},
  {"id": "whoosh_fast", "atMs": 2960, "volume": 0.5}, {"id": "ding_idea", "atMs": 4100, "volume": 0.45, "word": "1889"},
  {"id": "pop_in", "atMs": 5641, "volume": 0.5, "word": "prazo"}, {"id": "sweat_drop", "atMs": 6846, "volume": 0.6, "word": "vinte"},
  {"id": "whoosh_heavy", "atMs": 8160, "volume": 0.5}, {"id": "sub_bass_drop", "atMs": 8319, "volume": 0.5, "word": "1909"},
  {"id": "metal_clang", "atMs": 10328, "volume": 0.6, "word": "sucata"},
  {"id": "camera_click", "atMs": 11380, "volume": 0.6}, {"id": "ding_idea", "atMs": 12728, "volume": 0.45, "word": "saída"},
  {"id": "whoosh_fast", "atMs": 13280, "volume": 0.5}, {"id": "tension_riser", "atMs": 13400, "volume": 0.35},
  {"id": "pop_in", "atMs": 14513, "volume": 0.55, "word": "antena"}, {"id": "pop_in", "atMs": 15417, "volume": 0.5, "word": "rádio"},
  {"id": "whoosh_fast", "atMs": 16380, "volume": 0.45}, {"id": "stamp_hit", "atMs": 17225, "volume": 0.8, "word": "adorou"},
  {"id": "cash_register", "atMs": 19435, "volume": 0.55, "word": "setenta"},
  {"id": "camera_click", "atMs": 21280, "volume": 0.6}, {"id": "record_scratch", "atMs": 21645, "volume": 0.45, "word": "salvou"},
  {"id": "whoosh_heavy", "atMs": 24080, "volume": 0.5}, {"id": "vine_boom_soft", "atMs": 24379, "volume": 0.6, "word": "antena"},
]
sb = {"slug": "torre-eiffel-antena", "title": "A Torre Eiffel ia virar sucata (piloto)", "badge": "HISTORIA", "estrutura": "fim_primeiro",
      "hostVariant": "cientista", "brandWatermark": True, "brandOutro": {"durationMs": 1200, "tagline": "@camadaextratv"}, "durationMs": 26900,
      "audio": {"narration": f"{S}/audio/narration.mp3", "captions": f"{S}/audio/captions.json", "bgm": {"id": "bgm_quirky", "volume": 0.18}},
      "emphasis": [{"word": w, "color": c} for w, c in [("desmontada", "primary"), ("eiffel", "accent"), ("1889", "accent"), ("validade", "primary"),
                   ("vinte", "accent"), ("1909", "primary"), ("sucata", "primary"), ("antena", "primary"), ("rádio", "accent"),
                   ("exército", "accent"), ("setenta", "primary"), ("paris", "accent")]],
      "stamps": stamps, "graphics": graphics, "scenes": sc, "sfx": sfx}
(HERE / "storyboard.json").write_text(json.dumps(sb, ensure_ascii=False, indent=1))
print("ok", len(sc), "cenas")
