#!/usr/bin/env python3
"""Storyboard de caneta-emagrecedora (estrutura contagem): 3 lugares onde a caneta age + a origem no lagarto."""
import json, pathlib
HERE = pathlib.Path(__file__).parent
S = "episodes/caneta-emagrecedora"
B = f"{S}/broll"

FIRES = {"title": "How the Fires of Our Body Are Fed (filme)", "author": "U.S. Public Health Service (Maurice Ricker)", "source": "Internet Archive (Prelinger)",
         "license": "Domínio público (governo dos EUA, 1926)", "url": "https://archive.org/details/0779_How_the_Fires_of_Our_Body_Are_Fed_A_Study_of_the_Human_Digestiv_09_00_36_00", "year": "1926"}
DINING = {"title": "Dining Together (filme)", "author": "Children's Productions", "source": "Internet Archive (Prelinger)",
          "license": "Domínio público", "url": "https://archive.org/details/DiningTo1951", "year": "c. 1951"}
EAT = {"title": "Eat for Health (filme)", "author": "Encyclopaedia Britannica Films", "source": "Internet Archive (Prelinger)",
       "license": "Domínio público", "url": "https://archive.org/details/EatforHe1954", "year": "1954"}
GILA = {"title": "The Giant Gila Monster (filme)", "author": "Ray Kellogg / Hollywood Pictures Corp.", "source": "Internet Archive",
        "license": "Domínio público", "url": "https://archive.org/details/TheGiantGilaMonsterWidescreenQualityUpgrade", "year": "1959"}

E = lambda *a: [{"atMs": t, "expression": e} for t, e in zip(a[::2], a[1::2])]
A = lambda *a: [{"atMs": t, "action": e} for t, e in zip(a[::2], a[1::2])]
def ch(id, pos, color, ex, ac, **kw):
    return {"id": id, "position": pos, "bodyColor": color, "facing": kw.pop("facing", "camera"), "expressions": ex, "actions": ac, **kw}
ze = lambda pos, ex, ac, **kw: ch("ze", pos, "#F59E0B", ex, ac, outfit="listras", outfitColor="#1D4ED8", **kw)
glp = lambda pos, ex, ac, **kw: ch(kw.pop("id", "glp"), pos, "#22C55E", ex, ac, accessories=kw.pop("acc", ["quepe"]), outfit="uniforme", outfitColor="#166534", **kw)
enzima = lambda pos, ex, ac, **kw: ch("enzima", pos, "#DC2626", ex, ac, accessories=["bigode"], outfit="colete", outfitColor="#7F1D1D", **kw)
medico = lambda pos, ex, ac, **kw: ch("medico", pos, "#F4EFE6", ex, ac, accessories=["oculos"], outfit="gravata", outfitColor="#0E7490", **kw)
eng = lambda pos, ex, ac, **kw: ch("eng", pos, "#FDE68A", ex, ac, accessories=["oculos"], outfit="colete", outfitColor="#1E3A8A", **kw)
gila = lambda pos, ex, ac, **kw: ch(kw.pop("id", "gila"), pos, "#F28C5B", ex, ac, species="gila", facing=kw.pop("facing", "right"), **kw)
def fp(id, kind, pos, color, ex, **kw):
    return {"type": "face_prop", "id": id, "kind": kind, "position": pos, "color": color, "expressions": ex, **kw}
pen = lambda pos, ex, **kw: fp(kw.pop("id", "caneta"), "pen", pos, "#C7D2FE", ex, **kw)
lbl = lambda text, pos, size, **kw: {"text": text, "position": pos, "size": size, **kw}
glow = lambda text, pos, size, c="#22C55E", **kw: lbl(text, pos, size, bg="#0D1117", fg=c, border=c, glow=True, font="mono", **kw)
cam = lambda t, p, l, fov=45, ease="inOut": {"atMs": t, "position": p, "lookAt": l, "fov": fov, "ease": ease}
BODY = {"bloom": 0.9, "vignette": 0.55, "saturation": 0.1, "contrast": 0.1}
OLD = lambda: {"from": {"x": 0.5, "y": 0.5, "scale": 1.15}, "to": {"x": 0.5, "y": 0.5, "scale": 1.3}}

STAGE_Y = 0.5  # o cenário "stage" é um palco redondo de 0,5 m: tudo sobe junto (câmera inclusive)
def _up(v, dy): return [v[0], v[1] + dy, v[2]]
def d3(id, t0, t1, setting, note, camera, sky="day", **kw):
    if setting == "stage":
        dy = STAGE_Y
        camera = [{**k, "position": _up(k["position"], dy), "lookAt": _up(k["lookAt"], dy)} for k in camera]
        for key in ("characters", "props", "labels", "particles", "models"):
            for it in kw.get(key, []):
                it["position"] = _up(it["position"], dy)
                if "moveTo" in it: it["moveTo"] = _up(it["moveTo"], dy)
    return {"id": id, "sceneType": "three_3d", "startMs": t0, "endMs": t1, "setting": setting, "note": note,
            "sky": [{"atMs": t0, "preset": sky}], "camera": camera, **kw}
def br(id, t0, t1, clip, credit, label, note, kb=None, hl=(), rate=1.0, **kw):
    v = {"src": f"{B}/{clip}.mp4", "fromSec": 0}
    if rate != 1.0: v["playbackRate"] = rate
    return {"id": id, "sceneType": "archival_broll", "startMs": t0, "endMs": t1, "note": note, "image": f"{B}/{clip}.jpg",
            "video": v, "credit": credit, "label": label, "kenBurns": kb or OLD(), "highlights": list(hl), **kw}

sc = []
# Enquadramento 9:16: meia-largura visível ≈ 0.23 × distância (fov 45). Topo (0.1–0.3) é dos gráficos,
# então o lookAt fica alto (~1.3) para os personagens ficarem no meio/baixo do quadro.
# 1 GANCHO — a caneta com rosto e a fome abaixando de volume
sc.append(d3("gancho", 0, 3450, "stage", "Uma picada por semana, e a fome abaixa o volume.", look=BODY,
  camera=[cam(0, [0, 1.5, 6.2], [0, 1.25, 0]), cam(1552, [0, 1.45, 5.0], [0, 1.3, 0], 44, "whip"), cam(3450, [0, 1.45, 4.8], [0, 1.3, 0], 44, "linear")],
  props=[pen([0.62, 0, 0.1], E(0, "sorrindo"), scale=0.7)],
  labels=[glow("1× POR SEMANA", [0.45, 2.3, 0.1], [1.25, 0.3], "#F59E0B")],
  characters=[ze([-0.6, 0, 0], E(0, "desconfiado", 1736, "chocado"), A(0, "idle", 445, "point"))]))
# 2 os três lugares: mapa do corpo em coluna (cérebro, estômago, pâncreas)
sc.append(d3("tres", 3450, 7050, "stage", "Como? A caneta age em três lugares do corpo.", look=BODY, transitionIn="whip",
  camera=[cam(3450, [1.0, 1.2, 4.3], [1.0, 0.95, 1.5], 44), cam(5324, [0, 1.3, 5.8], [0, 1.2, 0], 45, "whip"), cam(7050, [0, 1.3, 5.4], [0, 1.2, 0], 45, "linear")],
  props=[pen([1.0, 0, 1.5], E(3450, "pensativo"), scale=0.55),
         fp("cerebro", "brain", [0.15, 1.45, -0.3], "#F9A8D4", E(3450, "olhar_fixo", 5324, "sorrindo"), scale=0.55),
         fp("estomago", "stomach", [0.1, 0.5, -0.3], "#F87171", E(3450, "neutro", 5324, "sorrindo"), scale=0.6),
         fp("pancreas", "pancreas", [0.2, 0, -0.3], "#FBBF24", E(3450, "neutro", 5324, "sorrindo"), scale=0.55)],
  labels=[glow("1", [-0.85, 1.85, -0.3], [0.36, 0.36], "#F59E0B"), glow("2", [-0.85, 1.05, -0.3], [0.36, 0.36], "#F59E0B"), glow("3", [-0.85, 0.3, -0.3], [0.36, 0.36], "#F59E0B")]))
# 3 intestino (filme 1926)
sc.append(br("segredo", 7050, 10550, "intestino", FIRES, "[ SERVIÇO DE SAÚDE DOS EUA · 1926 ]", "Segredo: o seu intestino já fabrica a versão original.",
  kb={"from": {"x": 0.5, "y": 0.5, "scale": 1.2}, "to": {"x": 0.5, "y": 0.56, "scale": 1.45}},
  hl=[{"atMs": 8182, "rect": [0.3, 0.42, 0.42, 0.5], "color": "primary", "style": "spotlight", "label": "INTESTINO"}]))
# 4 o hormônio mensageiro
sc.append(d3("hormonio", 10550, 12450, "stage", "É um hormônio, o GLP-1.", look=BODY, transitionIn="layer_wipe",
  camera=[cam(10550, [0.2, 1.4, 5.0], [0, 1.4, 0], 44), cam(12450, [0.1, 1.4, 4.5], [0, 1.4, 0], 44, "linear")],
  characters=[glp([0, 0, 0], E(10550, "sorrindo"), A(10550, "wave"))]))
# 5 você come (filme 1951)
sc.append(br("come", 12450, 14150, "comendo", DINING, "[ FILME EDUCATIVO · 1951 ]", "Você come,",
  hl=[{"atMs": 13152, "rect": [0.2, 0.1, 0.6, 0.85], "color": "accent", "style": "marker", "label": "VOCÊ COME"}]))
# 6 ele avisa o cérebro: chega!
sc.append(d3("chega", 14150, 16400, "stage", "e ele avisa o cérebro: chega!", look=BODY, transitionIn="whip",
  camera=[cam(14150, [0, 1.4, 6.2], [0, 1.3, 0], 45), cam(15324, [0, 1.35, 5.2], [0, 1.25, 0], 44, "whip"), cam(16400, [0, 1.35, 5.0], [0, 1.25, 0], 44, "linear")],
  props=[fp("cerebro", "brain", [0.6, 0, -0.2], "#F9A8D4", E(14150, "olhar_fixo", 15324, "chocado"), scale=0.75)],
  characters=[glp([-1.5, 0, 0.2], E(14150, "sorrindo", 15324, "gritando"), A(14150, "run", 15100, "point"), moveTo=[-0.55, 0, 0.2], facing="right")]))
# 7 dura 2 minutos: a enzima picota
sc.append(d3("picota", 16400, 19650, "stage", "Mas dura uns dois minutos: uma enzima picota ele.", look={**BODY, "saturation": -0.1}, transitionIn="whip",
  camera=[cam(16400, [0, 1.4, 6.0], [0.1, 1.35, 0], 45), cam(18408, [-0.3, 1.25, 4.8], [-0.25, 1.15, 0], 44, "whip"), cam(19650, [-0.3, 1.25, 4.6], [-0.25, 1.15, 0], 44, "linear")],
  labels=[lbl("ENZIMA", [0.75, 2.3, -0.2], [0.9, 0.28], bg="transparent", fg="#B91C1C")],
  particles=[{"atMs": 18450, "kind": "dust", "position": [-0.5, 0.4, 0.2], "count": 14, "scale": 0.4}],
  characters=[glp([-0.55, 0, 0.2], E(16400, "sorrindo", 17916, "chocado", 18408, "gritando"), A(16400, "idle", 18408, "panic")),
              enzima([2.2, 0, 0], E(16400, "furioso"), A(16400, "walk", 18000, "point"), moveTo=[0.75, 0, 0], facing="left")]))
# 8 cópia blindada
sc.append(d3("blindada", 19650, 21450, "workshop", "A caneta traz uma cópia blindada,", look=BODY, transitionIn="zoom",
  camera=[cam(19650, [0, 1.45, 5.8], [0.05, 1.35, 0], 45), cam(20816, [0, 1.4, 4.9], [0.05, 1.3, 0], 44, "whip"), cam(21450, [0, 1.4, 4.7], [0.05, 1.3, 0], 44, "linear")],
  props=[pen([0.68, 0, -0.1], E(19650, "sorrindo"), scale=0.66)],
  characters=[glp([-0.55, 0, 0.2], E(19650, "sorrindo", 20816, "furioso"), A(19650, "idle", 20816, "cheer"), acc=["capacete_aviador"])]))
# 9 carona no sangue
sc.append(d3("carona", 21450, 24000, "road", "que pega carona no sangue e dura uma semana.", look={"bloom": 0.7, "vignette": 0.5, "saturation": 0.15, "contrast": 0.1},
  transitionIn="whip", sky="sunset",
  camera=[cam(21450, [-3.4, 2.0, 8.8], [-3.6, 1.6, 0], 46), cam(24000, [2.2, 2.0, 8.4], [2.2, 1.6, 0], 46, "linear")],
  models=[{"id": "albumina", "model": "lp.van", "position": [-4.5, 0, 0], "rotationY": 1.5708, "height": 1.9, "moveTo": [2.5, 0, 0], "moveFromMs": 21450, "moveToMs": 24000}],
  characters=[glp([-4.5, 1.9, 0], E(21450, "sorrindo"), A(21450, "cheer"), moveTo=[2.5, 1.9, 0], acc=["capacete_aviador"], scale=0.7)]))
# 10 número 1: cérebro
sc.append(d3("cerebro", 24000, 27700, "stage", "Número um: o cérebro. Ela fala com o centro da fome,", look=BODY, transitionIn="flash",
  camera=[cam(24000, [0, 1.2, 5.0], [0.1, 1.05, 0], 45), cam(26133, [0.15, 1.1, 4.4], [0.15, 0.95, 0], 44, "whip"), cam(27700, [0.15, 1.1, 4.2], [0.15, 0.95, 0], 44, "linear")],
  props=[fp("cerebro", "brain", [-0.05, 0, 0], "#F9A8D4", E(24000, "olhar_fixo", 26369, "sorrindo"), scale=1.0),
         pen([0.85, 0, 0.45], E(24000, "sorrindo"), scale=0.4)]))
# 11 vontade de beliscar fica baixinha (filme 1954)
sc.append(br("beliscar", 27700, 30150, "beliscar", EAT, "[ FILME EDUCATIVO · 1954 ]", "e a vontade de beliscar fica baixinha.",
  kb={"from": {"x": 0.5, "y": 0.45, "scale": 1.2}, "to": {"x": 0.5, "y": 0.45, "scale": 1.4}},
  hl=[{"atMs": 28418, "rect": [0.25, 0.35, 0.5, 0.6], "color": "primary", "style": "spotlight", "label": "BELISCAR"}]))
# 12 número 2: estômago (desenho 1926)
sc.append(br("estomago", 30150, 32350, "estomago", FIRES, "[ SERVIÇO DE SAÚDE DOS EUA · 1926 ]", "Número dois: o estômago.",
  kb={"from": {"x": 0.5, "y": 0.45, "scale": 1.15}, "to": {"x": 0.52, "y": 0.45, "scale": 1.35}}, transitionIn="flash",
  hl=[{"atMs": 31225, "rect": [0.3, 0.12, 0.5, 0.7], "color": "accent", "style": "spotlight", "label": "ESTÔMAGO"}]))
# 13 raio-X real em câmera lenta
sc.append(br("raiox", 32350, 34250, "raiox", FIRES, "[ RAIO-X REAL · 1926 ]", "Ele esvazia mais devagar.", rate=0.5,
  kb={"from": {"x": 0.5, "y": 0.5, "scale": 1.15}, "to": {"x": 0.5, "y": 0.55, "scale": 1.3}},
  hl=[{"atMs": 33223, "rect": [0.12, 0.3, 0.6, 0.62], "color": "primary", "style": "box", "label": "MAIS DEVAGAR"}]))
# 14 meio prato = banquete
sc.append(d3("banquete", 34250, 36550, "workshop", "Meio prato já parece um banquete.", look=BODY, transitionIn="whip",
  camera=[cam(34250, [0.4, 1.9, 4.2], [0, 1.0, 0], 44), cam(35436, [0.2, 1.45, 4.0], [0, 1.3, 0], 44, "whip"), cam(36550, [0.2, 1.45, 3.8], [0, 1.3, 0], 44, "linear")],
  models=[{"id": "mesa", "model": "furn.table", "position": [0, 0, 0.6], "scale": 1.9}],
  props=[{"type": "block", "id": "prato", "shape": "cylinder", "position": [0.1, 0.83, 0.75], "size": [0.6, 0.04, 0.6], "color": "#F4EFE6"},
         {"type": "block", "id": "comida", "shape": "sphere", "position": [0.0, 0.88, 0.75], "size": [0.22, 0.1, 0.18], "color": "#D97706"}],
  labels=[lbl("½ PRATO", [0.6, 0.83, 1.0], [0.5, 0.18], rotationX=-1.5708, bg="transparent", fg="#0D1117")],
  characters=[ze([0, 0, -0.1], E(34250, "sorrindo", 35436, "suando_frio"), A(34250, "hold", 35436, "panic"))]))
# 15 número 3: pâncreas (desenho 1926)
sc.append(br("pancreas", 36550, 38800, "pancreas", FIRES, "[ SERVIÇO DE SAÚDE DOS EUA · 1926 ]", "Número três: o pâncreas.", transitionIn="flash",
  kb={"from": {"x": 0.55, "y": 0.55, "scale": 1.15}, "to": {"x": 0.62, "y": 0.62, "scale": 1.4}},
  hl=[{"atMs": 37609, "rect": [0.55, 0.5, 0.42, 0.48], "color": "accent", "style": "spotlight", "label": "PÂNCREAS"}]))
# 16 insulina só quando o açúcar sobe
sc.append(d3("acucar", 38800, 42000, "stage", "Ela manda liberar insulina só quando o açúcar sobe.", look=BODY, transitionIn="layer_wipe",
  camera=[cam(38800, [0, 1.25, 5.6], [0, 1.0, 0], 45), cam(40938, [0, 1.35, 5.0], [0, 1.15, 0], 44, "whip"), cam(42000, [0, 1.35, 4.8], [0, 1.15, 0], 44, "linear")],
  props=[fp("pancreas", "pancreas", [-0.3, 0, 0], "#FBBF24", E(38800, "olhar_fixo", 40938, "gritando"), scale=0.8),
         fp("acucar", "box", [0.8, 0, 0.3], "#F4EFE6", E(38800, "neutro", 40539, "chocado"), scale=0.36, moveTo=[0.8, 1.3, 0.3], moveFromMs=40400, moveToMs=41000)],
  labels=[glow("INSULINA", [-0.3, 1.45, -0.3], [1.3, 0.32], "#22D3EE")],
  particles=[{"atMs": 40990, "kind": "sparkle", "position": [-0.3, 0.9, 0.2], "count": 24, "scale": 0.5}]))
# 17 nasceu pra tratar diabetes
sc.append(d3("diabetes", 42000, 44350, "workshop", "Por isso nasceu pra tratar diabetes.", look=BODY, transitionIn="whip",
  camera=[cam(42000, [0.1, 1.45, 5.2], [0.05, 1.35, 0], 45), cam(44350, [0.1, 1.45, 4.7], [0.05, 1.35, 0], 45, "linear")],
  props=[pen([0.7, 0, 0], E(42000, "sorrindo"), scale=0.62)],
  characters=[medico([-0.5, 0, 0], E(42000, "sorrindo"), A(42000, "point"))]))
# 18 espera... de onde veio isso?
sc.append(d3("espera", 44350, 46700, "workshop", "Espera... de onde veio isso?", look={**BODY, "saturation": -0.5}, transitionIn="zoom", sky="storm",
  camera=[cam(44350, [0.1, 1.45, 4.7], [0.05, 1.35, 0], 45), cam(45242, [-0.3, 1.6, 3.0], [-0.45, 1.55, 0], 40, "whip"), cam(46700, [-0.3, 1.6, 2.8], [-0.45, 1.55, 0], 40, "linear")],
  props=[pen([0.7, 0, 0], E(44350, "pensativo"), scale=0.62)],
  characters=[medico([-0.5, 0, 0], E(44350, "chocado", 45242, "pensativo"), A(44350, "idle"))]))
# 19 de um lagarto (filme 1959)
sc.append(br("lagarto", 46700, 48950, "gila_titulo", GILA, "[ 'THE GIANT GILA MONSTER' · 1959 ]", "De um lagarto. O monstro-de-gila", transitionIn="flash",
  kb={"from": {"x": 0.5, "y": 0.5, "scale": 1.05}, "to": {"x": 0.5, "y": 0.5, "scale": 1.2}},
  hl=[{"atMs": 48234, "rect": [0.08, 0.18, 0.84, 0.64], "color": "accent", "style": "box", "label": "MONSTRO-DE-GILA"}]))
# 20 passa meses sem comer (filme 1959)
sc.append(br("meses", 48950, 50750, "gila_anda", GILA, "[ 'THE GIANT GILA MONSTER' · 1959 ]", "passa meses sem comer.",
  kb={"from": {"x": 0.5, "y": 0.55, "scale": 1.2}, "to": {"x": 0.45, "y": 0.55, "scale": 1.35}},
  hl=[{"atMs": 49258, "rect": [0.1, 0.25, 0.8, 0.6], "color": "primary", "style": "marker", "label": "MESES SEM COMER"}]))
# 21 1992: John Eng e a saliva
sc.append(d3("eng", 50750, 54000, "workshop", "Em 1992, o médico John Eng achou na saliva dele", look=BODY, transitionIn="rewind", transitionLabel="1992",
  camera=[cam(50750, [0.1, 1.4, 6.0], [0.1, 1.25, 0], 45), cam(53172, [0.3, 1.0, 3.3], [0.3, 0.85, 0.1], 42, "whip"), cam(54000, [0.3, 1.0, 3.1], [0.3, 0.85, 0.1], 42, "linear")],
  models=[{"id": "mesa", "model": "furn.table", "position": [0.35, 0, 0], "scale": 1.5}],
  labels=[glow("BRONX · 1992", [0.1, 2.6, -1.8], [1.6, 0.32], "#F59E0B")],
  characters=[eng([-0.2, 0, -0.6], E(50750, "pensativo", 53172, "chocado"), A(50750, "idle", 53172, "point"), facing="right"),
              gila([0.35, 0.5, 0.15], E(50750, "olhar_fixo", 53520, "sorrindo"), A(50750, "idle"), scale=0.5, facing="left")]))
# 22 parecida com o nosso hormônio, só que resistente
sc.append(d3("resistente", 54000, 57650, "stage", "uma molécula parecida com o nosso hormônio, só que resistente.", look=BODY, transitionIn="whip",
  camera=[cam(54000, [0, 1.35, 6.2], [0, 1.3, 0], 45), cam(56410, [0.3, 1.3, 5.8], [0.35, 1.2, 0], 44, "whip"), cam(57650, [0.3, 1.3, 5.6], [0.35, 1.2, 0], 44, "linear")],
  labels=[glow("GLP-1", [-0.65, 2.35, -0.2], [0.85, 0.3], "#22C55E"), glow("EXENDINA-4", [0.65, 2.35, -0.2], [1.2, 0.3], "#F28C5B")],
  characters=[glp([-0.65, 0, 0], E(54000, "sorrindo", 56410, "chocado"), A(54000, "idle")),
              glp([0.65, 0, 0], E(54000, "sorrindo", 56410, "furioso"), A(54000, "idle", 56410, "cheer"), id="exendina", acc=["capacete_aviador"]),
              enzima([2.6, 0, 0.4], E(55500, "furioso", 56600, "chocado"), A(54000, "walk", 56410, "fall"), moveTo=[1.55, 0, 0.4], facing="left")]))
# 23 2005: o primeiro remédio (PiP)
sc.append({**br("remedio", 57650, 61000, "gila_cabeca", GILA, "[ 'THE GIANT GILA MONSTER' · 1959 ]", "Em 2005, virou o primeiro remédio dessa família.",
  kb={"from": {"x": 0.55, "y": 0.5, "scale": 1.15}, "to": {"x": 0.6, "y": 0.5, "scale": 1.3}}, transitionIn="flash",
  hl=[{"atMs": 59320, "rect": [0.35, 0.15, 0.6, 0.7], "color": "accent", "style": "spotlight", "label": "1º REMÉDIO"}]),
  "sceneType": "hybrid_pip",
  "pip": {"corner": "bottom-left", "bodyColor": "#FDE68A", "accessories": ["oculos"],
          "expressions": [{"atMs": 57650, "expression": "sorrindo"}], "actions": [{"atMs": 57650, "action": "idle"}, {"atMs": 58746, "action": "cheer"}]}})
# 24 nos estudos (filme 1926)
sc.append(br("estudos", 61000, 62600, "fluoroscopio", FIRES, "[ EXAME MÉDICO · 1926 ]", "Nos estudos,",
  kb={"from": {"x": 0.5, "y": 0.45, "scale": 1.15}, "to": {"x": 0.5, "y": 0.45, "scale": 1.3}}))
# 25 perde 15 a 20%
sc.append(d3("peso", 62600, 64850, "stage", "quem usa perde de quinze a vinte por cento do peso.", look=BODY, transitionIn="whip",
  camera=[cam(62600, [0, 1.5, 5.6], [0, 1.45, 0], 46), cam(63869, [0, 1.45, 4.9], [0, 1.4, 0], 45, "whip"), cam(64850, [0, 1.45, 4.7], [0, 1.4, 0], 45, "linear")],
  props=[{"type": "block", "id": "balanca", "shape": "box", "position": [0, 0.1, 0], "size": [1.2, 0.2, 0.9], "color": "#E5E7EB"}],
  labels=[glow("−20%", [0, 0.1, 0.46], [0.6, 0.16], "#22C55E")],
  particles=[{"atMs": 63869, "kind": "sparkle", "position": [0, 1.4, 0.3], "count": 20, "scale": 0.5}],
  characters=[ze([0, 0.2, 0], E(62600, "olhar_fixo", 63500, "sorrindo"), A(62600, "idle", 63500, "cheer"))]))
# 26 parou a caneta, a fome volta
sc.append(d3("parou", 64850, 67350, "stage", "Mas parou a caneta, a fome volta.", look={**BODY, "saturation": -0.2}, sky="storm", transitionIn="zoom",
  camera=[cam(64850, [0, 1.45, 5.8], [0, 1.35, 0], 46), cam(66113, [-0.4, 1.45, 4.8], [-0.45, 1.4, 0], 44, "whip"), cam(67350, [-0.4, 1.45, 4.6], [-0.45, 1.4, 0], 44, "linear")],
  props=[pen([0.6, 0, 0], E(64850, "triste"), scale=0.62, moveTo=[3.2, 0, 0], moveFromMs=65150, moveToMs=66300)],
  characters=[ze([-0.5, 0, 0], E(64850, "neutro", 65406, "chocado", 66113, "suando_frio"), A(64850, "wave", 66113, "panic"))]))
# 27 e boa parte do peso também
sc.append(d3("sanfona", 67350, 69550, "stage", "E boa parte do peso também.", look={**BODY, "saturation": -0.2}, sky="storm", transitionIn="whip",
  camera=[cam(67350, [0.2, 1.45, 5.0], [0, 1.45, 0], 45), cam(69550, [0.2, 1.45, 4.7], [0, 1.45, 0], 45, "linear")],
  props=[{"type": "block", "id": "balanca", "shape": "box", "position": [0, 0.1, 0], "size": [1.2, 0.2, 0.9], "color": "#E5E7EB"}],
  labels=[glow("+ PESO", [0, 0.1, 0.46], [0.6, 0.16], "#EF4444")],
  characters=[ze([0, 0.2, 0], E(67350, "suando_frio", 68275, "triste"), A(67350, "idle"))]))
# 28 só com acompanhamento médico
sc.append(d3("medico", 69550, 72200, "workshop", "Por isso, só com acompanhamento médico.", look=BODY, transitionIn="layer_wipe",
  camera=[cam(69550, [0.1, 1.5, 5.4], [0.05, 1.45, 0], 45), cam(70529, [0, 1.5, 4.7], [-0.05, 1.45, 0], 44, "whip"), cam(72200, [0, 1.5, 4.5], [-0.05, 1.45, 0], 44, "linear")],
  props=[pen([0.7, 0, 0], E(69550, "neutro"), scale=0.6)],
  characters=[medico([-0.45, 0, 0], E(69550, "desconfiado", 70529, "sorrindo"), A(69550, "point", 70529, "wave"))]))
# 29 punchline: o lagarto que quase não come
sc.append(d3("final", 72200, 76500, "field", "No fim, o remédio que abaixa a fome veio de um lagarto que quase não come.",
  look={"bloom": 0.9, "vignette": 0.5, "saturation": 0.15, "contrast": 0.1}, sky="sunset", transitionIn="flash",
  camera=[cam(72200, [0.2, 1.3, 5.6], [0.15, 0.95, 0], 46), cam(74309, [0.15, 0.75, 3.0], [0.1, 0.6, 0], 42, "whip"), cam(76500, [0.15, 0.75, 2.8], [0.1, 0.6, 0], 42, "linear")],
  models=[{"id": "cacto1", "model": "lp.cactus", "position": [-1.6, 0, -2.4], "height": 2.6}, {"id": "cacto2", "model": "lp.cactus", "position": [1.9, 0, -3.2], "height": 2.0},
          {"id": "pedra", "model": "lp.rock_large", "position": [1.5, 0, -1.6], "height": 0.8}],
  props=[pen([0.95, 0, -0.3], E(72200, "sorrindo"), scale=0.5)],
  characters=[gila([-0.45, 0, 0.2], E(72200, "olhar_fixo", 74842, "sorrindo"), A(72200, "idle"), scale=0.9)]))

graphics = [
  {"kind": "volume", "label": "FOME", "startMs": 1600, "endMs": 3400, "y": 0.2, "keys": [{"atMs": 1900, "value": 9}, {"atMs": 3100, "value": 3}], "color": "#22C55E"},
  {"kind": "title_card", "startMs": 5324, "endMs": 7000, "title": "3 LUGARES", "subtitle": "ONDE A CANETA AGE", "y": 0.13, "color": "primary"},
  {"kind": "title_card", "startMs": 11584, "endMs": 12420, "title": "GLP-1", "subtitle": "HORMÔNIO DA SACIEDADE", "y": 0.22, "color": "accent"},
  {"kind": "stat", "startMs": 17035, "endMs": 18350, "value": 2, "suffix": " MIN", "label": "É O QUANTO ELE DURA", "countMs": 400, "y": 0.2, "color": "primary"},
  {"kind": "callout", "startMs": 21700, "endMs": 22850, "text": "PROTEÍNA DO SANGUE", "x": 0.45, "targetY": 0.5, "y": 0.22, "side": "right"},
  {"kind": "stat", "startMs": 22900, "endMs": 23980, "value": 7, "suffix": " DIAS", "label": "A CÓPIA DA CANETA", "countMs": 500, "y": 0.2, "color": "accent"},
  {"kind": "title_card", "startMs": 24094, "endMs": 26000, "title": "1", "subtitle": "CÉREBRO", "y": 0.2, "color": "primary"},
  {"kind": "volume", "label": "FOME", "startMs": 28200, "endMs": 30100, "y": 0.56, "keys": [{"atMs": 28500, "value": 8}, {"atMs": 29300, "value": 2}], "color": "#22C55E"},
  {"kind": "callout", "startMs": 20816, "endMs": 21420, "text": "CÓPIA BLINDADA", "x": 0.36, "targetY": 0.36, "y": 0.2, "side": "right"},
  {"kind": "callout", "startMs": 26789, "endMs": 27650, "text": "CENTRO DA FOME", "x": 0.5, "targetY": 0.42, "y": 0.2, "side": "right"},
  {"kind": "title_card", "startMs": 30221, "endMs": 32300, "title": "2", "subtitle": "ESTÔMAGO", "y": 0.56, "color": "primary"},
  {"kind": "callout", "startMs": 35436, "endMs": 36500, "text": "BANQUETE?!", "x": 0.52, "targetY": 0.45, "y": 0.22, "side": "right"},
  {"kind": "title_card", "startMs": 36635, "endMs": 38750, "title": "3", "subtitle": "PÂNCREAS", "y": 0.56, "color": "primary"},
  {"kind": "callout", "startMs": 40508, "endMs": 41950, "text": "AÇÚCAR", "x": 0.68, "targetY": 0.42, "y": 0.24, "side": "left"},
  {"kind": "year_counter", "startMs": 57691, "endMs": 59900, "from": 1992, "to": 2005, "countMs": 900, "label": "1º REMÉDIO DA FAMÍLIA", "y": 0.58},
  {"kind": "stat", "startMs": 62742, "endMs": 64800, "value": 20, "prefix": "15–", "suffix": "%", "label": "DO PESO, EM MÉDIA", "countMs": 900, "y": 0.2, "color": "accent"},
  {"kind": "volume", "label": "FOME", "startMs": 65900, "endMs": 67300, "y": 0.2, "keys": [{"atMs": 66050, "value": 2}, {"atMs": 66700, "value": 9}], "color": "#EF4444"},
  {"kind": "title_card", "startMs": 70221, "endMs": 72150, "title": "SÓ COM\nMÉDICO", "subtitle": "RECEITA + ACOMPANHAMENTO", "y": 0.2, "color": "accent"},
  {"kind": "volume", "label": "FOME", "startMs": 73600, "endMs": 76450, "y": 0.2, "keys": [{"atMs": 73725, "value": 3}, {"atMs": 75150, "value": 0}], "color": "#22C55E"},
]
stamps = [
  {"atMs": 15324, "toMs": 16380, "text": "CHEGA!", "color": "primary", "x": 0.5, "y": 0.22, "rotation": -8, "size": 120},
  {"atMs": 43162, "toMs": 44340, "text": "REMÉDIO P/\nDIABETES", "color": "accent", "x": 0.5, "y": 0.2, "rotation": -6, "size": 84},
  {"atMs": 56410, "toMs": 57640, "text": "RESISTENTE!", "color": "accent", "x": 0.6, "y": 0.5, "rotation": -7, "size": 96},
  {"atMs": 68275, "toMs": 69540, "text": "EFEITO\nSANFONA", "color": "primary", "x": 0.5, "y": 0.2, "rotation": -8, "size": 100},
]
sfx = [
  {"id": "pop_in", "atMs": 445, "volume": 0.6, "word": "picada"},
  {"id": "whoosh_fast", "atMs": 1500, "volume": 0.45},
  {"id": "cash_tick", "atMs": 2100, "volume": 0.5, "word": "abaixa"}, {"id": "cash_tick", "atMs": 2450, "volume": 0.45}, {"id": "cash_tick", "atMs": 2800, "volume": 0.4},
  {"id": "whoosh_heavy", "atMs": 3400, "volume": 0.5},
  {"id": "whoosh_fast", "atMs": 5290, "volume": 0.5}, {"id": "ding_idea", "atMs": 5324, "volume": 0.5, "word": "três"},
  {"id": "camera_click", "atMs": 7020, "volume": 0.7},
  {"id": "whoosh_fast", "atMs": 10500, "volume": 0.45}, {"id": "pop_in", "atMs": 11584, "volume": 0.55, "word": "GLP-1"},
  {"id": "camera_click", "atMs": 12420, "volume": 0.6},
  {"id": "whoosh_fast", "atMs": 14100, "volume": 0.5}, {"id": "stamp_hit", "atMs": 15324, "volume": 0.9, "word": "chega"},
  {"id": "whoosh_fast", "atMs": 16350, "volume": 0.45}, {"id": "pop_in", "atMs": 17035, "volume": 0.5, "word": "dois"},
  {"id": "cash_tick", "atMs": 18408, "volume": 0.6, "word": "picota"}, {"id": "cash_tick", "atMs": 18530, "volume": 0.6}, {"id": "wood_splinter", "atMs": 18600, "volume": 0.45},
  {"id": "metal_clang", "atMs": 20816, "volume": 0.55, "word": "blindada"},
  {"id": "whoosh_heavy", "atMs": 21420, "volume": 0.5}, {"id": "pop_in", "atMs": 22957, "volume": 0.5, "word": "semana"},
  {"id": "sub_bass_drop", "atMs": 24094, "volume": 0.5, "word": "Número"},
  {"id": "whoosh_fast", "atMs": 26100, "volume": 0.4},
  {"id": "camera_click", "atMs": 27670, "volume": 0.6}, {"id": "cash_tick", "atMs": 28700, "volume": 0.45}, {"id": "cash_tick", "atMs": 29000, "volume": 0.4},
  {"id": "sub_bass_drop", "atMs": 30221, "volume": 0.5, "word": "Número"},
  {"id": "camera_click", "atMs": 32330, "volume": 0.55},
  {"id": "whoosh_fast", "atMs": 34200, "volume": 0.45}, {"id": "boing", "atMs": 35436, "volume": 0.5, "word": "banquete"},
  {"id": "sub_bass_drop", "atMs": 36635, "volume": 0.5, "word": "Número"},
  {"id": "slide_whistle_up", "atMs": 40539, "volume": 0.45, "word": "açúcar"}, {"id": "ding_idea", "atMs": 41000, "volume": 0.45},
  {"id": "whoosh_fast", "atMs": 41950, "volume": 0.45}, {"id": "stamp_hit", "atMs": 43162, "volume": 0.85, "word": "diabetes"},
  {"id": "record_scratch", "atMs": 44463, "volume": 0.6, "word": "Espera"}, {"id": "tension_riser", "atMs": 45100, "volume": 0.4},
  {"id": "vine_boom_soft", "atMs": 46984, "volume": 0.6, "word": "lagarto"},
  {"id": "camera_click", "atMs": 48930, "volume": 0.55},
  {"id": "tape_rewind", "atMs": 50600, "volume": 0.55}, {"id": "pop_in", "atMs": 53520, "volume": 0.5, "word": "saliva"},
  {"id": "whoosh_fast", "atMs": 53950, "volume": 0.45}, {"id": "stamp_hit", "atMs": 56410, "volume": 0.85, "word": "resistente"},
  {"id": "camera_click", "atMs": 57620, "volume": 0.6}, {"id": "cash_register", "atMs": 58600, "volume": 0.5, "word": "virou"},
  {"id": "camera_click", "atMs": 60980, "volume": 0.55},
  {"id": "pop_in", "atMs": 62742, "volume": 0.5, "word": "quinze"}, {"id": "crowd_gasp", "atMs": 63869, "volume": 0.35},
  {"id": "record_scratch", "atMs": 65150, "volume": 0.55, "word": "parou"}, {"id": "cash_tick", "atMs": 66200, "volume": 0.5}, {"id": "cash_tick", "atMs": 66450, "volume": 0.5},
  {"id": "stamp_hit", "atMs": 68275, "volume": 0.85, "word": "peso"},
  {"id": "whoosh_fast", "atMs": 69500, "volume": 0.45}, {"id": "pop_in", "atMs": 70221, "volume": 0.5, "word": "só"},
  {"id": "whoosh_heavy", "atMs": 72150, "volume": 0.5}, {"id": "cash_tick", "atMs": 74000, "volume": 0.45}, {"id": "cash_tick", "atMs": 74600, "volume": 0.4},
  {"id": "vine_boom_soft", "atMs": 75313, "volume": 0.6, "word": "come"},
]
sb = {"slug": "caneta-emagrecedora", "title": "Como a caneta emagrecedora age no corpo", "badge": "CIENCIA", "estrutura": "contagem", "durationMs": 76500,
      "audio": {"narration": f"{S}/audio/narration.mp3", "captions": f"{S}/audio/captions.json", "bgm": {"id": "bgm_quirky", "volume": 0.16}},
      "emphasis": [{"word": w, "color": c} for w, c in [("picada", "primary"), ("fome", "accent"), ("três", "primary"), ("glp-1", "accent"), ("chega", "primary"),
                   ("minutos", "accent"), ("blindada", "primary"), ("semana", "accent"), ("cérebro", "primary"), ("baixinha", "accent"), ("estômago", "primary"),
                   ("devagar", "accent"), ("banquete", "primary"), ("pâncreas", "primary"), ("insulina", "accent"), ("diabetes", "primary"), ("lagarto", "accent"),
                   ("monstro-de-gila", "primary"), ("saliva", "accent"), ("resistente", "primary"), ("vinte", "accent"), ("volta", "primary"), ("médico", "accent"), ("come", "primary")]],
      "stamps": stamps, "graphics": graphics, "scenes": sc, "sfx": sfx}
(HERE / "storyboard.json").write_text(json.dumps(sb, ensure_ascii=False, indent=1))
print("ok", len(sc), "cenas")
