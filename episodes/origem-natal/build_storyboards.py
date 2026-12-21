#!/usr/bin/env python3
"""Gera os storyboards dos 3 capítulos do piloto longo origem-natal (paisagem, formato capitulo)."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HOST = "padrao"


class Cap:
    def __init__(self, slug):
        self.slug, self.ep = slug, f"episodes/{slug}"
        caps = json.loads((ROOT / self.ep / "audio/captions.json").read_text())
        self.W = [(c["text"].strip().lower().strip(".,:?!…"), c["startMs"]) for c in caps]
        self.end = caps[-1]["endMs"]

    def at(self, word, n=1):
        k = 0
        for t, ms in self.W:
            if t == word:
                k += 1
                if k == n:
                    return ms
        raise KeyError(f"{self.slug}: {word}")


def credit(img):
    p = ROOT / Path(img).parent / "manifest.json"
    m = json.loads(p.read_text()).get(Path(img).name, {})
    return {k: m[k] for k in ("title", "author", "source", "license", "url", "year", "site") if m.get(k)}


def host(pos=(-1.6, 0, 0), expr=((0, "curioso"),), mov=((0, "parado"),), facing="right", close=False, moveTo=None, variant=HOST):
    c = {"id": "host", "species": "host", "hostVariant": variant, "position": list(pos), "facing": facing, "closeUpExpression": close,
         "expressions": [{"atMs": a, "expression": e} for a, e in expr],
         "movements": [{"atMs": a, "movement": m} for a, m in mov]}
    if moveTo:
        c["moveTo"] = list(moveTo)
    return c


def cam(ms, pos, look=(0, 1.2, 0), fov=42, ease="inOut"):
    return {"atMs": ms, "position": list(pos), "lookAt": list(look), "fov": fov, "ease": ease}


def push(s, e, z0=7.0, z1=5.6, x0=0.0, x1=0.3, y=1.6):
    return [cam(s, (x0, y, z0)), cam(e - 150, (x1, y - 0.1, z1))]


def three(id, s, e, biome, sky, cams, chars=(), props=(), setting="field", trans="whip", note="", particles=()):
    skies = sky if isinstance(sky, list) else [(s, sky)]
    if setting == "stage":  # piso do palco a 0,5 m
        for ch in chars:
            ch["position"][1] += 0.5
            if ch.get("moveTo"):
                ch["moveTo"][1] += 0.5
        for k in cams:
            k["position"][1] += 0.5
            k["lookAt"][1] += 0.5
        for pr in props:
            pr["position"][1] += 0.5
    return {"id": id, "sceneType": "three_3d", "startMs": s, "endMs": e, "transitionIn": trans, "note": note, "setting": setting,
            "biome": biome, "sky": [{"atMs": a, "preset": p} for a, p in skies], "camera": cams, "characters": list(chars),
            "props": list(props), "models": [], "labels": [], "particles": list(particles)}


def broll(id, s, e, img, label, kb=((0.5, 0.45, 1.05), (0.5, 0.4, 1.2)), trans="flash", hl=None, overlay=None, note=""):
    d = {"id": id, "sceneType": "archival_broll", "startMs": s, "endMs": e, "transitionIn": trans, "note": note,
         "image": img, "label": label, "credit": credit(img),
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
        d["flipAtMs"], d["flipText"] = flip, flipText
    return d


def livro(id, pos, pop=None, color="#7F1D1D"):
    d = {"type": "shape", "id": id, "position": list(pos), "color": color, "rotationY": 0.4,
         "parts": [{"kind": "box", "size": [0.9, 0.18, 1.2], "color": color},
                   {"kind": "box", "size": [0.84, 0.14, 1.14], "offset": [0.03, 0, 0], "color": "#F4EFE6"},
                   {"kind": "box", "size": [0.08, 0.5, 0.06], "offset": [0, 0.1, 0], "color": "#F59E0B"}]}
    if pop is not None:
        d["popInAtMs"] = pop
    return d


def sol(id, pos, pop=None, scale=1.0):
    d = {"type": "shape", "id": id, "position": list(pos), "color": "#F59E0B", "scale": scale,
         "parts": [{"kind": "sphere", "radius": 0.7, "color": "#FBBF24"},
                   {"kind": "array", "count": 8, "step": [0, 0, 0], "offset": [0, 0, 0],
                    "of": {"kind": "box", "size": [2.2, 0.12, 0.06], "color": "#F59E0B"}}]}
    if pop is not None:
        d["popInAtMs"] = pop
    return d


def sfx(id, ms, vol=0.7, word=None):
    d = {"id": id, "atMs": ms, "volume": vol}
    if word:
        d["word"] = word
    return d


def tc(s, e, title, sub=None, color="surface", y=0.16, cx=None):
    d = {"kind": "title_card", "startMs": s, "endMs": e, "y": y, "title": title, "color": color}
    if sub:
        d["subtitle"] = sub
    if cx is not None:
        d["cx"] = cx
    return d


def stamp(a, b, text, color="primary", x=0.62, y=0.4, rot=-8, size=90):
    return {"atMs": a, "toMs": b, "text": text, "color": color, "x": x, "y": y, "rotation": rot, "size": size}


def salvar(c, title, dur, scenes, g, st, fx, emph, first=False, last=False):
    sb = {"slug": c.slug, "title": title, "format": "horizontal", "badge": "HISTORIA", "hostVariant": HOST,
          "brandWatermark": True, "arco": "investigacao", "moldura": "nenhuma", "formato": "capitulo", "badgeVisible": first,
          "durationMs": dur,
          "audio": {"narration": f"{c.ep}/audio/narration.mp3", "captions": f"{c.ep}/audio/captions.json"},
          "emphasis": [{"word": w, "color": col} for w, col in emph],
          "scenes": scenes, "graphics": g, "stamps": st, "sfx": sorted(fx, key=lambda x: x["atMs"])}
    if last:
        sb["brandOutro"] = {"durationMs": 1600}
    (ROOT / c.ep / "storyboard.json").write_text(json.dumps(sb, ensure_ascii=False, indent=2))
    print(c.slug, len(scenes), "cenas", dur, "ms")


B1 = "episodes/origem-natal-c01/broll/"
B2 = "episodes/origem-natal-c02/broll/"
B3 = "episodes/origem-natal-c03/broll/"

# ---------------- c01: A data que não está na Bíblia ----------------
c = Cap("origem-natal-c01"); at = c.at; D = 38400
t = dict(nao=at("não"), mateus=at("mateus"), mas=at("mas"), mesmo=at("mesmo"), entao=at("então"), a=at("a", 1) if False else at("resposta") - 113,
         conta=at("uma", 2), pista=at("pista") - 136, e=at("e", 3))
scenes = [
    three("s01_biblia", 0, t["nao"], "igreja", "day", push(0, t["nao"], 6.5, 5.2),
          chars=[host(expr=((0, "curioso"),), mov=((0, "segurando"),))], props=[livro("biblia", (0.6, 1.0, -0.3))],
          setting="stage", trans="cut", note="GANCHO: host folheando uma Bíblia gigante na igreja"),
    three("s02_nao_esta", t["nao"], t["mateus"], "igreja", "day", [cam(t["nao"], (-0.4, 1.75, 4.2), (-1.2, 1.45, 0), 36)],
          chars=[host(expr=((t["nao"], "chocado"),), mov=((t["nao"], "parado"),))], setting="stage", trans="cut",
          note="Close: 'Não está lá'"),
    broll("s03_belem", t["mateus"], t["mas"], B1 + "natividade_bartolommeo.jpg", "MATEUS E LUCAS: BELÉM",
          ((0.5, 0.55, 1.05), (0.5, 0.6, 1.25)), note="Natividade (Fra Bartolommeo, 1504–07)"),
    three("s04_sem_data", t["mas"], t["mesmo"], "biblioteca", "day", push(t["mas"], t["mesmo"], 7.2, 6.0, 0.4, 0.8),
          chars=[host(expr=((t["mas"], "desconfiado"),), mov=((t["mas"], "apontando"),))],
          props=[sign("dia", (-0.4, 0, -1.6), "DIA?", "surface", 0.2, pop=at("dia", 2)),
                 sign("mes", (1.5, 0, -1.6), "MÊS?", "surface", 0, pop=at("mês")),
                 sign("est", (3.4, 0, -1.6), "ESTAÇÃO?", "surface", -0.2, pop=at("estação"))],
          setting="workshop", note="Três placas com interrogação surgindo"),
    broll("s05_durer", t["mesmo"], t["entao"], B1 + "natividade_durer.jpg", "25 DE DEZEMBRO",
          ((0.5, 0.75, 1.15), (0.5, 0.8, 1.4)), overlay=("curioso", "apontando"), note="Natividade (Dürer, 1504)"),
    three("s06_quem", t["entao"], t["a"], "cidade_pequena", "night", push(t["entao"], t["a"], 7.0, 5.8, -0.3, 0.2),
          chars=[host(expr=((t["entao"], "pensativo"),), mov=((t["entao"], "parado"),))],
          props=[sign("q", (0.9, 0, -1.4), "QUEM ESCOLHEU?", "accent", -0.2, pop=at("escolheu"))],
          setting="city_street", trans="zoom", note="Cidade enfeitada à noite: quem escolheu?"),
    three("s07_pistas", t["a"], t["conta"], "ruinas", "sunset", push(t["a"], t["conta"], 7.5, 6.2, 0.5, 0.0),
          chars=[host(expr=((t["a"], "curioso"),), mov=((t["a"], "andando"),), moveTo=(-0.8, 0, 0))],
          props=[livro("cal", (0.3, 1.0, -0.4), pop=at("calendário"), color="#1E3A8A"), sol("sol", (1.8, 2.4, -2.5), pop=at("sol"), scale=0.8)],
          setting="field", note="Pistas: calendário de luxo e o sol romano"),
    three("s08_multa", t["conta"], t["pista"], "cidade_pequena", "storm", push(t["conta"], t["pista"], 6.8, 5.4),
          chars=[host(expr=((t["conta"], "desconfiado"), (at("multa"), "chocado")), mov=((t["conta"], "parado"),))],
          props=[sign("nove", (0.8, 0, -1.3), "9 MESES", "surface", -0.2, pop=at("nove"))],
          setting="road", note="Conta de nove meses; carimbo MULTA"),
    broll("s09_roma", t["pista"], D, B2 + "forum_romano.jpg", "ROMA",
          ((0.5, 0.6, 1.05), (0.45, 0.55, 1.25)), trans="zoom", note="Fórum Romano (Bisson Frères, 1854/57) — gancho para o cap. 2"),
]
g = [tc(250, t["nao"] - 150, "A DATA QUE NÃO ESTÁ NA BÍBLIA", "CAPÍTULO 1", "surface", 0.24, 0.62),
     tc(at("25 de dezembro") , t["entao"] - 150, "25/12", "BILHÕES DE PESSOAS, O MESMO DIA", "accent", 0.24, 0.66),
     tc(at("segunda"), D - 200, "DUAS FESTAS", "NO MESMO DIA", "accent", 0.24, 0.66)]
st = [stamp(at("multa"), t["pista"] - 100, "MULTA", "primary", 0.66, 0.42)]
fx = [sfx("record_scratch", t["nao"], 0.8, "não"), sfx("whoosh_fast", t["mateus"], 0.5), sfx("camera_click", at("belém"), 0.6),
      sfx("whoosh_fast", t["mas"], 0.5), sfx("pop_in", at("dia", 2), 0.6), sfx("pop_in", at("mês"), 0.6), sfx("pop_in", at("estação"), 0.6),
      sfx("whoosh_heavy", t["mesmo"], 0.55), sfx("vine_boom_soft", at("25 de dezembro"), 0.55), sfx("whoosh_fast", t["entao"], 0.5),
      sfx("pop_in", at("escolheu"), 0.6), sfx("whoosh_fast", t["a"], 0.5), sfx("ding_idea", at("calendário"), 0.5),
      sfx("fire_ignite", at("sol"), 0.5, "sol"), sfx("pop_in", at("nove"), 0.6), sfx("stamp_hit", at("multa"), 0.85, "multa"),
      sfx("whoosh_heavy", t["pista"], 0.55), sfx("tension_riser", at("esconde"), 0.45)]
salvar(c, "A data que não está na Bíblia", D, scenes, g, st, fx,
       [("bíblia", "accent"), ("25", "accent"), ("dezembro", "accent"), ("sol", "accent"), ("multa", "primary"), ("roma", "accent")], first=True)

# ---------------- c02: O calendário de Roma ----------------
c = Cap("origem-natal-c02"); at = c.at; D = 56300
t = dict(um=at("um"), la=at("lá"), e=at("e", 1), eh=at("é"), so=at("só"), outro=at("aniversariante") - 400, em=at("em", 2),
         tem=at("e", 2), o=at("o", 7) if False else at("dia", 2) - 137, nasc=at("nascimento", 2) - 80)
scenes = [
    three("s01_roma354", 0, t["um"], "ruinas", "day", push(0, t["um"], 7.5, 6.0, -0.4, 0.2),
          chars=[host(expr=((0, "curioso"),), mov=((0, "andando"),), moveTo=(-0.9, 0, 0), variant="soldado_romano")],
          props=[livro("calendario", (0.9, 1.0, -0.6), pop=at("354"), color="#1E3A8A")],
          setting="field", trans="cut", note="Roma, 354: soldado romano entre as ruínas"),
    three("s02_presente", t["um"], t["la"], "biblioteca", "day", push(t["um"], t["la"], 6.5, 5.3, 0.3, 0.6),
          chars=[host(expr=((t["um"], "sorrindo"),), mov=((t["um"], "segurando"),))],
          props=[livro("calendario", (0.6, 1.0, -0.3), pop=at("calendário"), color="#1E3A8A")],
          setting="workshop", note="Calendário de luxo ilustrado à mão"),
    three("s03_lista", t["la"], t["e"], "museu", "day", push(t["la"], t["e"], 7.0, 5.8, -0.3, 0.3),
          chars=[host(expr=((t["la"], "curioso"),), mov=((t["la"], "apontando"),))],
          props=[sign("336", (0.9, 0, -1.3), "LISTA DE 336", "surface", -0.2, pop=at("336"))],
          setting="stage", note="Dentro do calendário: a lista de 336"),
    broll("s04_cristo", t["e"], t["eh"], B1 + "natividade_perugino.jpg", "NASCIMENTO DE CRISTO: 25/12",
          ((0.5, 0.5, 1.05), (0.55, 0.5, 1.2)), overlay=("chocado", "apontando"), note="Natividade (Perugino)"),
    three("s05_300anos", t["eh"], t["so"], "deserto", "sunset", push(t["eh"], t["so"], 7.0, 6.0, 0.4, -0.2),
          chars=[host(expr=((t["eh"], "desconfiado"),), mov=((t["eh"], "parado"),))], setting="road",
          note="Registro mais antigo, 300+ anos depois"),
    three("s06_aniversariante", t["so"], t["outro"] + 400, "ruinas", "sunset", push(t["so"], t["outro"] + 400, 7.5, 6.3, 0.0, 0.6),
          chars=[host(expr=((t["so"], "desconfiado"),), mov=((t["so"], "parado"),), variant="soldado_romano")],
          props=[sol("sol", (1.6, 2.2, -2.2), pop=at("aniversariante"), scale=0.9)], setting="field", trans="record_scratch" if False else "whip",
          note="Só que... outro aniversariante surge no céu"),
    broll("s07_sol", t["outro"] + 400, t["em"], B2 + "aureliano_moeda2.jpg", "SOL INVICTO",
          ((0.5, 0.5, 1.0), (0.7, 0.5, 1.35)), note="Antoniniano de Aureliano (270–275)"),
    broll("s08_aureliano", t["em"], t["tem"], B2 + "aureliano_moeda.jpg", "IMPERADOR AURELIANO",
          ((0.5, 0.5, 1.0), (0.3, 0.5, 1.3)), overlay=("curioso", "apontando"), note="Áureo de Aureliano (272)"),
    three("s09_solsticio", t["tem"], t["o"], "montanha", "sunset", push(t["tem"], t["o"], 8.0, 6.5, -0.5, 0.3),
          chars=[host(expr=((t["tem"], "curioso"),), mov=((t["tem"], "apontando"),))],
          props=[sign("sols", (1.0, 0, -1.4), "SOLSTÍCIO", "accent", -0.2, pop=at("solstício"))], setting="road",
          note="Solstício de inverno no calendário romano"),
    three("s10_luz", t["o"], t["nasc"], "campo", [(t["o"], "night"), (at("luz") , "sunset")], push(t["o"], t["nasc"], 7.5, 6.0, 0.3, -0.2),
          chars=[host(expr=((t["o"], "pensativo"), (at("luz"), "sorrindo")), mov=((t["o"], "parado"),))],
          props=[sol("sol2", (1.4, 1.6, -2.4), pop=at("luz"), scale=0.7)], setting="workshop" if False else "city_street",
          note="Dia mais curto; a luz volta a crescer"),
    three("s11_coincidencia", t["nasc"], D, "ruinas", "sunset",
          [cam(t["nasc"], (0, 1.7, 6.5)), cam(at("coincidência") - 100, (-0.4, 1.75, 4.2), (-1.2, 1.45, 0), 36)],
          chars=[host(expr=((t["nasc"], "chocado"), (at("coincidência"), "desconfiado")), mov=((t["nasc"], "parado"),), variant="soldado_romano")],
          props=[sol("sol3", (1.6, 2.2, -2.2), scale=0.9)], setting="stage", trans="zoom", note="Jesus × Sol; 'Coincidência?' em close"),
]
g = [tc(250, t["um"] - 150, "O CALENDÁRIO DE ROMA", "CAPÍTULO 2", "surface", 0.24, 0.62),
     tc(at("cristão"), t["la"] - 150, "CALENDÁRIO DE LUXO", "FEITO À MÃO PARA UM CRISTÃO RICO", "accent", 0.24, 0.66),
     {"kind": "year_counter", "startMs": at("mais") + 0 if False else at("mais", 2) - 200, "endMs": t["so"] - 150, "y": 0.2, "cx": 0.66,
      "from": 1, "to": 336, "countMs": 1200, "label": "MAIS DE 300 ANOS DEPOIS"},
     tc(at("274"), t["tem"] - 150, "25/12/274", "TEMPLO NOVO AO SOL", "accent", 0.24, 0.66),
     tc(at("dia", 2), t["nasc"] - 150, "O DIA MAIS CURTO DO ANO", "SOLSTÍCIO DE INVERNO", "surface", 0.24, 0.64)]
st = [stamp(at("jesus", 2), D - 200, "JESUS", "accent", 0.55, 0.3, -6, 80), stamp(at("sol", 4), D - 200, "SOL", "primary", 0.75, 0.45, 8, 80)]
fx = [sfx("whoosh_heavy", 0, 0.4), sfx("pop_in", at("354"), 0.6), sfx("whoosh_fast", t["um"], 0.5), sfx("cash_register", at("caro"), 0.5),
      sfx("whoosh_fast", t["la"], 0.5), sfx("pop_in", at("336"), 0.6), sfx("camera_click", t["e"], 0.6),
      sfx("vine_boom_soft", at("25 de dezembro"), 0.5), sfx("whoosh_fast", t["eh"], 0.5), sfx("cash_tick", at("mais", 2), 0.5),
      sfx("record_scratch", t["so"], 0.8, "só"), sfx("fire_ignite", at("aniversariante"), 0.5), sfx("camera_click", t["outro"] + 400, 0.6),
      sfx("whoosh_heavy", t["em"], 0.5), sfx("metal_clang", at("templo"), 0.4), sfx("whoosh_fast", t["tem"], 0.5),
      sfx("pop_in", at("solstício"), 0.6), sfx("whoosh_fast", t["o"], 0.45), sfx("ding_idea", at("luz"), 0.5),
      sfx("stamp_hit", at("jesus", 2), 0.8), sfx("stamp_hit", at("sol", 4), 0.8), sfx("tension_riser", at("mesmo", 2), 0.45),
      sfx("vine_boom_soft", at("coincidência"), 0.6, "coincidência")]
salvar(c, "O calendário de Roma", D, scenes, g, st, fx,
       [("354", "accent"), ("336", "accent"), ("25", "accent"), ("dezembro", "accent"), ("sol", "accent"), ("aureliano", "accent"),
        ("solstício", "accent"), ("coincidência", "primary")])

# ---------------- c03: Sol, conta ou multa? ----------------
c = Cap("origem-natal-c03"); at = c.at; D = 77600
t = dict(a1=at("a", 1), a2=at("a", 3) if False else at("segunda") - 102, alg=at("alguns"), e15=at("e", 2), ate=at("até"),
         e27=at("e", 3), no=at("no", 2) if False else at("oriente") - 136, ig=at("igreja", 2) - 125, mas=at("mas"), em47=at("em 1647"),
         em59=at("em 1659"), om=at("o", 6) if False else at("motivo") - 91, entao=at("então"), mas2=at("mas", 2), e73=at("maior") - 182)
scenes = [
    three("s01_briga", 0, t["a1"], "tribunal", "day", push(0, t["a1"], 7.0, 5.8, 0.4, 0.0),
          chars=[host(expr=((0, "furioso"),), mov=((0, "apontando"),))], setting="stage", trans="cut", note="Tribunal: historiadores brigam"),
    broll("s02_teoria_sol", t["a1"], t["a2"], B2 + "aureliano_moeda2.jpg", "TEORIA 1: A FESTA DO SOL",
          ((0.7, 0.5, 1.3), (0.6, 0.5, 1.05)), overlay=("desconfiado", "apontando"), note="Moeda de Aureliano (reverso com Sol)"),
    three("s03_teoria_conta", t["a2"], t["e15"], "biblioteca", "day", push(t["a2"], t["e15"], 7.2, 5.9, -0.3, 0.4),
          chars=[host(expr=((t["a2"], "pensativo"),), mov=((t["a2"], "segurando"),))],
          props=[sign("t2", (0.9, 0, -1.3), "TEORIA 2: CONTA", "accent", -0.2, pop=at("conta")), livro("liv", (0.4, 1.0, -0.3))],
          setting="workshop", note="Teoria 2: conta"),
    three("s04_nove_meses", t["e15"], t["ate"], "igreja", "day", push(t["e15"], t["ate"], 7.0, 6.0, 0.3, -0.3),
          chars=[host(expr=((t["e15"], "curioso"), (at("25 de dezembro"), "sorrindo")), mov=((t["e15"], "apontando"),))],
          setting="city_street", note="25/03 + 9 meses = 25/12"),
    three("s05_empate", t["ate"], t["e27"], "tribunal", "day", push(t["ate"], t["e27"], 6.8, 5.6, -0.2, 0.2),
          chars=[host(expr=((t["ate"], "pensativo"),), mov=((t["ate"], "parado"),))],
          props=[sign("sol", (-0.1, 0, -1.4), "SOL", "primary", 0.2, pop=at("nenhuma")), sign("conta", (1.6, 0, -1.4), "CONTA", "accent", -0.2, pop=at("nenhuma") + 300)],
          setting="stage", trans="zoom", note="Empate: SOL × CONTA"),
    three("s06_unanimidade", t["e27"], t["no"], "tribunal", "day", [cam(t["e27"], (-0.4, 1.75, 4.2), (-1.2, 1.45, 0), 36)],
          chars=[host(expr=((t["e27"], "desconfiado"),), mov=((t["e27"], "parado"),))], setting="stage", trans="cut",
          note="Close: nunca foi unanimidade"),
    three("s07_oriente", t["no"], t["ig"], "montanha", "day", push(t["no"], t["ig"], 8.0, 6.6, 0.5, 0.0),
          chars=[host(expr=((t["no"], "curioso"),), mov=((t["no"], "andando"),), moveTo=(-0.8, 0, 0))],
          props=[sign("6jan", (1.0, 0, -1.5), "6 DE JANEIRO", "accent", -0.2, pop=at("6 de janeiro"))], setting="road",
          note="No Oriente: 6 de janeiro"),
    three("s08_armenia", t["ig"], t["mas"], "igreja", "sunset", push(t["ig"], t["mas"], 6.5, 5.5, -0.3, 0.3),
          chars=[host(expr=((t["ig"], "sorrindo"),), mov=((t["ig"], "parado"),))],
          props=[sign("arm", (0.9, 0, -1.3), "IGREJA ARMÊNIA", "surface", -0.2, pop=at("armênia"))], setting="field",
          note="Igreja Armênia, até hoje"),
    three("s09_inimigos", t["mas"], t["em47"], "cidade_pequena", "storm", [cam(t["mas"], (0, 1.8, 7.5)), cam(t["em47"] - 150, (0.2, 1.6, 5.0))],
          chars=[host(expr=((t["mas"], "chocado"),), mov=((t["mas"], "em_panico"),))], setting="city_street", trans="whip",
          note="Quebra de padrão: tempestade, inimigos do Natal"),
    broll("s10_puritanos", t["em47"], t["em59"], B3 + "puritano.jpg", "PURITANOS",
          ((0.5, 0.3, 1.05), (0.5, 0.35, 1.25)), note="The Puritan (Saint-Gaudens)"),
    three("s11_boston", t["em59"], t["om"], "cidade_pequena", "day", push(t["em59"], t["om"], 7.2, 5.8, -0.3, 0.3),
          chars=[host(expr=((t["em59"], "desconfiado"), (at("multa"), "chocado")), mov=((t["em59"], "parado"),))],
          props=[sign("bos", (1.0, 0, -1.4), "BOSTON", "surface", -0.2, pop=at("boston"))], setting="road",
          note="Boston, 1659: multa de 5 xelins"),
    three("s12_motivo", t["om"], t["entao"], "igreja", "day", push(t["om"], t["entao"], 6.5, 5.3, 0.3, 0.6),
          chars=[host(expr=((t["om"], "curioso"),), mov=((t["om"], "segurando"),))], props=[livro("biblia", (0.6, 1.0, -0.3))],
          setting="stage", trans="zoom", note="Callback do começo: a Bíblia sem a data"),
    three("s13_ninguem", t["entao"], t["mas2"], "ceu_estrelado", "night", push(t["entao"], t["mas2"], 7.5, 6.5, 0.0, 0.3),
          chars=[host(expr=((t["entao"], "pensativo"),), mov=((t["entao"], "parado"),))], setting="field", note="Calmo: ninguém vai saber"),
    three("s14_luz", t["mas2"], t["e73"], "campo", [(t["mas2"], "night"), (at("luz"), "sunset")], push(t["mas2"], t["e73"], 8.0, 6.8, -0.3, 0.2),
          chars=[host(expr=((t["mas2"], "neutro"), (at("luz"), "sorrindo")), mov=((t["mas2"], "parado"),))],
          props=[sol("sol", (1.4, 1.4, -2.6), pop=at("luz"), scale=0.7)], setting="road", trans="fade" if False else "zoom",
          note="Amanhecer: a luz volta a crescer (calmo)"),
    broll("s15_natal", t["e73"], D, B3 + "natal_homer.jpg", "NATAL",
          ((0.5, 0.45, 1.05), (0.5, 0.5, 1.15)), trans="zoom", note="Winslow Homer, 1858 — fechamento calmo"),
]
g = [tc(250, t["a1"] - 150, "SOL, CONTA OU MULTA?", "CAPÍTULO 3", "surface", 0.24, 0.62),
     tc(at("25 de março"), at("some") - 150, "25/03", "A MORTE, PARA ELES", "surface", 0.24, 0.66),
     tc(at("some"), at("25 de dezembro") - 100, "+ 9 MESES", None, "surface", 0.24, 0.66),
     tc(at("25 de dezembro"), t["ate"] - 150, "= 25/12", None, "accent", 0.24, 0.66),
     tc(t["em47"], at("proibiu") - 150, "1647", "PARLAMENTO DA INGLATERRA", "surface", 0.24, 0.68),
     tc(at("em 1659"), at("comemorar") - 150, "1659", "BOSTON", "surface", 0.24, 0.66),
     tc(at("quase"), t["e73"] - 150, "QUASE 1.700 ANOS", None, "accent", 0.24, 0.66)]
st = [stamp(at("proibiu"), t["em59"] - 100, "PROIBIDO", "primary", 0.66, 0.45),
      stamp(at("multa"), t["om"] - 100, "MULTA: 5 XELINS", "primary", 0.64, 0.42, -6, 76)]
fx = [sfx("whoosh_heavy", 0, 0.4), sfx("metal_clang", at("brigam"), 0.5), sfx("camera_click", t["a1"], 0.6), sfx("fire_ignite", at("sol"), 0.45),
      sfx("whoosh_fast", t["a2"], 0.5), sfx("pop_in", at("conta"), 0.6), sfx("whoosh_fast", t["e15"], 0.5), sfx("cash_tick", at("some"), 0.5),
      sfx("ding_idea", at("25 de dezembro"), 0.55), sfx("whoosh_fast", t["ate"], 0.5), sfx("pop_in", at("nenhuma"), 0.5),
      sfx("record_scratch", t["e27"], 0.6), sfx("whoosh_fast", t["no"], 0.5), sfx("pop_in", at("6 de janeiro"), 0.6),
      sfx("pop_in", at("armênia"), 0.5), sfx("sub_bass_drop", t["mas"], 0.5), sfx("camera_click", t["em47"], 0.6),
      sfx("stamp_hit", at("proibiu"), 0.85, "proibiu"), sfx("whoosh_fast", t["em59"], 0.5), sfx("pop_in", at("boston"), 0.5),
      sfx("stamp_hit", at("multa"), 0.85, "multa"), sfx("cash_register", at("xelins"), 0.6), sfx("tape_rewind", t["om"], 0.5),
      sfx("whoosh_heavy", t["entao"], 0.4), sfx("ding_idea", at("luz"), 0.4)]
salvar(c, "Sol, conta ou multa?", D, scenes, g, st, fx,
       [("sol", "accent"), ("conta", "accent"), ("25", "accent"), ("janeiro", "accent"), ("proibiu", "primary"), ("multa", "primary"),
        ("xelins", "primary"), ("bíblia", "accent"), ("luz", "accent")], last=True)
