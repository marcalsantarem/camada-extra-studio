#!/usr/bin/env python3
"""Storyboard do piloto projeto-pombo (estrutura prova_primeiro): abre no filme real, reconstrói em 3D, fecha no filme."""
import json, pathlib
HERE = pathlib.Path(__file__).parent
S = "episodes/projeto-pombo"
CREDIT = {"title": "B.F. Skinner - Project Orcon (filme)", "author": "Naval Research Laboratory (EUA)", "source": "Internet Archive",
          "license": "Domínio público (obra do governo dos EUA)", "url": "https://archive.org/details/bf-skinner-project-orcon", "year": "c. 1948–1953"}
E = lambda *a: [{"atMs": t, "expression": e} for t, e in zip(a[::2], a[1::2])]
A = lambda *a: [{"atMs": t, "action": e} for t, e in zip(a[::2], a[1::2])]
def ch(id, pos, color, ex, ac, **kw):
    return {"id": id, "position": pos, "bodyColor": color, "facing": "camera", "expressions": ex, "actions": ac, **kw}
skinner = lambda pos, ex, ac, **kw: ch("skinner", pos, "#E5E7EB", ex, ac, accessories=["oculos"], outfit="gravata", outfitColor="#1E3A8A", **kw)
pombo = lambda id, pos, ex, ac, **kw: ch(id, pos, "#A3ACB9", ex, ac, species="pigeon", scale=kw.pop("scale", 0.5), facing=kw.pop("facing", "right"), **kw)
general = lambda pos, ex, ac: ch("general", pos, "#6B6B3A", ex, ac, accessories=["quepe", "bigode"], outfit="colete", outfitColor="#4B4B28")
def tela(x, z, y=0.95, w=0.7, text="ALVO"):
    return ([{"type": "block", "id": f"tela{x}", "shape": "box", "position": [x, y, z], "size": [w + 0.12, w * 0.75 + 0.12, 0.12], "color": "#1F2937"}],
            [{"text": text, "position": [x, y, z + 0.065], "size": [w, w * 0.75], "bg": "#0B2A1F", "fg": "#4ADE80", "border": "#4ADE80", "glow": True, "font": "mono"}])
def caixote(x, z, h=0.7):
    return {"type": "block", "id": f"caixa{x}", "shape": "box", "position": [x, h / 2, z], "size": [0.8, h, 0.8], "color": "#8A5A30"}
WAR = {"saturation": -0.2, "contrast": 0.12, "vignette": 0.55, "bloom": 0.6}

scenes = []
scenes.append({"id": "prova", "sceneType": "archival_broll", "startMs": 0, "endMs": 2250, "note": "Isso é o piloto de um míssil.",
  "image": f"{S}/broll/tela_navio.jpg", "video": {"src": f"{S}/broll/tela_navio.mp4", "fromSec": 0}, "credit": CREDIT,
  "label": "[ MARINHA DOS EUA · FILME REAL ]",
  "kenBurns": {"from": {"x": 0.5, "y": 0.5, "scale": 1.3}, "to": {"x": 0.5, "y": 0.52, "scale": 1.45}},
  "highlights": [{"atMs": 644, "rect": [0.22, 0.42, 0.56, 0.56], "color": "primary", "style": "spotlight", "label": "O PILOTO"}]})
scenes.append({"id": "hangar", "sceneType": "three_3d", "startMs": 2250, "endMs": 4700, "transitionIn": "layer_wipe", "setting": "hangar",
  "note": "Na Segunda Guerra, o psicólogo B. F. Skinner", "sky": [{"atMs": 2250, "preset": "day"}], "look": WAR,
  "camera": [{"atMs": 2250, "position": [2.6, 2.4, 9.0], "lookAt": [0, 1.6, -1], "fov": 50},
             {"atMs": 3370, "position": [0.4, 1.6, 4.6], "lookAt": [-0.3, 1.3, 0], "fov": 46, "ease": "whip"},
             {"atMs": 4700, "position": [0.4, 1.55, 4.2], "lookAt": [-0.3, 1.3, 0], "fov": 46, "ease": "linear"}],
  "models": [{"id": "missil", "model": "lp.rocket", "position": [2.5, 0, -2.4], "height": 4.2}], "props": [caixote(0.75, 0.1)],
  "labels": [{"text": "PROJETO POMBO · 1943", "position": [-0.5, 3.3, -3.6], "size": [2.8, 0.5], "bg": "#0D1117", "fg": "#F59E0B", "border": "#F59E0B", "glow": True, "font": "mono"}],
  "characters": [skinner([-0.55, 0, 0.2], E(2250, "pensativo", 3370, "sorrindo"), A(2250, "idle", 3370, "wave")),
                 pombo("p1", [0.75, 0.7, 0.15], E(2250, "olhar_fixo"), A(2250, "idle"), facing="left")]})
t1b, t1l = tela(0.0, -0.4)
scenes.append({"id": "treino", "sceneType": "three_3d", "startMs": 4700, "endMs": 6400, "transitionIn": "whip", "setting": "hangar",
  "note": "treinou pombos para bicar o alvo", "sky": [{"atMs": 4700, "preset": "day"}], "look": WAR,
  "camera": [{"atMs": 4700, "position": [1.8, 1.4, 3.4], "lookAt": [-0.3, 0.9, -0.3], "fov": 44},
             {"atMs": 6400, "position": [1.5, 1.3, 3.0], "lookAt": [-0.1, 0.9, -0.3], "fov": 44, "ease": "linear"}],
  "models": [{"id": "mesa", "model": "furn.table", "position": [0, 0, 0], "scale": 1.9}],
  "props": t1b, "labels": t1l,
  "characters": [pombo("p1", [-0.35, 0.63, 0.15], E(4700, "olhar_fixo", 5531, "furioso"), A(4700, "idle", 5531, "point"), scale=0.42),
                 skinner([-1.3, 0, -0.6], E(4700, "sorrindo"), A(4700, "point"))],
})
t2b, t2l = tela(0.0, -1.0, y=1.6, w=1.8, text="◎\nNAVIO")
scenes.append({"id": "ogiva", "sceneType": "three_3d", "startMs": 6400, "endMs": 8200, "setting": "stage",
  "note": "numa telinha dentro da ogiva.", "sky": [{"atMs": 6400, "preset": "night"}], "look": {"bloom": 1.2, "vignette": 0.7, "saturation": 0.0, "contrast": 0.12},
  "camera": [{"atMs": 6400, "position": [1.2, 1.3, 5.4], "lookAt": [0, 1.25, -1.0], "fov": 46},
             {"atMs": 7173, "position": [0.7, 1.25, 4.4], "lookAt": [0, 1.25, -1.0], "fov": 44, "ease": "whip"},
             {"atMs": 8200, "position": [0.6, 1.25, 4.2], "lookAt": [0, 1.35, -1.0], "fov": 44, "ease": "linear"}],
  "props": t2b + [{"type": "block", "id": "poleiro", "shape": "cylinder", "position": [0.75, 0.375, 0.35], "size": [0.45, 0.75, 0.45], "color": "#374151"}],
  "labels": t2l + [{"text": "DENTRO DA OGIVA", "position": [0, 2.6, -1.0], "size": [2.0, 0.32], "bg": "transparent", "fg": "#F4EFE6"}],
  "characters": [pombo("p1", [0.7, 0.75, 0.35], E(6400, "olhar_fixo", 7173, "gritando"), A(6400, "idle", 7173, "point"), scale=0.45, facing="left")],
})
scenes.append({"id": "bicadas", "sceneType": "archival_broll", "startMs": 8200, "endMs": 10400, "transitionIn": "flash", "note": "Cada bicada corrigia a rota.",
  "image": f"{S}/broll/mergulho.jpg", "video": {"src": f"{S}/broll/mergulho.mp4", "fromSec": 0}, "credit": CREDIT,
  "label": "[ TREINO COM ALVO EM MOVIMENTO ]",
  "kenBurns": {"from": {"x": 0.5, "y": 0.5, "scale": 1.3}, "to": {"x": 0.52, "y": 0.52, "scale": 1.5}},
  "highlights": [{"atMs": 8539, "rect": [0.15, 0.3, 0.7, 0.6], "color": "accent", "style": "spotlight", "label": "BICADA → ROTA"}]})
t3 = [tela(x, -0.4, w=0.55) for x in (-1.3, 0.0, 1.3)]
juri_props = sum((t[0] for t in t3), [])
juri_labels = sum((t[1] for t in t3), [])
mesas = [{"id": f"mesa{x}", "model": "furn.table", "position": [x, 0, 0], "scale": 1.5} for x in (-1.3, 0.0, 1.3)]
juri = lambda ex_mid, t0: [pombo("pa", [-1.55, 0.5, 0.15], E(t0, "olhar_fixo"), A(t0, "idle"), scale=0.38),
                           pombo("pb", [-0.25, 0.5, 0.15], ex_mid, A(t0, "idle"), scale=0.38),
                           pombo("pc", [1.05, 0.5, 0.15], E(t0, "olhar_fixo"), A(t0, "idle"), scale=0.38)]
scenes.append({"id": "tres", "sceneType": "three_3d", "startMs": 10400, "endMs": 11800, "transitionIn": "zoom", "setting": "hangar",
  "note": "E eram três pombos:", "sky": [{"atMs": 10400, "preset": "day"}], "look": WAR,
  "camera": [{"atMs": 10400, "position": [0, 1.4, 6.6], "lookAt": [0, 0.9, -0.3], "fov": 46},
             {"atMs": 11800, "position": [0, 1.35, 6.0], "lookAt": [0, 0.9, -0.3], "fov": 46, "ease": "linear"}],
  "models": mesas, "props": juri_props, "labels": juri_labels, "characters": juri(E(10400, "olhar_fixo"), 10400)})
scenes.append({"id": "maioria", "sceneType": "three_3d", "startMs": 11800, "endMs": 14000, "transitionIn": "whip", "setting": "hangar",
  "note": "se um errasse, a maioria decidia.", "sky": [{"atMs": 11800, "preset": "day"}], "look": WAR,
  "camera": [{"atMs": 11800, "position": [-0.1, 1.0, 2.2], "lookAt": [-0.1, 0.8, -0.3], "fov": 42},
             {"atMs": 12554, "position": [0, 1.5, 6.8], "lookAt": [0, 0.9, -0.3], "fov": 46, "ease": "whip"},
             {"atMs": 14000, "position": [0, 1.5, 6.4], "lookAt": [0, 0.9, -0.3], "fov": 46, "ease": "linear"}],
  "models": mesas, "props": juri_props, "labels": juri_labels, "characters": juri(E(11800, "chocado", 12618, "suando_frio"), 11800)})
scenes.append({"id": "general", "sceneType": "three_3d", "startMs": 14000, "endMs": 15800, "transitionIn": "whip", "setting": "hangar",
  "note": "Os militares não levaram a sério", "sky": [{"atMs": 14000, "preset": "storm"}], "look": WAR,
  "camera": [{"atMs": 14000, "position": [0.3, 0.6, 3.2], "lookAt": [0, 1.7, 0], "fov": 48},
             {"atMs": 15800, "position": [0.3, 0.65, 2.8], "lookAt": [0, 1.75, 0], "fov": 48, "ease": "linear"}],
  "characters": [general([0, 0, 0], E(14000, "desconfiado", 14969, "gritando"), A(14000, "idle", 14969, "point")),
                 pombo("p1", [1.0, 0, 0.6], E(14000, "chocado"), A(14000, "idle"), facing="left", scale=0.45)]})
scenes.append({"id": "cancelado", "sceneType": "three_3d", "startMs": 15800, "endMs": 17250, "transitionIn": "whip", "setting": "hangar",
  "note": "e cancelaram.", "sky": [{"atMs": 15800, "preset": "storm"}], "look": {**WAR, "saturation": -0.4},
  "camera": [{"atMs": 15800, "position": [0.2, 1.3, 5.4], "lookAt": [0, 1.0, 0], "fov": 46},
             {"atMs": 17250, "position": [0.2, 1.25, 5.0], "lookAt": [0, 1.0, 0], "fov": 46, "ease": "linear"}],
  "props": [caixote(0.65, 0.2)],
  "characters": [skinner([-0.5, 0, 0], E(15800, "triste"), A(15800, "idle")),
                 pombo("p1", [0.65, 0.7, 0.2], E(15800, "triste"), A(15800, "idle"), facing="left", scale=0.45)]})
scenes.append({"id": "orcon", "sceneType": "hybrid_pip",
  "pip": {"corner": "bottom-left", "bodyColor": "#E5E7EB", "accessories": ["oculos"],
          "expressions": [{"atMs": 17250, "expression": "chocado"}, {"atMs": 18306, "expression": "sorrindo"}],
          "actions": [{"atMs": 17250, "action": "idle"}, {"atMs": 18306, "action": "cheer"}]}, "startMs": 17250, "endMs": 20600, "transitionIn": "flash", "note": "Anos depois, a Marinha tentou de novo.",
  "image": f"{S}/broll/orcon_titulo.jpg", "video": {"src": f"{S}/broll/orcon_titulo.mp4", "fromSec": 0}, "credit": CREDIT,
  "label": "[ PROJETO ORCON · MARINHA DOS EUA ]",
  "kenBurns": {"from": {"x": 0.5, "y": 0.5, "scale": 1.15}, "to": {"x": 0.5, "y": 0.48, "scale": 1.25}},
  "highlights": [{"atMs": 18306, "rect": [0.1, 0.2, 0.78, 0.28], "color": "accent", "style": "box", "label": "MARINHA · 1948"}]})

graphics = [
  {"kind": "title_card", "startMs": 3400, "endMs": 4650, "title": "B. F.\nSKINNER", "subtitle": "PSICÓLOGO", "y": 0.3, "color": "primary"},
  {"kind": "callout", "startMs": 6450, "endMs": 7150, "text": "TELINHA", "x": 0.5, "targetY": 0.36, "y": 0.5, "side": "left"},
  {"kind": "bars", "startMs": 12554, "endMs": 13950, "y": 0.24, "title": "VOTOS: PARA ONDE?", "max": 3, "suffix": "",
   "items": [{"label": "ESQ", "value": 1, "color": "#9CA3AF"}, {"label": "DIR", "value": 2, "color": "#EF4444"}]},
]
stamps = [{"atMs": 15986, "text": "CANCELADO", "color": "primary", "x": 0.52, "y": 0.2, "rotation": -9, "size": 96}]
sfx = [
  {"id": "camera_click", "atMs": 60, "volume": 0.7},
  {"id": "pop_in", "atMs": 644, "volume": 0.6, "word": "piloto"},
  {"id": "whoosh_heavy", "atMs": 2180, "volume": 0.55},
  {"id": "whoosh_fast", "atMs": 3330, "volume": 0.55},
  {"id": "pop_in", "atMs": 4355, "volume": 0.55, "word": "Skinner"},
  {"id": "whoosh_fast", "atMs": 4650, "volume": 0.5},
  {"id": "boing", "atMs": 5531, "volume": 0.45, "word": "bicar"},
  {"id": "pop_in", "atMs": 6450, "volume": 0.5},
  {"id": "metal_clang", "atMs": 7173, "volume": 0.6, "word": "ogiva"},
  {"id": "camera_click", "atMs": 8150, "volume": 0.75},
  {"id": "whoosh_heavy", "atMs": 10340, "volume": 0.55},
  {"id": "record_scratch", "atMs": 11940, "volume": 0.5, "word": "errasse"},
  {"id": "pop_in", "atMs": 12600, "volume": 0.55, "word": "maioria"},
  {"id": "ding_idea", "atMs": 13010, "volume": 0.5, "word": "decidia"},
  {"id": "whoosh_fast", "atMs": 13950, "volume": 0.5},
  {"id": "vine_boom_soft", "atMs": 14969, "volume": 0.6, "word": "não"},
  {"id": "stamp_hit", "atMs": 15986, "volume": 0.9, "word": "cancelaram"},
  {"id": "camera_click", "atMs": 17200, "volume": 0.75},
  {"id": "pop_in", "atMs": 17320, "volume": 0.55},
  {"id": "sub_bass_drop", "atMs": 18306, "volume": 0.55, "word": "Marinha"},
]
sb = {"slug": "projeto-pombo", "title": "O míssil pilotado por pombos (piloto)", "badge": "HISTORIA", "estrutura": "prova_primeiro", "durationMs": 20600,
      "audio": {"narration": f"{S}/audio/narration.mp3", "captions": f"{S}/audio/captions.json", "bgm": {"id": "bgm_quirky", "volume": 0.18}},
      "emphasis": [{"word": w, "color": c} for w, c in [("piloto", "primary"), ("míssil", "accent"), ("skinner", "accent"), ("pombos", "primary"),
                   ("telinha", "accent"), ("bicada", "primary"), ("rota", "accent"), ("três", "accent"), ("maioria", "primary"),
                   ("cancelaram", "primary"), ("marinha", "accent")]],
      "stamps": stamps, "graphics": graphics, "scenes": scenes, "sfx": sfx}
(HERE / "storyboard.json").write_text(json.dumps(sb, ensure_ascii=False, indent=1))
print("ok", len(scenes), "cenas")
