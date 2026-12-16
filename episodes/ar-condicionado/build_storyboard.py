#!/usr/bin/env python3
"""Storyboard do piloto ar-condicionado (estrutura dossie), refeito com a biblioteca 3D, transições e motion graphics."""
import json, pathlib
HERE = pathlib.Path(__file__).parent
S = "episodes/ar-condicionado"
SEPIA = {"saturation": -0.35, "contrast": 0.1, "vignette": 0.55, "bloom": 0.5}
NOIR = {"saturation": -0.15, "contrast": 0.14, "vignette": 0.7, "bloom": 0.9}

def ch(id, pos, color, exprs, acts, **kw):
    return {"id": id, "position": pos, "bodyColor": color, "facing": "camera", "expressions": exprs, "actions": acts, **kw}
E = lambda *a: [{"atMs": t, "expression": e} for t, e in zip(a[::2], a[1::2])]
A = lambda *a: [{"atMs": t, "action": e} for t, e in zip(a[::2], a[1::2])]
detetive = lambda pos, ex, ac: ch("detetive", pos, "#374151", ex, ac, accessories=["chapeu_coco"], outfit="gravata", outfitColor="#EF4444")
grafico = lambda pos, ex, ac: ch("grafico", pos, "accent", ex, ac, accessories=["boina"], outfit="macacao", outfitColor="#1E3A8A")
papel = lambda pos, ex, scale=0.9: {"type": "face_prop", "id": "papel", "kind": "paper", "position": pos, "scale": scale, "color": "#F4EFE6", "expressions": ex}

DESK = [{"id": "mesa", "model": "furn.desk", "position": [0, 0, -0.5], "scale": 2.4},
        {"id": "abajur", "model": "furn.lampRoundTable", "position": [0.6, 0.91, -0.75], "scale": 2.4},
        {"id": "livros", "model": "furn.books", "position": [-0.65, 0.91, -0.75], "scale": 2.6}]
FOLDER = [{"type": "block", "id": "pasta", "shape": "box", "position": [-0.05, 0.925, -0.42], "size": [0.62, 0.03, 0.46], "color": "#F2CF86"}]
FOLDER_LABELS = [{"text": "CASO Nº 1902\nAR-CONDICIONADO", "position": [-0.05, 0.943, -0.42], "rotationX": -1.5708, "size": [0.5, 0.32],
                  "bg": "transparent", "fg": "#3A1208", "font": "heading"}]
# cartaz de 3 cores pendurado para secar (varal), alinhado ou desalinhado
def print_sheet(misaligned: bool):
    o = 0.06 if misaligned else 0.0
    return ([{"text": "CORES", "position": [0.9 - o, 1.62 + o * 0.6, -2.36], "size": [1.2, 0.5], "bg": "transparent", "fg": "#06B6D4"},
             {"text": "CORES", "position": [0.9 + o, 1.62, -2.355], "size": [1.2, 0.5], "bg": "transparent", "fg": "#EF4444"},
             {"text": "CORES", "position": [0.9, 1.62 - o * 0.7, -2.35], "size": [1.2, 0.5], "bg": "transparent", "fg": "#F59E0B"},
             {"text": "BROOKLYN · 1902", "position": [0.9, 1.28, -2.35], "size": [1.0, 0.16], "bg": "transparent", "fg": "#0D1117", "font": "mono"}],
            [{"type": "block", "id": "folha", "shape": "box", "position": [0.9, 1.55, -2.4], "size": [1.4, 1.0, 0.02], "color": "#F4EFE6"},
             {"type": "block", "id": "varal", "shape": "cylinder", "position": [0.9, 2.08, -2.4], "size": [0.02, 4.0, 0.02], "color": "#0D1117"}])
BANNER = [{"text": "GRÁFICA · BROOKLYN", "position": [0, 4.2, -4.8], "size": [4.4, 0.7], "bg": "#7A2E1F", "fg": "#F4EFE6", "border": "#F59E0B"}]

scenes = []
scenes.append({"id": "dossie", "sceneType": "three_3d", "startMs": 0, "endMs": 2250, "setting": "workshop", "note": "Arquivo secreto: pra quem inventaram",
  "sky": [{"atMs": 0, "preset": "night"}], "look": NOIR,
  "camera": [{"atMs": 0, "position": [-0.05, 1.95, 0.25], "lookAt": [-0.05, 0.9, -0.42], "fov": 40},
             {"atMs": 1500, "position": [-0.05, 1.85, 0.4], "lookAt": [-0.05, 0.9, -0.42], "fov": 40, "ease": "linear"},
             {"atMs": 1746, "position": [0.5, 1.75, 4.6], "lookAt": [0, 1.2, -0.8], "fov": 46, "ease": "whip"},
             {"atMs": 2250, "position": [0.5, 1.7, 4.3], "lookAt": [0, 1.2, -0.8], "fov": 46, "ease": "linear"}],
  "models": DESK, "props": FOLDER, "labels": FOLDER_LABELS,
  "characters": [detetive([0.25, 0, -1.6], E(0, "desconfiado", 1746, "olhar_fixo"), A(0, "idle"))]})
scenes.append({"id": "suspeito", "sceneType": "three_3d", "startMs": 2250, "endMs": 3650, "transitionIn": "whip", "setting": "workshop", "note": "o ar-condicionado?",
  "sky": [{"atMs": 2250, "preset": "night"}], "look": NOIR,
  "camera": [{"atMs": 2250, "position": [0.9, 1.3, 1.4], "lookAt": [0, 3.6, -4.8], "fov": 48},
             {"atMs": 3650, "position": [0.7, 1.4, 0.6], "lookAt": [0, 3.8, -4.8], "fov": 46, "ease": "linear"}],
  "props": [{"type": "face_prop", "id": "ar", "kind": "ac_unit", "position": [0, 4.1, -4.6], "scale": 1.6, "color": "#EEF1F5",
             "expressions": E(2250, "neutro", 2600, "suando_frio")}],
  "characters": [detetive([0.9, 0, -2.6], E(2250, "desconfiado"), A(2250, "point"))],
  "particles": [{"atMs": 2329, "kind": "sparkle", "position": [0, 3.6, -4.2], "count": 30}]})
scenes.append({"id": "brooklyn", "sceneType": "three_3d", "startMs": 3650, "endMs": 5600, "transitionIn": "zoom", "setting": "workshop", "note": "Brooklyn, 1902:",
  "sky": [{"atMs": 3650, "preset": "day"}], "look": SEPIA,
  "camera": [{"atMs": 3650, "position": [0.6, 2.8, 9.0], "lookAt": [-0.6, 1.6, -2.5], "fov": 50},
             {"atMs": 5600, "position": [0.4, 2.3, 7.4], "lookAt": [-0.6, 1.4, -2.5], "fov": 48, "ease": "out"}],
  "labels": BANNER + print_sheet(False)[0], "props": print_sheet(False)[1] + [papel([1.0, 0, -0.9], E(3650, "sorrindo"))],
  "characters": [grafico([-1.3, 0, -2.2], E(3650, "sorrindo"), A(3650, "idle"))]})
scenes.append({"id": "grafica", "sceneType": "three_3d", "startMs": 5600, "endMs": 7000, "transitionIn": "whip", "setting": "workshop", "note": "uma gráfica.",
  "sky": [{"atMs": 5600, "preset": "day"}], "look": SEPIA,
  "camera": [{"atMs": 5600, "position": [0.2, 1.6, 3.0], "lookAt": [0.2, 1.3, -2.0], "fov": 44},
             {"atMs": 7000, "position": [0.3, 1.55, 2.6], "lookAt": [0.3, 1.3, -2.0], "fov": 44, "ease": "linear"}],
  "labels": print_sheet(False)[0], "props": print_sheet(False)[1] + [papel([0.95, 0, -0.9], E(5600, "sorrindo"))],
  "characters": [grafico([-0.75, 0, -1.4], E(5600, "sorrindo"), A(5600, "wave"))]})
scenes.append({"id": "umidade", "sceneType": "three_3d", "startMs": 7000, "endMs": 8250, "transitionIn": "whip", "setting": "workshop", "note": "A umidade inchava o papel",
  "sky": [{"atMs": 7000, "preset": "storm"}], "look": {**SEPIA, "saturation": -0.45},
  "camera": [{"atMs": 7000, "position": [0.95, 0.95, 1.6], "lookAt": [0.95, 0.5, -0.9], "fov": 42},
             {"atMs": 7554, "position": [0.95, 0.85, 1.15], "lookAt": [0.95, 0.5, -0.9], "fov": 42, "ease": "whip"},
             {"atMs": 8250, "position": [0.95, 0.85, 1.05], "lookAt": [0.95, 0.5, -0.9], "fov": 42, "ease": "linear"}],
  "props": [papel([0.95, 0, -0.9], E(7000, "suando_frio", 7554, "chocado"), 1.05)],
  "particles": [{"atMs": 7554, "kind": "dust", "position": [0.95, 0.3, -0.6], "count": 20}]})
scenes.append({"id": "cores", "sceneType": "three_3d", "startMs": 8250, "endMs": 10000, "setting": "workshop", "note": "e entortava as cores.",
  "sky": [{"atMs": 8250, "preset": "storm"}], "look": {**SEPIA, "saturation": -0.2},
  "camera": [{"atMs": 8250, "position": [0.9, 1.6, 0.5], "lookAt": [0.9, 1.55, -2.4], "fov": 40},
             {"atMs": 10000, "position": [0.7, 1.6, 0.9], "lookAt": [0.8, 1.5, -2.4], "fov": 42, "ease": "linear"}],
  "labels": print_sheet(True)[0], "props": print_sheet(True)[1],
  "characters": [grafico([-0.45, 0, -3.3], E(8250, "chocado", 8878, "furioso"), A(8250, "panic"))]})
scenes.append({"id": "carrier", "sceneType": "archival_broll", "startMs": 10000, "endMs": 12000, "transitionIn": "flash", "note": "Willis Carrier, de 25 anos,",
  "image": f"{S}/broll/carrier_1.jpg",
  "credit": {"title": "Willis Carrier 1915", "author": "Carrier Corporation (100th Anniversary Press Kit)", "source": "Wikimedia Commons",
             "license": "Domínio público (EUA)", "url": "https://commons.wikimedia.org/wiki/File:Willis_Carrier_1915.jpg", "year": "1915"},
  "label": "[ WILLIS CARRIER · 1915 ]",
  "kenBurns": {"from": {"x": 0.5, "y": 0.45, "scale": 1.0}, "to": {"x": 0.46, "y": 0.36, "scale": 1.15}},
  "highlights": [{"atMs": 11092, "rect": [0.18, 0.06, 0.56, 0.56], "color": "accent", "style": "spotlight", "label": "25 ANOS EM 1902"}]})
scenes.append({"id": "maquina", "sceneType": "three_3d", "startMs": 12000, "endMs": 14150, "transitionIn": "layer_wipe", "setting": "workshop",
  "note": "criou uma máquina que secava o ar.", "sky": [{"atMs": 12000, "preset": "day"}], "look": SEPIA,
  "camera": [{"atMs": 12000, "position": [2.2, 1.3, 5.8], "lookAt": [0.2, 1.3, -1.8], "fov": 48},
             {"atMs": 14150, "position": [-1.2, 1.4, 5.6], "lookAt": [0.2, 1.3, -1.8], "fov": 48, "ease": "inOut"}],
  "models": [{"id": "maquina", "model": "lp.generator_large", "position": [-0.3, 0, -2.2], "height": 1.6}],
  "labels": [{"text": "MÁQUINA DE\nSECAR O AR", "position": [-0.3, 2.35, -2.2], "size": [1.7, 0.7], "bg": "#0D1117", "fg": "#F59E0B", "glow": True, "font": "mono"}],
  "characters": [ch("carrier", [1.05, 0, -0.6], "#6B7280", E(12000, "pensativo", 12914, "sorrindo"), A(12000, "point", 12914, "cheer"),
                    accessories=["oculos"], outfit="gravata", outfitColor="#1E3A8A")],
  "particles": [{"atMs": 12448, "kind": "smoke", "position": [-0.3, 1.8, -2.2], "count": 18}]})
scenes.append({"id": "cliente", "sceneType": "three_3d", "startMs": 14150, "endMs": 16800, "transitionIn": "whip", "setting": "workshop",
  "note": "O cliente... era o papel.", "sky": [{"atMs": 14150, "preset": "day"}], "look": {**SEPIA, "saturation": -0.1, "bloom": 0.9},
  "camera": [{"atMs": 14150, "position": [0.0, 1.3, 4.2], "lookAt": [0, 0.8, -0.6], "fov": 46},
             {"atMs": 15012, "position": [0.0, 0.7, 1.9], "lookAt": [0, 0.45, -0.6], "fov": 44, "ease": "whip"},
             {"atMs": 16800, "position": [0.0, 0.7, 1.75], "lookAt": [0, 0.45, -0.6], "fov": 44, "ease": "linear"}],
  "props": [papel([0, 0, -0.6], E(14150, "pensativo", 15245, "sorrindo"), 0.95),
            {"type": "block", "id": "coroa", "shape": "cylinder", "position": [0, 0.9, -0.6], "size": [0.36, 0.1, 0.36], "color": "accent"},
            *[{"type": "block", "id": f"ponta{i}", "shape": "cone", "position": [x, 1.0, -0.6 + z], "size": [0.1, 0.13, 0.1], "color": "accent"}
              for i, (x, z) in enumerate([(-0.13, 0.05), (0, 0.13), (0.13, 0.05)])]],
  "labels": [{"text": "CLIENTE VIP", "position": [0, 1.42, -1.4], "size": [1.1, 0.28], "bg": "#EF4444", "fg": "#F4EFE6", "glow": True}],
  "characters": [detetive([-0.8, 0, -1.5], E(14150, "desconfiado", 15245, "chocado"), A(14150, "idle", 15245, "panic"))],
  "particles": [{"atMs": 15245, "kind": "sparkle", "position": [0, 1.2, -0.5], "count": 44, "scale": 1.2}]})

stamps = [{"atMs": 242, "toMs": 1700, "text": "ARQUIVO\nSECRETO", "color": "primary", "x": 0.55, "y": 0.2, "rotation": -8},
          {"atMs": 3730, "toMs": 5550, "text": "BROOKLYN\n1902", "color": "accent", "x": 0.5, "y": 0.27, "rotation": 6, "size": 80},
          {"atMs": 15245, "text": "CASO\nENCERRADO", "color": "primary", "x": 0.52, "y": 0.2, "rotation": -7}]
graphics = [
  {"kind": "callout", "startMs": 2400, "endMs": 3600, "text": "SUSPEITO", "x": 0.56, "targetY": 0.33, "y": 0.5, "side": "left"},
  {"kind": "callout", "startMs": 7554, "endMs": 8200, "text": "INCHOU!", "x": 0.55, "targetY": 0.45, "y": 0.3, "side": "right"},
  {"kind": "mix_bar", "startMs": 12100, "endMs": 14100, "y": 0.2, "title": "UMIDADE DO AR",
   "left": {"label": "ÚMIDO", "color": "#3B82F6"}, "right": {"label": "SECO", "color": "#F59E0B"},
   "keys": [{"atMs": 12100, "value": 0.85}, {"atMs": 12914, "value": 0.85}, {"atMs": 13700, "value": 0.4}]},
]
sfx = [
  {"id": "stamp_hit", "atMs": 242, "volume": 0.9, "word": "Arquivo"},
  {"id": "whoosh_fast", "atMs": 1700, "volume": 0.5},
  {"id": "whoosh_fast", "atMs": 2200, "volume": 0.55},
  {"id": "pop_in", "atMs": 2400, "volume": 0.55},
  {"id": "sweat_drop", "atMs": 2650, "volume": 0.6},
  {"id": "whoosh_heavy", "atMs": 3580, "volume": 0.55},
  {"id": "stamp_hit", "atMs": 3730, "volume": 0.9, "word": "Brooklyn"},
  {"id": "whoosh_fast", "atMs": 5550, "volume": 0.5},
  {"id": "whoosh_fast", "atMs": 6950, "volume": 0.5},
  {"id": "boing", "atMs": 7554, "volume": 0.6, "word": "inchava"},
  {"id": "record_scratch", "atMs": 8285, "volume": 0.55, "word": "entortava"},
  {"id": "camera_click", "atMs": 9950, "volume": 0.8},
  {"id": "pop_in", "atMs": 11092, "volume": 0.6, "word": "25"},
  {"id": "whoosh_heavy", "atMs": 11930, "volume": 0.55},
  {"id": "metal_clang", "atMs": 12448, "volume": 0.6, "word": "máquina"},
  {"id": "slide_whistle_up", "atMs": 12914, "volume": 0.4, "word": "secava"},
  {"id": "whoosh_fast", "atMs": 14100, "volume": 0.5},
  {"id": "whoosh_fast", "atMs": 14960, "volume": 0.5},
  {"id": "stamp_hit", "atMs": 15245, "volume": 0.95, "word": "papel"},
]
sb = {"slug": "ar-condicionado", "title": "O cliente do primeiro ar-condicionado (piloto)", "badge": "CIENCIA", "estrutura": "dossie", "durationMs": 16800,
      "audio": {"narration": f"{S}/audio/narration.mp3", "captions": f"{S}/audio/captions.json", "bgm": {"id": "bgm_mystery", "volume": 0.26}},
      "emphasis": [{"word": w, "color": c} for w, c in [("secreto", "primary"), ("ar-condicionado", "accent"), ("1902", "accent"), ("gráfica", "primary"),
                   ("umidade", "accent"), ("inchava", "primary"), ("cores", "accent"), ("carrier", "primary"), ("25", "accent"),
                   ("máquina", "accent"), ("secava", "primary"), ("cliente", "accent"), ("papel", "primary")]],
      "stamps": stamps, "graphics": graphics, "scenes": scenes, "sfx": sfx}
(HERE / "storyboard.json").write_text(json.dumps(sb, ensure_ascii=False, indent=1))
print("ok", len(scenes), "cenas")
