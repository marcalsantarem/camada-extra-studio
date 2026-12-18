#!/usr/bin/env python3
"""Gera storyboard.json do lab-arvores-estrelas (arco comparacao, moldura nenhuma, curto, sem B-roll baixado: tudo 3D + motion)."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "lab-arvores-estrelas"
caps = json.loads((HERE / "audio/captions.json").read_text())
W = [(c["text"].strip(), c["startMs"]) for c in caps]

def at(word, n=1):
    """startMs da n-ésima ocorrência da palavra (sem pontuação, minúsculas)."""
    k = 0
    for t, ms in W:
        if t.lower().strip(".,:?!…") == word:
            k += 1
            if k == n:
                return ms
    raise KeyError(word)

DUR = 42100
HOST = "cientista"

def host(pos=(0, 0, 0), expr=((0, "curioso"),), mov=((0, "parado"),), close=False, facing="camera", moveTo=None):
    c = {"id": "host", "species": "host", "hostVariant": HOST, "position": list(pos), "facing": facing,
         "closeUpExpression": close,
         "expressions": [{"atMs": a, "expression": e} for a, e in expr],
         "movements": [{"atMs": a, "movement": m} for a, m in mov]}
    if moveTo:
        c["moveTo"] = list(moveTo)
    return c

def cam(ms, pos, look, fov=45, ease="inOut"):
    return {"atMs": ms, "position": list(pos), "lookAt": list(look), "fov": fov, "ease": ease}

def three(id, s, e, biome, sky, cams, chars=(), props=(), models=(), labels=(), trans="whip", note="", look=None, particles=(), setting="field", tlabel=None):
    d = {"id": id, "sceneType": "three_3d", "startMs": s, "endMs": e, "transitionIn": trans, "note": note,
         "setting": setting, "biome": biome, "sky": [{"atMs": s, "preset": sky}] if isinstance(sky, str) else sky,
         "camera": cams, "characters": list(chars), "props": list(props), "models": list(models), "labels": list(labels),
         "particles": list(particles)}
    if look: d["look"] = look
    if tlabel: d["transitionLabel"] = tlabel
    return d

# marcos de tempo pela fala
t_de = at("de"); t_do = at("do", 2); t_da = at("dá"); t_mesmo = at("mesmo"); t_espera = at("espera")
t_em = at("em 2015"); t_com = at("com"); t_antes = at("antes"); t_so = at("só"); t_nesse = at("nesse")
t_mais_final = at("mais", 5); t_por = at("por"); t_ate = at("até")

sat = {"type": "shape", "id": "satelite", "position": [0, 4.2, -2], "color": "#CBD5E1", "spin": 0.05,
       "moveTo": [1.2, 4.3, -2], "moveFromMs": t_em, "moveToMs": t_com,
       "parts": [
           {"kind": "box", "size": [0.8, 0.8, 1.1], "color": "#E5E7EB"},
           {"kind": "box", "size": [2.2, 0.05, 0.8], "offset": [-1.55, 0, 0], "color": "#1E3A8A"},
           {"kind": "box", "size": [2.2, 0.05, 0.8], "offset": [1.55, 0, 0], "color": "#1E3A8A"},
           {"kind": "cylinder", "radiusTop": 0.05, "radiusBottom": 0.35, "height": 0.4, "offset": [0, -0.6, 0], "rotation": [3.1416, 0, 0], "color": "#F59E0B"}]}

tree_row = [{"id": f"arv{i}", "model": "lp.tree_oak", "position": [-3 + i * 1.5, 0, -3 - (i % 2)], "height": 4.5} for i in range(5)]
sink = [dict(t, moveTo=[t["position"][0], -6, t["position"][2]], moveFromMs=at("corta") + 250 * i, moveToMs=at("corta") + 250 * i + 600)
        for i, t in enumerate(tree_row[:3])]
sink += tree_row[3:]

scenes = [
    three("s01_gancho", 0, t_de, "ceu_estrelado", "night",
          [cam(0, (0, 1.5, 6.5), (0, 1.2, 0), 45), cam(1300, (0, 1.5, 6.2), (0, 1.2, 0), 45), cam(1658, (0, 1.0, 7.5), (0, 16, -6), 50, "whip")],
          chars=[host(pos=(-0.9, 0, 0), expr=((0, "chocado"),), mov=((0, "apontando"),))],
          models=[{"id": "p1", "model": "lp.tree_pine_tall", "position": [-2.6, 0, -2.5], "height": 7},
                  {"id": "p2", "model": "lp.tree_pine_tall", "position": [2.6, 0, -3], "height": 7.5}],
          trans="cut", note="GANCHO em 3 camadas: floresta sob a Via Láctea, host chocado apontando para cima; câmera inclina do host para o céu"),
    three("s02_galaxia", t_de, t_do, "espaco", "night",
          [cam(t_de, (0, 2, 8), (0, 3, -20), 55), cam(t_ate, (0, 2.2, 6), (0, 3.5, -20), 48)],
          note="De um lado: a galáxia. Céu cheio em órbita, push-in lento"),
    three("s03_arvores", t_do, t_da, "floresta", "day",
          [cam(t_do, (0, 18, 16), (0, 0, 0), 50), cam(at("três"), (0, 11, 11), (0, 1, 0), 48, "whip")],
          note="Do outro: as árvores. Plano aéreo da floresta, mergulho no 'três'"),
    three("s04_por_pessoa", t_da, t_mesmo, "floresta", "day",
          [cam(t_da, (0, 1.6, 6.5), (0, 1.4, 0), 45), cam(at("cada"), (0.8, 1.6, 5.5), (0, 1.15, 0), 42)],
          chars=[host(pos=(-0.9, 0, 0), expr=((t_da, "curioso"), (at("cada"), "sorrindo")), mov=((t_da, "parado"), (at("cada"), "apontando")))],
          props=[{"type": "sign", "id": "sua1", "position": [-1.3, 0, -1.6], "rotationY": 0.3, "text": "SUA", "color": "accent", "popInAtMs": at("trezentas")},
                 {"type": "sign", "id": "sua2", "position": [1.3, 0, -1.9], "rotationY": -0.3, "text": "SUA", "color": "accent", "popInAtMs": at("setenta")},
                 {"type": "sign", "id": "sua3", "position": [0, 0, -3.2], "text": "SUA TAMBÉM", "color": "accent", "popInAtMs": at("pessoa")}],
          note="Gag: placas 'SUA' brotando nas árvores em volta do host", trans="whip"),
    three("s05_sete_vezes", t_mesmo, t_espera, "ceu_estrelado", "night",
          [cam(t_mesmo, (0, 3, 12), (0, 2.5, 0), 50), cam(at("sete"), (0, 2.2, 8), (0, 1.7, 0), 46)],
          chars=[host(pos=(1.2, 0, 0), expr=((t_mesmo, "curioso"), (at("sete"), "chocado")), mov=((t_mesmo, "parado"), (at("sete"), "pulando")))],
          models=[{"id": f"pf{i}", "model": "lp.tree_pine", "position": [-3 + i * 0.9, 0, -2 - i % 2], "height": 4} for i in range(5)],
          note="Comparação lado a lado: barras árvores × estrelas sobre plano aberto noturno"),
    three("s06_quem_contou", t_espera, t_em, "floresta", "day",
          [cam(t_espera, (0, 1.65, 2.6), (0, 1.65, 0), 35), cam(at("quem"), (0.4, 1.6, 2.3), (0, 1.65, 0), 35)],
          chars=[host(expr=((t_espera, "desconfiado"),), mov=((t_espera, "segurando"),), close=True)],
          trans="cut", note="Pergunta de virada: close desconfiado do host"),
    three("s07_satelite", t_em, t_com, "espaco", "night",
          [cam(t_em, (0, 4.5, 7), (0, 4.2, -2), 45), cam(at("fotos"), (2.5, 5, 5.5), (0, 4, -2), 45)],
          props=[sat], note="Satélite em órbita sobre a Terra (prova 1: fotos de satélite)"),
    three("s08_medicoes", t_com, t_antes, "floresta", "day",
          [cam(t_com, (0, 1.6, 6), (0, 1.4, 0), 45), cam(at("medições"), (-1.2, 1.3, 4.2), (0.6, 1.2, -0.5), 40)],
          chars=[host(pos=(-1.1, 0, 0), expr=((t_com, "curioso"),), mov=((t_com, "segurando"),), facing="right")],
          models=[{"id": "tronco", "model": "lp.tree_oak", "position": [0.9, 0, -0.6], "height": 5.5}],
          note="Prova 2: host cientista medindo o tronco no chão; placa com o número da medição"),
    three("s09_antes", t_antes, t_so, "ceu_estrelado", "night",
          [cam(t_antes, (0, 2, 9), (0, 1.6, 0), 48), cam(at("quase"), (0, 1.8, 6.5), (0, 1.3, 0), 44)],
          chars=[host(pos=(-0.9, 0, 0), expr=((t_antes, "curioso"), (at("quase"), "chocado")), mov=((t_antes, "parado"), (at("empate"), "apontando")))],
          look={"saturation": -0.3, "vignette": 0.6}, trans="rewind", tlabel="◀◀ ANTES DE 2015",
          note="Flashback dessaturado: o chute antigo quase empatava com as estrelas"),
    three("s10_corte", t_so, t_nesse, "floresta", "day",
          [cam(t_so, (0, 2.2, 8.5), (0, 1.4, -1), 48), cam(at("planta"), (0, 1.8, 7.5), (0, 1.1, -1), 45)],
          chars=[host(pos=(0, 0, 1), expr=((t_so, "neutro"), (at("corta"), "chocado")), mov=((t_so, "parado"), (at("corta"), "em_panico")))],
          models=sink, particles=[{"atMs": at("corta") + 600, "kind": "dust", "position": [-3, 0, -3]}],
          note="Gag: árvores afundando uma a uma no 'corta'; balanço cortadas × plantadas"),
    three("s11_ritmo", t_nesse, t_mais_final, "ceu_estrelado", "night",
          [cam(t_nesse, (0, 1.6, 6), (0, 1.4, 0), 45), cam(at("duzentos"), (0, 1.6, 5.6), (0, 1.1, 0), 42)],
          chars=[host(pos=(-0.9, 0, 0), expr=((t_nesse, "desconfiado"), (at("duzentos"), "suando_frio")), mov=((t_nesse, "parado"),), close=False)],
          note="Contagem até o empate no ritmo de hoje; push-in até o suor frio"),
    three("s12_loop", t_mais_final, DUR, "ceu_estrelado", "night",
          [cam(t_mais_final, (0, 1.5, 6.5), (0, 1.2, 0), 45), cam(t_por - 350, (0, 1.5, 6.2), (0, 1.2, 0), 45), cam(t_por, (0, 1.0, 7.5), (0, 16, -6), 50, "whip")],
          chars=[host(pos=(-0.9, 0, 0), expr=((t_mais_final, "sorrindo"), (t_por, "desconfiado")), mov=((t_mais_final, "apontando"),))],
          models=[{"id": "p1", "model": "lp.tree_pine_tall", "position": [-2.6, 0, -2.5], "height": 7},
                  {"id": "p2", "model": "lp.tree_pine_tall", "position": [2.6, 0, -3], "height": 7.5}],
          trans="zoom", note="Loop: mesmo enquadramento do gancho + carimbo POR ENQUANTO"),
]

g = [
    {"kind": "title_card", "startMs": 200, "endMs": t_de - 100, "y": 0.16, "title": "MAIS ÁRVORES", "subtitle": "QUE ESTRELAS NA VIA LÁCTEA", "color": "accent"},
    {"kind": "stat", "startMs": t_ate, "endMs": t_do - 100, "y": 0.22, "value": 400, "suffix": " BILHÕES", "label": "ESTRELAS NA VIA LÁCTEA (NO MÁXIMO)", "color": "surface", "countMs": 1},
    {"kind": "stat", "startMs": at("três"), "endMs": t_da - 100, "y": 0.22, "value": 3, "suffix": " TRILHÕES", "label": "ÁRVORES NA TERRA", "color": "accent", "countMs": 1},
    {"kind": "stat", "startMs": at("trezentas"), "endMs": t_mesmo - 100, "y": 0.16, "value": 370, "prefix": "~", "label": "ÁRVORES POR PESSOA", "color": "accent", "countMs": 700},
    {"kind": "bars", "startMs": t_mesmo + 100, "endMs": t_espera - 100, "y": 0.24, "title": "EM BILHÕES", "max": 3040, "suffix": "",
     "items": [{"label": "ESTRELAS", "value": 400, "color": "#94A3B8", "atMs": t_mesmo + 200}, {"label": "ÁRVORES", "value": 3040, "color": "#22C55E", "atMs": at("sete")}]},
    {"kind": "title_card", "startMs": t_em, "endMs": t_com - 100, "y": 0.16, "title": "ESTUDO DE 2015", "subtitle": "FOTOS DE SATÉLITE", "color": "primary"},
    {"kind": "stat", "startMs": at("quatrocentas"), "endMs": t_antes - 100, "y": 0.16, "value": 400, "suffix": " MIL", "label": "MEDIÇÕES NO CHÃO", "color": "accent", "countMs": 800},
    {"kind": "bars", "startMs": t_antes + 300, "endMs": t_so - 100, "y": 0.24, "title": "ANTES DE 2015 (EM BILHÕES)", "max": 3040, "suffix": "",
     "items": [{"label": "ESTRELAS", "value": 400, "color": "#94A3B8"}, {"label": "ÁRVORES (CHUTE)", "value": 380, "color": "#22C55E", "atMs": at("oito")}]},
    {"kind": "before_after", "startMs": at("todo"), "endMs": t_nesse - 100, "y": 0.2, "title": "TODO ANO",
     "before": {"label": "CORTADAS", "value": "15 BI", "color": "#EF4444"}, "after": {"label": "PLANTADAS", "value": "5 BI", "color": "#22C55E"}, "switchAtMs": at("planta")},
    {"kind": "stat", "startMs": at("volta"), "endMs": t_mais_final - 100, "y": 0.18, "value": 260, "prefix": "~", "suffix": " ANOS", "label": "ATÉ O EMPATE, NO RITMO DE HOJE", "color": "primary", "countMs": 900},
]
stamps = [
    {"atMs": at("sete"), "toMs": t_espera - 100, "text": "7× MAIS", "color": "accent", "x": 0.5, "y": 0.4, "rotation": -8, "size": 96},
    {"atMs": at("quem"), "toMs": t_em - 50, "text": "QUEM CONTOU?", "color": "primary", "x": 0.5, "y": 0.2, "rotation": -6, "size": 84},
    {"atMs": at("empate"), "toMs": t_so - 100, "text": "QUASE EMPATE", "color": "primary", "x": 0.5, "y": 0.52, "rotation": -8, "size": 84},
    {"atMs": t_mais_final + 200, "toMs": t_por - 50, "text": "ÁRVORES > ESTRELAS", "color": "accent", "x": 0.5, "y": 0.2, "rotation": -4, "size": 72},
    {"atMs": at("enquanto"), "text": "POR ENQUANTO", "color": "primary", "x": 0.5, "y": 0.3, "rotation": -8, "size": 110},
]

def sfx(id, ms, vol=0.8, word=None):
    d = {"id": id, "atMs": ms, "volume": vol}
    if word: d["word"] = word
    return d

fx = [
    sfx("vine_boom_soft", at("árvores"), 0.7, "árvores"),
    sfx("whoosh_fast", 1658, 0.55),
    sfx("whoosh_fast", t_de, 0.55), sfx("pop_in", t_ate, 0.7, "até"),
    sfx("whoosh_fast", t_do, 0.55), sfx("whoosh_heavy", at("três"), 0.6, "três"), sfx("cash_tick", at("três") + 150, 0.6),
    sfx("whoosh_fast", t_da, 0.55), sfx("pop_in", at("trezentas"), 0.7, "trezentas"), sfx("pop_in", at("setenta"), 0.6, "setenta"),
    sfx("pop_in", at("pessoa"), 0.6, "pessoa"),
    sfx("whoosh_fast", t_mesmo, 0.55), sfx("slide_whistle_up", at("sete") - 100, 0.7), sfx("stamp_hit", at("sete") + 150, 0.85, "sete"),
    sfx("record_scratch", t_espera, 0.85, "espera"), sfx("stamp_hit", at("quem"), 0.8, "quem"),
    sfx("whoosh_heavy", t_em, 0.6), sfx("camera_click", at("fotos"), 0.7, "fotos"),
    sfx("whoosh_fast", t_com, 0.55), sfx("cash_tick", at("quatrocentas"), 0.6, "quatrocentas"), sfx("pop_in", at("quatrocentas") + 200, 0.6),
    sfx("tape_rewind", t_antes - 200, 0.7), sfx("ding_idea", at("oito"), 0.6, "oito"), sfx("stamp_hit", at("empate"), 0.85, "empate"),
    sfx("whoosh_fast", t_so, 0.55), sfx("wood_splinter", at("corta"), 0.85, "corta"), sfx("pop_in", at("planta"), 0.6, "planta"),
    sfx("tension_riser", t_nesse, 0.6), sfx("sweat_drop", at("duzentos"), 0.7, "duzentos"),
    sfx("whoosh_heavy", t_mais_final, 0.6), sfx("stamp_hit", at("enquanto"), 0.9, "enquanto"), sfx("sub_bass_drop", at("enquanto") + 120, 0.6),
]

sb = {
    "slug": SLUG, "title": "Tem mais árvore na Terra do que estrela na galáxia", "badge": "CIENCIA", "hostVariant": HOST,
    "brandWatermark": True, "arco": "comparacao", "moldura": "nenhuma", "formato": "curto",
    "durationMs": DUR,
    "audio": {"narration": f"episodes/{SLUG}/audio/narration.mp3", "captions": f"episodes/{SLUG}/audio/captions.json",
              "bgm": {"id": "bgm_quirky", "volume": 0.2}},
    "emphasis": [{"word": w, "color": c} for w, c in [("árvores", "accent"), ("estrelas", "accent"), ("quatrocentos", "primary"), ("trilhões", "primary"),
                                                       ("sete", "primary"), ("2015", "accent"), ("oito", "primary"), ("quinze", "primary"), ("enquanto", "primary")]],
    "scenes": scenes, "graphics": g, "stamps": stamps, "sfx": sorted(fx, key=lambda x: x["atMs"]),
}
(HERE / "storyboard.json").write_text(json.dumps(sb, ensure_ascii=False, indent=2))
print("ok", len(scenes), "cenas")
