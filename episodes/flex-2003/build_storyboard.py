#!/usr/bin/env python3
"""Gera storyboard.json do piloto flex-2003 (estrutura fim_primeiro). Tempos ancorados nas palavras da narração."""
import json, pathlib, sys
HERE = pathlib.Path(__file__).parent
S = "episodes/flex-2003"
PHOTO = len(sys.argv) > 1 and sys.argv[1] == "--photo"

DAY = [{"atMs": 0, "preset": "day"}]
frentista = lambda pos, exprs, acts, **kw: {"id": "frentista", "position": pos, "bodyColor": "#2563EB", "outfit": "uniforme", "outfitColor": "#F59E0B",
                                            "accessories": ["boina"], "facing": "camera", "expressions": exprs, "actions": acts, **kw}
motorista = lambda pos, exprs, acts, **kw: {"id": "motorista", "position": pos, "bodyColor": "primary", "outfit": "listras", "outfitColor": "#F4EFE6",
                                            "facing": "camera", "expressions": exprs, "actions": acts, **kw}

def car(id, model, pos, rot, h=1.4, **kw):
    return {"id": id, "model": model, "position": pos, "rotationY": rot, "height": h, **kw}

scenes = []
# 1a — HOJE: posto, carro chegando (o desfecho primeiro)
scenes.append({"id": "posto-hoje", "sceneType": "three_3d", "startMs": 0, "endMs": 2250, "setting": "gas_station",
  "note": "Hoje, no Brasil, você escolhe", "sky": DAY,
  "camera": [{"atMs": 0, "position": [3.0, 3.2, 18.0], "lookAt": [0, 2.3, -2], "fov": 50},
             {"atMs": 2250, "position": [1.6, 2.4, 13.0], "lookAt": [0, 1.9, -2], "fov": 48, "ease": "out"}],
  "models": [car("gol", "lp.hatchback_sports", [-14, 0, 0.1], 1.5708, 1.3, moveTo=[0.3, 0, 0.1], moveFromMs=0, moveToMs=1500)],
  "characters": [frentista([-2.3, 0, -1.0], [{"atMs": 0, "expression": "sorrindo"}], [{"atMs": 0, "action": "wave"}])]})
# 1b — álcool ou gasolina (pan entre bombas)
scenes.append({"id": "bombas", "sceneType": "three_3d", "startMs": 2250, "endMs": 4450, "transitionIn": "whip", "setting": "gas_station",
  "note": "na bomba: álcool ou gasolina.", "sky": DAY,
  "camera": [{"atMs": 2250, "position": [-0.6, 1.7, 2.6], "lookAt": [-1.6, 1.25, -2.2], "fov": 42},
             {"atMs": 2795, "position": [-0.8, 1.6, 2.3], "lookAt": [-1.6, 1.2, -2.2], "fov": 40, "ease": "out"},
             {"atMs": 3261, "position": [0.8, 1.6, 2.3], "lookAt": [1.6, 1.2, -2.2], "fov": 40, "ease": "whip"},
             {"atMs": 4450, "position": [0.2, 1.7, 3.0], "lookAt": [0, 1.3, -2.0], "fov": 46, "ease": "inOut"}],
  "characters": [motorista([0, 0, -1.0], [{"atMs": 2250, "expression": "pensativo"}, {"atMs": 3261, "expression": "desconfiado"}, {"atMs": 3900, "expression": "sorrindo"}],
                           [{"atMs": 2250, "action": "idle"}, {"atMs": 2795, "action": "point"}, {"atMs": 3900, "action": "cheer"}])]})
# 2a — REWIND até 2003 (pôr do sol, contador de ano)
scenes.append({"id": "rebobina", "sceneType": "three_3d", "startMs": 4450, "endMs": 6150, "transitionIn": "rewind", "transitionLabel": "2003",
  "setting": "gas_station", "note": "Mas, até 2003,", "sky": [{"atMs": 4450, "preset": "sunset"}],
  "look": {"saturation": -0.25, "contrast": 0.12, "vignette": 0.6, "bloom": 0.8},
  "camera": [{"atMs": 4450, "position": [-6.5, 1.1, 6.5], "lookAt": [0, 1.8, -1.5], "fov": 50},
             {"atMs": 6150, "position": [-4.8, 1.0, 7.4], "lookAt": [0, 1.9, -1.5], "fov": 48, "ease": "linear"}],
  "models": [car("velho", "lp.sedan", [0.4, 0, 0.1], 1.5708, 1.35)],
  "labels": [{"text": "SÓ ÁLCOOL", "position": [-1.6, 1.0, -1.87], "size": [0.95, 0.3], "bg": "#F59E0B"},
             {"text": "SÓ GASOLINA", "position": [1.6, 1.0, -1.87], "size": [0.95, 0.3], "bg": "#F59E0B"}],
  "characters": [frentista([-2.3, 0, -1.0], [{"atMs": 4450, "expression": "neutro"}], [{"atMs": 4450, "action": "idle"}])]})
# 2b — o seu carro não deixava
scenes.append({"id": "nao-deixava", "sceneType": "three_3d", "startMs": 6150, "endMs": 7950, "setting": "gas_station",
  "note": "o seu carro não deixava.", "sky": [{"atMs": 6150, "preset": "sunset"}],
  "look": {"saturation": -0.25, "contrast": 0.12, "vignette": 0.6, "bloom": 0.8},
  "camera": [{"atMs": 6150, "position": [-1.3, 1.9, 10.0], "lookAt": [-1.0, 1.3, -0.8], "fov": 42},
             {"atMs": 6791, "position": [-1.2, 1.7, 8.2], "lookAt": [-1.0, 1.3, -0.8], "fov": 40, "ease": "whip"},
             {"atMs": 7950, "position": [-1.2, 1.7, 7.7], "lookAt": [-1.0, 1.3, -0.8], "fov": 40, "ease": "linear"}],
  "models": [car("velho", "lp.sedan", [0.6, 0, -0.2], 1.5708, 1.35)],
  "labels": [{"text": "SÓ ÁLCOOL", "position": [-1.6, 1.0, -1.87], "size": [0.95, 0.3], "bg": "#F59E0B"}],
  "characters": [motorista([-1.25, 0, 0.6], [{"atMs": 6150, "expression": "sorrindo"}, {"atMs": 6791, "expression": "chocado"}],
                           [{"atMs": 6150, "action": "point"}, {"atMs": 6791, "action": "panic"}]),
                 frentista([-2.3, 0, -1.0], [{"atMs": 6150, "expression": "desconfiado"}, {"atMs": 6791, "expression": "gritando"}],
                           [{"atMs": 6150, "action": "idle"}, {"atMs": 6791, "action": "point"}])]})
# 3a — MARÇO 2003: a prova real (foto) ou showroom 3D
if PHOTO:
    scenes.append({"id": "gol-2003", "sceneType": "archival_broll", "startMs": 7950, "endMs": 10700, "transitionIn": "flash",
      "note": "Em março daquele ano, chegou o Gol Total Flex,", "image": f"{S}/broll/gol_quatro_vistas.jpg",
      "credit": {"title": "Brazilian 2003 VW Gol 1.6 Total Flex", "author": "Mario Roberto Durán Ortiz (Mariordo)", "source": "Wikimedia Commons",
                 "license": "CC BY 3.0", "url": "https://commons.wikimedia.org/wiki/File:Brazilian_2003_VW_Gol_1.6_Total_Flex.jpg", "year": "2008"},
      "label": "[ GOL 1.6 TOTAL FLEX · 2003 ]",
      "kenBurns": {"from": {"x": 0.5, "y": 0.5, "scale": 1.0}, "to": {"x": 0.5, "y": 0.5, "scale": 1.12}},
      "highlights": []})
else:
    scenes.append({"id": "lancamento", "sceneType": "three_3d", "startMs": 7950, "endMs": 10700, "transitionIn": "flash", "setting": "stage",
      "note": "Em março daquele ano, chegou o Gol Total Flex,", "sky": [{"atMs": 7950, "preset": "night"}],
      "camera": [{"atMs": 7950, "position": [3.4, 1.3, 4.6], "lookAt": [0, 0.8, 0], "fov": 46},
                 {"atMs": 10700, "position": [-3.4, 1.5, 4.4], "lookAt": [0, 0.8, 0], "fov": 44, "ease": "inOut"}],
      "models": [car("gol", "lp.hatchback_sports", [0, 0, 0], 0.5, 1.3)],
      "particles": [{"atMs": 9930, "kind": "sparkle", "position": [0, 1.6, 0], "count": 40}]})
# 3b — o primeiro carro flex do país
scenes.append({"id": "primeiro", "sceneType": "three_3d", "startMs": 10700, "endMs": 12900, "transitionIn": "whip", "setting": "stage",
  "note": "o primeiro carro flex do país.", "sky": [{"atMs": 10700, "preset": "night"}],
  "camera": [{"atMs": 10700, "position": [0, 0.6, 5.6], "lookAt": [0, 1.2, 0], "fov": 50},
             {"atMs": 12900, "position": [0, 0.8, 6.6], "lookAt": [0, 1.3, 0], "fov": 50, "ease": "out"}],
  "models": [car("gol", "lp.hatchback_sports", [0, 0, 0], 0.0, 1.3)],
  "labels": [{"text": "1º CARRO FLEX\nDO BRASIL", "position": [0, 2.6, -1.8], "size": [2.6, 1.0], "bg": "#EF4444", "fg": "#F4EFE6", "glow": True}],
  "characters": [motorista([-1.05, 0, 1.1], [{"atMs": 10700, "expression": "chocado"}, {"atMs": 11431, "expression": "sorrindo"}],
                           [{"atMs": 10700, "action": "idle"}, {"atMs": 11431, "action": "cheer"}]),
                 frentista([1.05, 0, 1.1], [{"atMs": 10700, "expression": "sorrindo"}], [{"atMs": 10700, "action": "cheer"}])],
  "particles": [{"atMs": 10880, "kind": "sparkle", "position": [0, 1.4, 0.4], "count": 48, "scale": 1.3}]})
# 4a — um tanque, dois combustíveis
scenes.append({"id": "tanque", "sceneType": "three_3d", "startMs": 12900, "endMs": 14800, "transitionIn": "zoom", "setting": "gas_station",
  "note": "Um tanque, dois combustíveis,", "sky": DAY,
  "camera": [{"atMs": 12900, "position": [-3.8, 1.4, 5.6], "lookAt": [-1.3, 0.9, -0.5], "fov": 42},
             {"atMs": 14800, "position": [-3.4, 1.3, 5.0], "lookAt": [-1.2, 0.9, -0.5], "fov": 40, "ease": "inOut"}],
  "models": [car("gol", "lp.hatchback_sports", [0.4, 0, -0.1], 1.5708, 1.3)],
  "characters": [frentista([-1.9, 0, -1.0], [{"atMs": 12900, "expression": "sorrindo"}], [{"atMs": 12900, "action": "hold"}])]})
# 4b — qualquer mistura (vista de cima)
scenes.append({"id": "mistura", "sceneType": "three_3d", "startMs": 14800, "endMs": 16350, "transitionIn": "whip", "setting": "gas_station",
  "note": "qualquer mistura.", "sky": DAY,
  "camera": [{"atMs": 14800, "position": [-0.8, 4.3, 3.4], "lookAt": [0.1, 0.2, -0.8], "fov": 56},
             {"atMs": 16350, "position": [0.9, 4.2, 3.0], "lookAt": [0.1, 0.2, -0.8], "fov": 56, "ease": "linear"}],
  "models": [car("gol", "lp.hatchback_sports", [0.4, 0, -0.1], 1.5708, 1.3)],
  "characters": [frentista([-1.9, 0, -1.0], [{"atMs": 14800, "expression": "sorrindo"}], [{"atMs": 14800, "action": "cheer"}])]})
# 5a — em dois anos (cidade, drone)
traffic = [car("c1", "lp.taxi", [-1.0, 0, -30], 0.0, 1.5, moveTo=[-1.0, 0, 6], moveFromMs=16350, moveToMs=20100),
           car("c2", "lp.sedan", [1.0, 0, 8], 3.1416, 1.35, moveTo=[1.0, 0, -30], moveFromMs=16350, moveToMs=20100),
           car("c3", "lp.hatchback_sports", [-1.0, 0, -14], 0.0, 1.3, moveTo=[-1.0, 0, 18], moveFromMs=16350, moveToMs=20100),
           car("c4", "lp.suv", [1.0, 0, -6], 3.1416, 1.45, moveTo=[1.0, 0, -40], moveFromMs=16350, moveToMs=20100),
           car("c5", "lp.van", [-1.0, 0, -44], 0.0, 1.55, moveTo=[-1.0, 0, -8], moveFromMs=16350, moveToMs=20100)]
scenes.append({"id": "dois-anos", "sceneType": "three_3d", "startMs": 16350, "endMs": 18300, "transitionIn": "layer_wipe", "setting": "city_street",
  "note": "Em dois anos, os flex já eram", "sky": DAY,
  "camera": [{"atMs": 16350, "position": [6, 11, 10], "lookAt": [0, 0, -6], "fov": 50},
             {"atMs": 18300, "position": [4, 8, 4], "lookAt": [0, 0, -10], "fov": 50, "ease": "inOut"}],
  "models": traffic})
# 5b — mais da metade das vendas (rua, câmera baixa)
scenes.append({"id": "metade", "sceneType": "three_3d", "startMs": 18300, "endMs": 20100, "setting": "city_street",
  "note": "mais da metade das vendas.", "sky": DAY,
  "camera": [{"atMs": 18300, "position": [2.6, 0.5, 2.0], "lookAt": [0, 1.2, -6], "fov": 48},
             {"atMs": 20100, "position": [2.6, 0.6, 3.0], "lookAt": [0, 1.3, -6], "fov": 48, "ease": "linear"}],
  "models": traffic,
  "characters": [motorista([-3.3, 0, -6.5], [{"atMs": 18300, "expression": "chocado"}, {"atMs": 18433, "expression": "sorrindo"}],
                           [{"atMs": 18300, "action": "idle"}, {"atMs": 18433, "action": "cheer"}], facing="right")]})
# 6 — hoje: 40 milhões (volta ao posto = loop)
scenes.append({"id": "hoje-40mi", "sceneType": "three_3d", "startMs": 20100, "endMs": 23400, "transitionIn": "zoom", "setting": "gas_station",
  "note": "Hoje, já são mais de quarenta milhões.", "sky": DAY,
  "camera": [{"atMs": 20100, "position": [0.6, 1.8, 8.0], "lookAt": [0, 1.6, -2], "fov": 48},
             {"atMs": 23400, "position": [3.0, 3.2, 18.0], "lookAt": [0, 2.3, -2], "fov": 50, "ease": "inOut"}],
  "models": [car("gol", "lp.hatchback_sports", [0.3, 0, 0.1], 1.5708, 1.3),
             car("taxi", "lp.taxi", [-0.4, 0, -4.4], -1.5708, 1.5),
             car("suv", "lp.suv", [9, 0, 3.0], -1.5708, 1.45, moveTo=[3.6, 0, 3.0], moveFromMs=20100, moveToMs=21800)],
  "characters": [frentista([-2.3, 0, -1.0], [{"atMs": 20100, "expression": "sorrindo"}], [{"atMs": 20100, "action": "wave"}]),
                 motorista([1.9, 0, 1.5], [{"atMs": 20100, "expression": "sorrindo"}, {"atMs": 21781, "expression": "chocado"}],
                           [{"atMs": 20100, "action": "cheer"}])],
  "particles": [{"atMs": 21781, "kind": "sparkle", "position": [0, 3.2, 0], "count": 60, "scale": 1.4}]})

graphics = [
  {"kind": "year_counter", "startMs": 4520, "endMs": 6100, "from": 2026, "to": 2003, "countMs": 760, "label": "VOLTANDO NO TEMPO", "y": 0.27},
  {"kind": "title_card", "startMs": 8200, "endMs": 10600, "title": "MARÇO\n2003", "subtitle": "GOL 1.6 TOTAL FLEX", "y": 0.3, "color": "primary"},
  {"kind": "mix_bar", "startMs": 13700, "endMs": 16300, "y": 0.25, "title": "QUALQUER MISTURA",
   "left": {"label": "ÁLCOOL", "color": "#22A06B"}, "right": {"label": "GASOLINA", "color": "#06B6D4"},
   "keys": [{"atMs": 13700, "value": 0.5}, {"atMs": 14200, "value": 1.0}, {"atMs": 14800, "value": 0.0},
            {"atMs": 15300, "value": 0.7}, {"atMs": 15800, "value": 0.25}, {"atMs": 16300, "value": 0.55}]},
  {"kind": "bars", "startMs": 16550, "endMs": 20050, "y": 0.26, "title": "CARROS NOVOS FLEX", "max": 100,
   "items": [{"label": "2003", "value": 4, "color": "#9CA3AF", "atMs": 16580}, {"label": "2005", "value": 54, "color": "#EF4444", "atMs": 17501}]},
  {"kind": "stat", "startMs": 20900, "endMs": 23350, "y": 0.24, "value": 40, "prefix": "+", "suffix": " MILHÕES", "label": "de carros flex vendidos no Brasil", "countMs": 1000, "color": "primary"},
]
stamps = [{"atMs": 6791, "toMs": 7900, "text": "NÃO\nPODE!", "color": "primary", "x": 0.64, "y": 0.2, "rotation": -10, "size": 92}]

sfx = [
  {"id": "whoosh_heavy", "atMs": 250, "volume": 0.5},
  {"id": "whoosh_fast", "atMs": 2200, "volume": 0.6},
  {"id": "pop_in", "atMs": 2795, "volume": 0.6, "word": "álcool"},
  {"id": "pop_in", "atMs": 3261, "volume": 0.6, "word": "gasolina"},
  {"id": "tape_rewind", "atMs": 4250, "volume": 0.9},
  *[{"id": "cash_tick", "atMs": 4560 + i * 120, "volume": 0.5} for i in range(6)],
  {"id": "vine_boom_soft", "atMs": 5290, "volume": 0.7, "word": "2003"},
  {"id": "stamp_hit", "atMs": 6791, "volume": 0.9, "word": "não"},
  {"id": "camera_click", "atMs": 7900, "volume": 0.8},
  {"id": "pop_in", "atMs": 8250, "volume": 0.6, "word": "março"},
  {"id": "whoosh_fast", "atMs": 10650, "volume": 0.6},
  {"id": "ding_idea", "atMs": 10880, "volume": 0.6, "word": "primeiro"},
  {"id": "whoosh_heavy", "atMs": 12820, "volume": 0.55},
  {"id": "fuel_pour", "atMs": 13200, "volume": 0.7, "word": "tanque"},
  {"id": "whoosh_fast", "atMs": 14750, "volume": 0.55},
  {"id": "slide_whistle_up", "atMs": 14916, "volume": 0.45, "word": "qualquer"},
  {"id": "whoosh_heavy", "atMs": 16280, "volume": 0.55},
  {"id": "pop_in", "atMs": 16600, "volume": 0.55, "word": "dois"},
  {"id": "pop_in", "atMs": 17520, "volume": 0.6, "word": "flex"},
  {"id": "vine_boom_soft", "atMs": 18433, "volume": 0.65, "word": "metade"},
  {"id": "whoosh_heavy", "atMs": 20030, "volume": 0.55},
  {"id": "cash_register", "atMs": 21421, "volume": 0.6, "word": "quarenta"},
  {"id": "sub_bass_drop", "atMs": 21781, "volume": 0.6, "word": "milhões"},
]

sb = {"slug": "flex-2003", "title": "2003: o ano em que o carro aprendeu a escolher (piloto)", "badge": "HISTORIA", "estrutura": "fim_primeiro",
      "durationMs": 23400,
      "audio": {"narration": f"{S}/audio/narration.mp3", "captions": f"{S}/audio/captions.json", "bgm": {"id": "bgm_quirky", "volume": 0.18}},
      "emphasis": [{"word": w, "color": c} for w, c in [("álcool", "accent"), ("gasolina", "primary"), ("2003", "accent"), ("não", "primary"),
                   ("flex", "accent"), ("primeiro", "primary"), ("qualquer", "accent"), ("mistura", "accent"), ("metade", "primary"),
                   ("quarenta", "accent"), ("milhões", "accent")]],
      "graphics": graphics, "stamps": stamps, "scenes": scenes, "sfx": sfx}
(HERE / "storyboard.json").write_text(json.dumps(sb, ensure_ascii=False, indent=1))
print("ok", "foto" if PHOTO else "sem foto", len(scenes), "cenas")
