#!/usr/bin/env python3
"""Piloto projeto-pombo-25s (estrutura classica, 25s): teste das técnicas de retenção no roteiro.
Gancho em 3 camadas (míssil + carimbo + fala), loop aberto em 'piloto', final que volta ao primeiro quadro."""
import json, math, pathlib
HERE = pathlib.Path(__file__).parent
S = "episodes/projeto-pombo-25s"
CREDIT = {"title": "B.F. Skinner - Project Orcon (filme)", "author": "Naval Research Laboratory (EUA)", "source": "Internet Archive",
          "license": "Domínio público (obra do governo dos EUA)", "url": "https://archive.org/details/bf-skinner-project-orcon", "year": "c. 1948–1953"}
E = lambda *a: [{"atMs": t, "expression": e} for t, e in zip(a[::2], a[1::2])]
A = lambda *a: [{"atMs": t, "action": e} for t, e in zip(a[::2], a[1::2])]
M = lambda *a: [{"atMs": t, "movement": e} for t, e in zip(a[::2], a[1::2])]
cam = lambda t, p, l, fov=45, ease="inOut": {"atMs": t, "position": p, "lookAt": l, "fov": fov, "ease": ease}
def ch(id, pos, color, ex, ac, **kw):
    return {"id": id, "position": pos, "bodyColor": color, "facing": kw.pop("facing", "camera"), "expressions": ex, "actions": ac, **kw}
pombo = lambda id, pos, ex, ac, **kw: ch(id, pos, "#A3ACB9", ex, ac, species="pigeon", scale=kw.pop("scale", 0.5), facing=kw.pop("facing", "right"), **kw)
skinner = lambda pos, ex, ac, **kw: ch("skinner", pos, "#E5E7EB", ex, ac, accessories=["oculos"], outfit="gravata", outfitColor="#1E3A8A", **kw)
general = lambda pos, ex, ac: ch("general", pos, "#6B6B3A", ex, ac, accessories=["quepe", "bigode"], outfit="colete", outfitColor="#4B4B28")
host = lambda pos, ex, mv, **kw: {"id": "host", "species": "host", "hostVariant": "cientista", "position": pos, "facing": kw.pop("facing", "camera"),
                                  "scale": kw.pop("scale", 1.0), "expressions": ex, "movements": mv, **kw}
WAR = {"saturation": -0.2, "contrast": 0.12, "vignette": 0.55, "bloom": 0.6}
H = math.pi / 2

# Míssil planador montado com o kit de formas: corpo em lathe deitado no eixo x (bico em +x), aletas em array radial, cabine aberta
def missil(id, pos, **kw):
    return {"type": "shape", "id": id, "position": pos, "color": "#9CA3AF", **kw, "parts": [
        {"kind": "lathe", "profile": [[0, 0], [0.3, 0.12], [0.34, 1.5], [0.3, 2.3], [0.16, 2.85], [0, 3.05]], "sides": 24,
         "rotation": [0, 0, -H], "offset": [-1.5, 0, 0]},
        {"kind": "lathe", "profile": [[0.161, 2.85], [0, 3.05]], "sides": 24, "rotation": [0, 0, -H], "offset": [-1.49, 0, 0], "color": "#EF4444"},
        {"kind": "array", "count": 4, "radial": 0.28, "rotation": [0, 0, -H], "offset": [-1.35, 0, 0],
         "of": {"kind": "extrude", "outline": [[0, 0], [0, 0.55], [0.42, -0.05], [0.42, -0.15], [0, -0.15]], "depth": 0.05, "bevel": 0.01,
                "rotation": [0, -H, 0], "color": "#4B5563"}},
        {"kind": "cylinder", "radiusTop": 0.2, "radiusBottom": 0.24, "height": 0.12, "offset": [0.75, 0.3, 0], "color": "#1F2937"},
        {"kind": "array", "count": 2, "step": [0, 0, 0.62], "offset": [-0.1, 0, -0.31],
         "of": {"kind": "box", "size": [0.9, 0.04, 0.5], "rotation": [0, 0, 0], "color": "#6B7280"}},
    ]}
def tela(x, z, y=1.0, w=0.7, text="◎ NAVIO"):
    return ([{"type": "block", "id": f"tela{x}", "shape": "box", "position": [x, y, z], "size": [w + 0.12, w * 0.75 + 0.12, 0.12], "color": "#1F2937"}],
            [{"text": text, "position": [x, y, z + 0.065], "size": [w, w * 0.75], "bg": "#0B2A1F", "fg": "#4ADE80", "border": "#4ADE80", "glow": True, "font": "mono"}])

def abertura(id, t0, t1, note, reveal, extra_chars=(), trans=None):
    """Mesma composição no gancho e no final (loop): míssil no céu, close na cabine com o pombo piloto."""
    d = {"id": id, "sceneType": "three_3d", "startMs": t0, "endMs": t1, "setting": "field", "note": note,
         "sky": [{"atMs": t0, "preset": "day"}],
         "camera": [cam(t0, [0.6, 2.6, 8.2], [0, 2.3, 0], 46), cam(reveal, [1.5, 2.8, 3.4], [0.7, 2.45, 0.36], 42, "whip"),
                    cam(t1, [1.45, 2.8, 3.2], [0.7, 2.45, 0.36], 42, "linear")],
         "props": [missil("missil", [0, 2.1, 0], rotationY=-0.5, moveTo=[0.15, 2.18, 0], moveFromMs=t0, moveToMs=t1)],
         "characters": [pombo("piloto", [0.66 + 0.08, 2.42, 0.36], E(t0, "olhar_fixo", reveal, "desconfiado"), A(t0, "idle"), scale=0.34, accessories=["capacete_aviador"]),
                        *extra_chars],
         "particles": [{"atMs": reveal, "kind": "sparkle", "position": [0.74, 2.8, 0.36], "count": 16, "scale": 0.5}]}
    if trans: d["transitionIn"] = trans
    return d

sc = []
# 1 GANCHO (3 camadas): míssil + "PILOTO?" + fala; revela o pombo em "pombo"
sc.append(abertura("gancho", 0, 3350, "Esse míssil tinha piloto. Era um pombo.", 1986))
# 2 quem: Skinner, Segunda Guerra
p2, l2 = tela(1.0, -0.6, text="◎ NAVIO")
sc.append({"id": "skinner", "sceneType": "three_3d", "startMs": 3350, "endMs": 5000, "setting": "hangar", "transitionIn": "whip", "look": WAR,
  "note": "Na Segunda Guerra, o psicólogo Skinner", "sky": [{"atMs": 3350, "preset": "day"}],
  "camera": [cam(3350, [0.2, 1.5, 5.4], [0.2, 1.25, 0], 46), cam(5000, [0.2, 1.45, 4.8], [0.2, 1.25, 0], 46, "linear")],
  "props": p2, "labels": l2,
  "characters": [skinner([-0.4, 0, 0], E(3350, "pensativo", 4746, "sorrindo"), A(3350, "idle", 4746, "point"), facing="right"),
                 pombo("p1", [0.75, 0, 0.2], E(3350, "olhar_fixo"), A(3350, "idle"), scale=0.45)]})
# 3 a prova real: o pombo bicando a imagem do navio
sc.append({"id": "tela", "sceneType": "archival_broll", "startMs": 5000, "endMs": 7900, "note": "treinou pombos pra bicar a imagem do navio numa telinha.",
  "image": f"{S}/broll/tela_navio.jpg", "video": {"src": f"{S}/broll/tela_navio.mp4", "fromSec": 0}, "credit": CREDIT,
  "label": "[ FILME REAL · MARINHA ]",
  "kenBurns": {"from": {"x": 0.5, "y": 0.5, "scale": 1.25}, "to": {"x": 0.5, "y": 0.5, "scale": 1.45}},
  "highlights": [{"atMs": 5775, "rect": [0.38, 0.45, 0.3, 0.45], "color": "accent", "style": "circle", "label": "O POMBO"},
                 {"atMs": 6486, "rect": [0.05, 0.42, 0.3, 0.14], "color": "primary", "style": "lens"}],
  "hostOverlay": {"corner": "bottom-left", "hostVariant": "cientista", "movement": "apontando", "expression": "curioso", "display": "sprite", "scale": 0.8}})
# 4 cada bicada virava o míssil
p4, l4 = tela(0.55, -0.3, y=0.75, w=0.62)
sc.append({"id": "bicada", "sceneType": "three_3d", "startMs": 7900, "endMs": 9900, "setting": "stage", "transitionIn": "flash",
  "note": "Cada bicada virava o míssil.", "sky": [{"atMs": 7900, "preset": "day"}],
  "camera": [cam(7900, [0, 1.55, 4.4], [0.1, 1.15, 0]), cam(8611, [0.3, 1.5, 3.8], [0.2, 1.1, 0], 44, "whip"), cam(9900, [0.3, 1.5, 3.6], [0.2, 1.1, 0], 44, "linear")],
  "props": [{**p, "position": [p["position"][0], p["position"][1] + 0.5, p["position"][2]]} for p in p4],
  "labels": [{**l, "position": [l["position"][0], l["position"][1] + 0.5, l["position"][2]]} for l in l4],
  "characters": [pombo("p1", [-0.15, 0.5, 0.1], E(7900, "furioso"), A(7900, "idle", 8207, "point"), scale=0.55)]})
# 5 três pombos, voto 2 × 1
sc5p, sc5l = [], []
for x in (-1.1, 0, 1.1):
    pp, ll = tela(x, -0.5, y=1.05, w=0.6, text="◎ NAVIO" if x else "◎ ???")
    sc5p += pp; sc5l += ll
sc.append({"id": "voto", "sceneType": "three_3d", "startMs": 9900, "endMs": 13500, "setting": "hangar", "transitionIn": "zoom", "look": WAR,
  "note": "E eram três: se um errasse, os outros dois ganhavam no voto.", "sky": [{"atMs": 9900, "preset": "day"}],
  "camera": [cam(9900, [0, 1.4, 5.6], [0, 1.0, 0], 48), cam(10976, [0.1, 1.25, 3.4], [0, 0.9, 0], 44, "whip"), cam(12525, [0, 1.4, 5.4], [0, 1.0, 0], 48, "whip"),
             cam(13500, [0, 1.4, 5.2], [0, 1.0, 0], 48, "linear")],
  "props": sc5p, "labels": sc5l,
  "characters": [pombo("pe", [-1.1, 0, 0.3], E(9900, "olhar_fixo", 12611, "sorrindo"), A(9900, "idle", 12611, "cheer"), scale=0.45),
                 pombo("pm", [0, 0, 0.3], E(9900, "olhar_fixo", 10976, "suando_frio"), A(9900, "idle"), scale=0.45),
                 pombo("pd", [1.1, 0, 0.3], E(9900, "olhar_fixo", 12611, "sorrindo"), A(9900, "idle", 12611, "cheer"), scale=0.45)]})
# 6 os generais não confiaram
sc.append({"id": "generais", "sceneType": "three_3d", "startMs": 13500, "endMs": 15400, "setting": "hangar", "transitionIn": "whip", "look": WAR,
  "note": "Os generais não confiaram.", "sky": [{"atMs": 13500, "preset": "storm"}],
  "camera": [cam(13500, [0, 1.75, 5.0], [0, 1.6, 0], 46), cam(15400, [0, 1.7, 4.5], [0, 1.6, 0], 46, "linear")],
  "characters": [general([-0.4, 0, 0], E(13500, "desconfiado", 14140, "furioso"), A(13500, "idle", 14140, "point")),
                 pombo("p1", [0.7, 0, 0.3], E(13500, "neutro", 14303, "suando_frio"), A(13500, "idle"), scale=0.45, facing="left")]})
# 7 a Marinha tentou de novo (filme real)
sc.append({"id": "orcon", "sceneType": "archival_broll", "startMs": 15400, "endMs": 18550, "note": "Em 1948, a Marinha tentou de novo.",
  "image": f"{S}/broll/orcon_titulo.jpg", "video": {"src": f"{S}/broll/orcon_titulo.mp4", "fromSec": 0}, "credit": CREDIT,
  "label": "[ PROJETO ORCON · MARINHA ]", "transitionIn": "flash",
  "kenBurns": {"from": {"x": 0.5, "y": 0.45, "scale": 1.1}, "to": {"x": 0.5, "y": 0.45, "scale": 1.3}},
  "highlights": [{"atMs": 16976, "rect": [0.15, 0.62, 0.7, 0.18], "color": "accent", "style": "lens"}]})
# 8 o desfecho: 1953, a eletrônica fica confiável (painel de radar/eletrônica feito com o kit de formas)
eletronica = {"type": "shape", "id": "eletronica", "position": [0.75, 0, -0.4], "rotationY": -0.35, "color": "#374151", "popInAtMs": 20544, "parts": [
  {"kind": "box", "size": [1.1, 1.3, 0.6], "offset": [0, 0.65, 0]},
  {"kind": "array", "count": 3, "step": [0.28, 0, 0], "offset": [-0.28, 1.0, 0.31], "of": {"kind": "sphere", "radius": 0.07, "color": "#22C55E"}},
  {"kind": "box", "size": [0.8, 0.35, 0.03], "offset": [0, 0.6, 0.31], "color": "#06B6D4"},
  {"kind": "cylinder", "radiusTop": 0.04, "radiusBottom": 0.06, "height": 0.6, "offset": [0, 1.6, 0], "color": "#9CA3AF"},
  {"kind": "lathe", "profile": [[0, 0], [0.35, 0.06], [0.6, 0.22]], "sides": 24, "rotation": [1.2, 0, 0], "offset": [0, 1.95, 0.05], "color": "#D1D5DB"},
]}
sc.append({"id": "eletronica", "sceneType": "three_3d", "startMs": 18550, "endMs": 22300, "setting": "hangar", "transitionIn": "whip", "look": WAR,
  "note": "Até 1953, quando a eletrônica ficou confiável.", "sky": [{"atMs": 18550, "preset": "day"}],
  "camera": [cam(18550, [0, 1.5, 5.6], [0.1, 1.2, 0], 48), cam(20544, [0.2, 1.5, 4.9], [0.15, 1.3, -0.2], 46, "whip"), cam(22300, [0.2, 1.5, 4.7], [0.15, 1.3, -0.2], 46, "linear")],
  "props": [eletronica], "particles": [{"atMs": 20544, "kind": "sparkle", "position": [0.75, 1.9, -0.4], "count": 24, "scale": 0.6}],
  "characters": [pombo("p1", [-0.4, 0, 0.3], E(18550, "neutro", 20544, "chocado", 21236, "suando_frio"), A(18550, "idle", 21236, "panic"), scale=0.5, facing="right")]})
# 9 LOOP: volta ao primeiro quadro; o pombo perde o emprego de piloto
sc.append(abertura("loop", 22300, 25500, "E o pombo perdeu o emprego de piloto.", 22890, trans="whip",
                   extra_chars=[host([-0.6, 2.18, -0.3], E(22300, "curioso", 22890, "chocado"), M(22300, "apontando"), scale=0.32, facing="right")]))
# no final o piloto sua frio (perdeu o emprego)
sc[-1]["characters"][0]["expressions"] = E(22300, "desconfiado", 22890, "suando_frio")

graphics = [
  {"kind": "title_card", "startMs": 3428, "endMs": 4960, "title": "PROJETO POMBO", "subtitle": "SEGUNDA GUERRA · B. F. SKINNER", "y": 0.2, "color": "secondary"},
  {"kind": "flow_nodes", "startMs": 7967, "endMs": 9850, "y": 0.2, "title": "COMO PILOTAVA", "accentColor": "secondary",
   "nodes": [{"label": "BICADA", "atMs": 7967}, {"label": "TELA", "atMs": 8207}, {"label": "LEME", "atMs": 8611}]},
  {"kind": "callout", "startMs": 10976, "endMs": 12200, "text": "ERROU", "x": 0.5, "targetY": 0.52, "y": 0.3, "side": "right"},
  {"kind": "before_after", "startMs": 18890, "endMs": 22250, "y": 0.2, "title": "QUEM PILOTA?", "switchAtMs": 20544,
   "before": {"label": "1948", "value": "POMBO", "color": "#F59E0B"}, "after": {"label": "1953", "value": "ELETRÔNICA", "color": "#06B6D4"}},
]
stamps = [
  {"atMs": 988, "toMs": 1960, "text": "PILOTO?", "color": "accent", "x": 0.5, "y": 0.24, "rotation": -6, "size": 96},
  {"atMs": 2294, "toMs": 3330, "text": "POMBO", "color": "primary", "x": 0.5, "y": 0.24, "rotation": 6, "size": 110},
  {"atMs": 12611, "toMs": 13480, "text": "2 × 1", "color": "accent", "x": 0.5, "y": 0.24, "rotation": -5, "size": 120},
  {"atMs": 14303, "toMs": 15380, "text": "CANCELADO\n1944", "color": "primary", "x": 0.5, "y": 0.2, "rotation": -8, "size": 92},
  {"atMs": 15457, "toMs": 18530, "text": "1948", "color": "accent", "x": 0.5, "y": 0.3, "rotation": 4, "size": 110},
  {"atMs": 22890, "toMs": 25480, "text": "EX-PILOTO", "color": "primary", "x": 0.5, "y": 0.24, "rotation": -6, "size": 100},
]
sfx = [
  {"id": "whoosh_heavy", "atMs": 0, "volume": 0.45}, {"id": "pop_in", "atMs": 988, "volume": 0.5, "word": "piloto"},
  {"id": "whoosh_fast", "atMs": 1950, "volume": 0.5}, {"id": "vine_boom_soft", "atMs": 2294, "volume": 0.6, "word": "pombo"},
  {"id": "whoosh_fast", "atMs": 3320, "volume": 0.45}, {"id": "ding_idea", "atMs": 4746, "volume": 0.4, "word": "Skinner"},
  {"id": "camera_click", "atMs": 4980, "volume": 0.6}, {"id": "boing", "atMs": 5775, "volume": 0.45, "word": "bicar"},
  {"id": "pop_in", "atMs": 6486, "volume": 0.45, "word": "navio"},
  {"id": "whoosh_fast", "atMs": 7880, "volume": 0.45}, {"id": "boing", "atMs": 8207, "volume": 0.5, "word": "bicada"},
  {"id": "slide_whistle_up", "atMs": 8611, "volume": 0.4, "word": "virava"},
  {"id": "whoosh_fast", "atMs": 9880, "volume": 0.45}, {"id": "pop_in", "atMs": 10246, "volume": 0.5, "word": "três"},
  {"id": "record_scratch", "atMs": 10976, "volume": 0.5, "word": "errasse"}, {"id": "sweat_drop", "atMs": 11300, "volume": 0.5},
  {"id": "stamp_hit", "atMs": 12611, "volume": 0.8, "word": "voto"},
  {"id": "whoosh_heavy", "atMs": 13480, "volume": 0.45}, {"id": "stamp_hit", "atMs": 14303, "volume": 0.85, "word": "confiaram"},
  {"id": "camera_click", "atMs": 15380, "volume": 0.6}, {"id": "sub_bass_drop", "atMs": 15457, "volume": 0.5, "word": "1948"},
  {"id": "whoosh_fast", "atMs": 18530, "volume": 0.5}, {"id": "tension_riser", "atMs": 18650, "volume": 0.35},
  {"id": "ding_idea", "atMs": 20544, "volume": 0.5, "word": "eletrônica"}, {"id": "sweat_drop", "atMs": 21236, "volume": 0.5, "word": "confiável"},
  {"id": "whoosh_heavy", "atMs": 22280, "volume": 0.5}, {"id": "record_scratch", "atMs": 22890, "volume": 0.5, "word": "perdeu"},
  {"id": "vine_boom_soft", "atMs": 23678, "volume": 0.6, "word": "piloto"},
]
sb = {"slug": "projeto-pombo-25s", "title": "O míssil pilotado por pombos (piloto 25s, teste de roteiro)", "badge": "HISTORIA", "estrutura": "classica",
      "hostVariant": "cientista", "brandWatermark": True, "brandOutro": {"durationMs": 1200, "tagline": "@camadaextratv"}, "durationMs": 25500,
      "audio": {"narration": f"{S}/audio/narration.mp3", "captions": f"{S}/audio/captions.json", "bgm": {"id": "bgm_quirky", "volume": 0.18}},
      "emphasis": [{"word": w, "color": c} for w, c in [("piloto", "accent"), ("pombo", "primary"), ("skinner", "accent"), ("navio", "primary"),
                   ("bicada", "accent"), ("três", "accent"), ("voto", "primary"), ("confiaram", "primary"), ("marinha", "accent"), ("eletrônica", "accent"), ("emprego", "primary")]],
      "stamps": stamps, "graphics": graphics, "scenes": sc, "sfx": sfx}
(HERE / "storyboard.json").write_text(json.dumps(sb, ensure_ascii=False, indent=1))
print("ok", len(sc), "cenas")
