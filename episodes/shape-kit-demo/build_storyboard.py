#!/usr/bin/env python3
"""Vitrine do kit de formas: cada monumento da biblioteca + um objeto montado à mão + o gráfico line_draw.
Serve de prévia/QA: npx tsx scripts/qa_contact_sheet.ts shape-kit-demo --at 500,1500,..."""
import json, pathlib
HERE = pathlib.Path(__file__).parent
LM = {"torre_eiffel": 6.3, "piramide": 2.9, "cristo_redentor": 4.1, "big_ben": 5.4, "farol": 4.3, "foguete": 3.6,
      "navio_vapor": 2.4, "ponte_suspensa": 3.2, "predio": 4.0, "moinho": 3.9}
cam = lambda t, p, l, fov=45: {"atMs": t, "position": p, "lookAt": l, "fov": fov, "ease": "linear"}
sc = []
for i, (k, h) in enumerate(LM.items()):
    t0, t1 = i * 1000, (i + 1) * 1000
    wide = k in ("ponte_suspensa", "navio_vapor")
    d = max(h * 2.1, 9.5 if wide else 0) + 1.5
    sc.append({"id": k, "sceneType": "three_3d", "startMs": t0, "endMs": t1, "setting": "field", "note": k,
               "sky": [{"atMs": t0, "preset": "day"}],
               "camera": [cam(t0, [d * 0.35, h * 0.55 + 0.6, d], [0, h * 0.5, 0]), cam(t1, [d * 0.25, h * 0.55 + 0.6, d * 0.95], [0, h * 0.5, 0])],
               "props": [{"type": "landmark", "id": k, "kind": k, "position": [0, 0, 0], "rotationY": -0.35,
                          **({"addParts": [{"kind": "cylinder", "radiusTop": 0.02, "radiusBottom": 0.03, "height": 0.9, "offset": [0, 6.6, 0], "color": "#D1D5DB"},
                                           {"kind": "sphere", "radius": 0.09, "offset": [0, 7.05, 0], "color": "#EF4444"}]} if k == "torre_eiffel" else {})}]})
# objeto montado à mão: rádio antigo (caixa + alto-falante + antena em tubo + botões em array)
sc.append({"id": "radio", "sceneType": "three_3d", "startMs": 10000, "endMs": 12000, "setting": "stage", "note": "shape manual",
           "sky": [{"atMs": 10000, "preset": "day"}],
           "camera": [cam(10000, [0.8, 1.7, 4.2], [0, 1.2, 0]), cam(12000, [0.5, 1.7, 3.9], [0, 1.2, 0])],
           "props": [{"type": "shape", "id": "radio", "position": [0, 0.5, 0], "color": "#8A5A30", "popInAtMs": 10100, "parts": [
               {"kind": "box", "size": [1.4, 0.9, 0.6], "offset": [0, 0.45, 0]},
               {"kind": "cylinder", "radiusTop": 0.28, "radiusBottom": 0.28, "height": 0.04, "rotation": [1.5708, 0, 0], "offset": [-0.3, 0.48, 0.31], "color": "#E7D8B9"},
               {"kind": "array", "count": 3, "step": [0.18, 0, 0], "offset": [0.2, 0.3, 0.32], "of": {"kind": "sphere", "radius": 0.06, "color": "#1F2937"}},
               {"kind": "tube", "radius": 0.02, "points": [[0.5, 0.9, 0], [0.55, 1.3, 0], [0.7, 1.7, -0.1]], "color": "#D1D5DB"},
               {"kind": "sphere", "radius": 0.05, "offset": [0.7, 1.72, -0.1], "color": "#EF4444"}]}]})
graphics = [{"kind": "line_draw", "startMs": 10000, "endMs": 12000, "y": 0.24, "title": "LINE_DRAW", "viewBox": [100, 60], "width": 0.62,
             "paths": [{"d": "M10 55 Q30 50 40 30 L50 5 L60 30 Q70 50 90 55", "color": "accent", "strokeWidth": 2.2},
                       {"d": "M36 38 L64 38 M42 22 L58 22", "color": "accent", "strokeWidth": 1.6},
                       {"d": "M20 55 A30 22 0 0 1 80 55", "color": "primary", "strokeWidth": 1.4}],
             "labels": [{"text": "1889", "x": 82, "y": 14, "color": "primary"}]}]
A = "episodes/torre-eiffel-antena/audio"
sb = {"slug": "shape-kit-demo", "title": "Vitrine do kit de formas", "badge": "HISTORIA", "durationMs": 12000,
      "audio": {"narration": f"{A}/narration.mp3", "captions": f"{A}/captions.json"}, "graphics": graphics, "scenes": sc, "sfx": []}
(HERE / "storyboard.json").write_text(json.dumps(sb, ensure_ascii=False, indent=1))
print("ok")
