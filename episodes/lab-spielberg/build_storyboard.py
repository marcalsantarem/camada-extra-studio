#!/usr/bin/env python3
"""Gera storyboard.json do lab-spielberg (arco cronologico, moldura nenhuma, curto).

B-roll: só o que já estava em disco (retrato de Spielberg e letreiro da Universal); o resto é 3D + motion (plano B).
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "lab-spielberg"
EP = f"episodes/{SLUG}"
caps = json.loads((HERE / "audio/captions.json").read_text())
W = [(c["text"].strip(), c["startMs"]) for c in caps]
man = {Path(m["file"]).name if "file" in m else k: m for k, m in json.loads((HERE / "broll/manifest.json").read_text()).items()} \
    if isinstance(json.loads((HERE / "broll/manifest.json").read_text()), dict) else \
    {Path(m["file"]).name: m for m in json.loads((HERE / "broll/manifest.json").read_text())}


def at(word, n=1):
    k = 0
    for t, ms in W:
        if t.lower().strip(".,:?!…") == word:
            k += 1
            if k == n:
                return ms
    raise KeyError(word)


DUR = 42200
HOST = "padrao"


def credit(f):
    m = man.get(f, {})
    return {k: m[k] for k in ("title", "author", "source", "license", "url", "year", "site") if m.get(k)}


def host(pos=(0, 0, 0), expr=((0, "curioso"),), mov=((0, "parado"),), facing="camera", close=False, moveTo=None):
    c = {"id": "host", "species": "host", "hostVariant": HOST, "position": list(pos), "facing": facing, "closeUpExpression": close,
         "expressions": [{"atMs": a, "expression": e} for a, e in expr],
         "movements": [{"atMs": a, "movement": m} for a, m in mov]}
    if moveTo:
        c["moveTo"] = list(moveTo)
    return c


def cam(ms, pos, look=(0, 1.3, 0), fov=45, ease="inOut"):
    return {"atMs": ms, "position": list(pos), "lookAt": list(look), "fov": fov, "ease": ease}


def three(id, s, e, biome, sky, cams, chars=(), props=(), models=(), trans="whip", note="", look=None, particles=(), setting="field", tlabel=None):
    d = {"id": id, "sceneType": "three_3d", "startMs": s, "endMs": e, "transitionIn": trans, "note": note, "setting": setting,
         "biome": biome, "sky": [{"atMs": s, "preset": sky}], "camera": cams, "characters": list(chars), "props": list(props),
         "models": list(models), "labels": [], "particles": list(particles)}
    if look:
        d["look"] = look
    if tlabel:
        d["transitionLabel"] = tlabel
    return d


def broll(id, s, e, f, label, kb, trans="flash", hl=None, overlay=("chocado", "apontando"), note=""):
    d = {"id": id, "sceneType": "archival_broll", "startMs": s, "endMs": e, "transitionIn": trans, "note": note,
         "image": f"{EP}/broll/{f}", "label": label, "credit": credit(f),
         "kenBurns": {"from": dict(zip("xy", kb[0][:2]), scale=kb[0][2]), "to": dict(zip("xy", kb[1][:2]), scale=kb[1][2])},
         "highlights": hl or []}
    if overlay:
        d["hostOverlay"] = {"corner": "bottom-left", "hostVariant": HOST, "expression": overlay[0], "movement": overlay[1], "display": "sprite", "scale": 1}
    return d


def sign(id, pos, text, color="surface", rot=0.0, pop=None, flip=None, flipText=None):
    d = {"type": "sign", "id": id, "position": list(pos), "rotationY": rot, "text": text, "color": color}
    if pop is not None:
        d["popInAtMs"] = pop
    if flip is not None:
        d["flipAtMs"] = flip
        d["flipText"] = flipText
    return d


# objetos do kit de formas
def clapper(id, pos, pop):
    return {"type": "shape", "id": id, "position": list(pos), "color": "#111827", "popInAtMs": pop, "rotationY": 0.3,
            "parts": [{"kind": "box", "size": [1.2, 0.8, 0.08], "color": "#111827"},
                      {"kind": "box", "size": [1.2, 0.18, 0.08], "offset": [0, 0.52, 0], "rotation": [0, 0, 0.25], "color": "#F8FAFC"}]}


def diploma(id, pos, color, pop=None):
    d = {"type": "shape", "id": id, "position": list(pos), "color": color,
         "parts": [{"kind": "box", "size": [1.1, 0.8, 0.06], "color": "#7C5A2E"},
                   {"kind": "box", "size": [0.9, 0.6, 0.07], "offset": [0, 0, 0.01], "color": color}]}
    if pop is not None:
        d["popInAtMs"] = pop
    return d


def oscars(pop):
    return {"type": "shape", "id": "oscars", "position": [0.9, 0.75, -0.8], "color": "#F59E0B", "popInAtMs": pop, "scale": 0.45,
            "parts": [{"kind": "array", "count": 7, "step": [0.28, 0, 0], "offset": [-0.84, 0, 0],
                       "of": {"kind": "cylinder", "radiusTop": 0.07, "radiusBottom": 0.1, "height": 0.55, "color": "#F59E0B"}},
                      {"kind": "array", "count": 7, "step": [0.28, 0, 0], "offset": [-0.84, 0.33, 0],
                       "of": {"kind": "sphere", "radius": 0.08, "color": "#F59E0B"}}]}


t_notas = at("notas"); t_o = at("o"); t_steven = at("steven"); t_vai = at("vai"); t_em68 = at("em 1968")
t_a_univ = at("universal") - 104; t_ele = at("ele"); t_ai = at("aí"); t_maior = at("maior"); t_so = at("só")
t_em02 = at("em 2002"); t_a_fac = at("faculdade", 3) - 94; t_o_tcc = at("tcc") - 123; t_e = at("e", 4); t_ja = at("já")

scenes = [
    three("s01_recusado", 0, t_notas, "cidade_grande", "day",
          [cam(0, (0, 1.6, 6.5), (0, 1.3, 0), 45), cam(t_notas - 200, (0, 1.5, 5.2), (0, 1.2, 0), 42)],
          chars=[host(pos=(-1.0, 0, 0), expr=((0, "chocado"),), mov=((0, "apontando"),), facing="right")],
          props=[],
          trans="cut", note="GANCHO: portão da escola de cinema, placa vira 'RECUSADO'"),
    three("s02_boletim", t_notas, t_o, "cidade_grande", "day",
          [cam(t_notas, (0, 1.8, 6.5), (0, 1.25, 0), 42)],
          chars=[host(pos=(-1.0, 0, 0), expr=((t_notas, "desconfiado"),), mov=((t_notas, "segurando"),), facing="right")],
          note="Close do host segurando o boletim; 'C' grande em gráfico"),
    broll("s03_retrato", t_o, t_vai, "spielberg_retrato_1.jpg", "STEVEN SPIELBERG", ((0.5, 0.4, 1.05), (0.5, 0.35, 1.2)),
          hl=[{"style": "circle", "atMs": t_steven, "rect": [0.3, 0.12, 0.4, 0.45]}], note="Revelação do nome: foto real"),
    three("s04_long_beach", t_vai, t_em68, "praia", "day",
          [cam(t_vai, (0, 1.6, 7), (0, 1.3, 0), 45), cam(t_em68 - 200, (1, 1.6, 6), (0, 1.2, 0), 42)],
          chars=[host(pos=(-1.2, 0, 0), expr=((t_vai, "neutro"),), mov=((t_vai, "andando"),), moveTo=(0.2, 0, 0))],
          props=[sign("lb", (0.8, 0, -1.2), "LONG BEACH", "surface", -0.3, pop=at("long"))],
          note="Plano B do campus: host com mochila chegando à placa LONG BEACH"),
    three("s05_curta", t_em68, t_a_univ, "deserto", "sunset",
          [cam(t_em68, (0, 1.4, 6), (0, 1.1, 0), 45), cam(at("minutos") - 300, (0.8, 1.3, 4.5), (0.3, 1.0, 0), 40)],
          chars=[host(pos=(-1.0, 0, 0), expr=((t_em68, "curioso"),), mov=((t_em68, "segurando"),), facing="right")],
          props=[clapper("claquete", (0.9, 1.0, -0.2), at("faz")), sign("c68", (0.6, 0, -1.8), "1968", "accent", -0.3, pop=at("curta"))],
          note="Curta de 1968 filmado no deserto: claquete batendo"),
    broll("s06_universal", t_a_univ, t_ele, "universal_studios_1.jpg", "UNIVERSAL STUDIOS", ((0.5, 0.5, 1.05), (0.45, 0.5, 1.2)),
          overlay=("chocado", "apontando"), note="Prova real: a Universal; contrato de 7 anos em gráfico"),
    three("s07_larga", t_ele, t_ai, "cidade_grande", "day",
          [cam(t_ele, (0, 1.8, 7), (0, 1.3, 0), 45)],
          chars=[host(pos=(0, 0, 0), expr=((t_ele, "sorrindo"),), mov=((t_ele, "pulando"),))],
          props=[sign("fac", (-0.8, 0, -1.2), "FACULDADE", "surface", 0.3, flip=at("larga"), flipText="TCHAU")],
          note="Gag: placa FACULDADE vira TCHAU, host pulando"),
    three("s08_sucessos", t_ai, t_maior, "cidade_grande", "night",
          [cam(t_ai, (0, 2.0, 9), (0, 1.6, 0), 48), cam(at("jurassic"), (0, 1.8, 7), (0, 1.5, 0), 44)],
          chars=[host(pos=(-1.4, 0, 0.5), expr=((t_ai, "chocado"),), mov=((t_ai, "apontando"),), facing="right")],
          props=[sign("f1", (-0.3, 0, -1.4), "TUBARÃO", "primary", 0.1, pop=at("tubarão")),
                 sign("f2", (0.7, 0, -1.8), "E.T.", "accent", -0.1, pop=at("e.t")),
                 sign("f3", (1.6, 0, -2.3), "JURASSIC", "surface", -0.3, pop=at("jurassic"))],
          note="Três 'cartazes' surgindo em sequência na tela grande do estádio à noite"),
    three("s09_bilheteria", t_maior, t_so, "cidade_grande", "night",
          [cam(t_maior, (0, 1.6, 6.5), (0, 1.3, 0), 45), cam(t_so - 300, (0, 1.5, 5.2), (0, 1.2, 0), 42)],
          chars=[host(pos=(-1.0, 0, 0), expr=((t_maior, "chocado"),), mov=((t_maior, "parado"),))],
          note="Bilheteria: contador de dólares subindo"),
    three("s10_sem_diploma", t_so, t_em02, "cidade_pequena", "day",
          [cam(t_so, (0, 1.9, 6.8), (0.3, 1.2, -0.5), 42), cam(at("formou"), (0, 1.65, 2.8), (0, 1.65, 0), 35)],
          chars=[host(pos=(-0.8, 0, 0), expr=((t_so, "neutro"), (at("formou"), "suando_frio")), mov=((t_so, "parado"),))],
          props=[diploma("vazio", (0.9, 1.4, -0.8), "#F8FAFC")],
          trans="cut", note="Virada: moldura de diploma vazia; host suando frio"),
    three("s11_volta", t_em02, t_a_fac, "praia", "day",
          [cam(t_em02, (0, 1.6, 7), (0, 1.3, 0), 45)],
          chars=[host(pos=(-1.4, 0, 0), expr=((t_em02, "curioso"),), mov=((t_em02, "andando"),), moveTo=(0, 0, 0))],
          props=[sign("lb2", (0.8, 0, -1.2), "LONG BEACH", "surface", -0.3)],
          look={"saturation": -0.1}, trans="zoom",
          note="Volta para a mesma placa LONG BEACH, mais velho (rima com s04)"),
    three("s12_trabalho", t_a_fac, t_o_tcc, "cidade_pequena", "day",
          [cam(t_a_fac, (0, 1.6, 5.5), (0, 1.2, 0), 42)],
          chars=[host(pos=(-1.0, 0, 0), expr=((t_a_fac, "curioso"),), mov=((t_a_fac, "segurando"),), facing="right")],
          props=[sign("tf", (1.0, 0, -0.6), "TRABALHO FINAL", "surface", -0.3, pop=at("trabalho"))],
          note="Entrega do trabalho final"),
    three("s13_oscars", t_o_tcc, t_e, "cidade_pequena", "day",
          [cam(t_o_tcc, (0, 1.5, 5), (0.5, 1.0, -0.4), 40), cam(at("oscars"), (0.6, 1.3, 3.8), (0.8, 1.0, -0.4), 36)],
          chars=[host(pos=(-1.0, 0, 0), expr=((t_o_tcc, "chocado"),), mov=((t_o_tcc, "apontando"),), facing="right")],
          props=[oscars(at("sete", 2))],
          note="Punch: 7 estatuetas douradas brotam na mesa; carimbo APROVADO"),
    three("s14_honorario", t_e, DUR, "cidade_grande", "day",
          [cam(t_e, (0, 1.6, 6.5), (0, 1.3, 0), 45), cam(t_ja, (0, 1.6, 6.0), (0, 1.3, 0), 44)],
          chars=[host(pos=(-1.0, 0, 0), expr=((t_e, "desconfiado"), (at("honorário"), "chocado")), mov=((t_e, "apontando"),), facing="right")],
          props=[diploma("hon", (0.9, 1.6, -0.7), "#F59E0B", pop=at("diploma"))],
          trans="zoom", note="Loop: volta ao portão do gancho (RECUSADO) e surge o diploma dourado HONORÁRIO 1994"),
]

g = [
    {"kind": "title_card", "startMs": 300, "endMs": t_notas - 100, "y": 0.16, "title": "ESCOLA DE CINEMA", "subtitle": "UNIVERSITY OF SOUTHERN CALIFORNIA", "color": "surface"},
    {"kind": "title_card", "startMs": t_notas + 100, "endMs": t_o - 100, "y": 0.16, "title": "NOTAS: C", "subtitle": "MEDIANAS", "color": "surface"},
    {"kind": "stat", "startMs": at("contrato"), "endMs": t_ele - 100, "y": 0.45, "value": 7, "suffix": " ANOS", "label": "CONTRATO COM A UNIVERSAL", "color": "accent", "countMs": 500},
    {"kind": "stat", "startMs": t_maior + 100, "endMs": t_so - 100, "y": 0.18, "value": 11, "prefix": "US$ ", "suffix": " BI", "label": "BILHETERIA DOS FILMES DELE", "color": "accent", "countMs": 900},
    {"kind": "year_counter", "startMs": t_em02 + 100, "endMs": t_a_fac - 100, "y": 0.18, "from": 1969, "to": 2002, "label": "33 ANOS DEPOIS"},
    {"kind": "title_card", "startMs": at("lista"), "endMs": t_o_tcc - 100, "y": 0.16, "title": "A LISTA DE SCHINDLER", "subtitle": "ACEITO COMO TRABALHO FINAL", "color": "accent"},
    {"kind": "title_card", "startMs": at("diploma") + 200, "endMs": DUR - 100, "y": 0.16, "title": "JÁ EM 1994", "subtitle": "DIPLOMA HONORÁRIO DA ESCOLA QUE RECUSOU", "color": "accent"},
]
stamps = [
    {"atMs": at("recusou"), "toMs": t_notas - 100, "text": "RECUSADO", "color": "primary", "x": 0.5, "y": 0.5, "rotation": -8, "size": 96},
    {"atMs": at("oscars"), "toMs": t_e - 100, "text": "APROVADO", "color": "accent", "x": 0.5, "y": 0.22, "rotation": -6, "size": 96},
]


def sfx(id, ms, vol=0.8, word=None):
    d = {"id": id, "atMs": ms, "volume": vol}
    if word:
        d["word"] = word
    return d


fx = [
    sfx("stamp_hit", at("recusou"), 0.9, "recusou"), sfx("whoosh_fast", t_notas, 0.55), sfx("record_scratch", t_o, 0.7),
    sfx("camera_click", t_steven, 0.7, "steven"), sfx("vine_boom_soft", at("spielberg") + 100, 0.6),
    sfx("whoosh_fast", t_vai, 0.55), sfx("pop_in", at("long"), 0.6, "long"),
    sfx("whoosh_fast", t_em68, 0.55), sfx("wood_splinter", at("faz") + 80, 0.6), sfx("camera_click", at("curta"), 0.6, "curta"),
    sfx("whoosh_heavy", t_a_univ, 0.6), sfx("cash_register", at("contrato"), 0.7, "contrato"),
    sfx("boing", at("larga"), 0.7, "larga"), sfx("whoosh_fast", t_ai, 0.55),
    sfx("pop_in", at("tubarão"), 0.7, "tubarão"), sfx("pop_in", at("e.t"), 0.7), sfx("pop_in", at("jurassic"), 0.7, "jurassic"),
    sfx("cash_tick", t_maior + 150, 0.7), sfx("cash_register", at("história"), 0.7, "história"),
    sfx("record_scratch", t_so, 0.85, "só"), sfx("sweat_drop", at("formou"), 0.7, "formou"),
    sfx("tape_rewind", t_em02 - 200, 0.7), sfx("whoosh_fast", t_a_fac, 0.55),
    sfx("ding_idea", at("lista"), 0.6, "lista"), sfx("sub_bass_drop", at("oscars"), 0.6), sfx("stamp_hit", at("oscars") + 100, 0.9, "oscars"),
    sfx("whoosh_heavy", t_e, 0.6), sfx("crowd_gasp", at("honorário"), 0.6, "honorário"), sfx("stamp_hit", at("em 1994"), 0.8),
]

sb = {
    "slug": SLUG, "title": "Recusado na escola de cinema, virou Spielberg", "badge": "HISTORIA", "hostVariant": HOST,
    "brandWatermark": True, "arco": "cronologico", "moldura": "nenhuma", "formato": "curto", "durationMs": DUR,
    "audio": {"narration": f"{EP}/audio/narration.mp3", "captions": f"{EP}/audio/captions.json", "bgm": {"id": "bgm_quirky", "volume": 0.2}},
    "emphasis": [{"word": w, "color": c} for w, c in [("recusou", "primary"), ("spielberg", "accent"), ("universal", "accent"), ("nunca", "primary"),
                                                       ("schindler", "accent"), ("oscars", "accent"), ("honorário", "accent"), ("1994", "accent")]],
    "scenes": scenes, "graphics": g, "stamps": stamps, "sfx": sorted(fx, key=lambda x: x["atMs"]),
}
(HERE / "storyboard.json").write_text(json.dumps(sb, ensure_ascii=False, indent=2))
print("ok", len(scenes), "cenas")
