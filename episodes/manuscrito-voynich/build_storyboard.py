"""Gera storyboard.json do episódio manuscrito-voynich (estrutura transmissao).

Itens do inventário que vieram `faltando` mudam a cena (plano B) em vez de ganhar substituto.
Uso: python3 episodes/manuscrito-voynich/build_storyboard.py
"""
import json, os

SLUG = "manuscrito-voynich"
EP = f"episodes/{SLUG}"
man = json.load(open(f"{EP}/broll/manifest.json"))
CAP = json.load(open(f"{EP}/audio/captions.json"))


def wt(word, after=0):
    for w in CAP:
        if w["startMs"] >= after and w["text"].strip(" .,!?…:").lower() == word:
            return w["startMs"]
    raise KeyError(word)
HOST = "detetive"


def have(f):
    return f in man and os.path.exists(f"{EP}/broll/{f}")


def credit(f):
    m = man[f]
    c = {k: m[k] for k in ("title", "author", "source", "license", "url", "year") if m.get(k)}
    if m.get("site"):
        c["site"] = m["site"]
    return c


def cam(at, pos, look=(0, 1.3, 0), fov=45, ease="inOut"):
    return {"atMs": at, "position": list(pos), "lookAt": list(look), "fov": fov, "ease": ease}


def host(expr, mov, x=-1.0, z=0.0, facing="right", keys=None, variant=HOST):
    h = {"id": f"h{x}{z}", "species": "host", "hostVariant": variant, "position": [x, 0, z], "scale": 1.0,
         "facing": facing, "expressions": [{"atMs": 0, "expression": expr}], "movements": [{"atMs": 0, "movement": mov}]}
    for k in keys or []:
        if "expression" in k:
            h["expressions"].append(k)
        else:
            h["movements"].append(k)
    return h


def s3d(id_, s, e, biome, chars, sky="day", trans="whip", setting="field", push=(0.15, 1.5, 6.2), start=(0, 1.5, 6.6),
        props=None, models=None, labels=None, particles=None, note=None):
    d = {"id": id_, "sceneType": "three_3d", "startMs": s, "endMs": e, "transitionIn": trans, "setting": setting,
         "biome": biome, "sky": [{"atMs": s, "preset": sky}],
         "camera": [cam(s, start), cam(e, push, ease="linear")], "characters": chars}
    if props: d["props"] = props
    if models: d["models"] = models
    if labels: d["labels"] = labels
    if particles: d["particles"] = particles
    if note: d["note"] = note
    return d


def broll(id_, s, e, f, label, kb, trans="flash", hl=None, overlay=("curioso", "apontando"), note=None):
    d = {"id": id_, "sceneType": "archival_broll", "startMs": s, "endMs": e, "transitionIn": trans,
         "image": f"{EP}/broll/{f}", "label": label, "credit": credit(f),
         "kenBurns": {"from": dict(zip("xy", kb[0][:2]), scale=kb[0][2]), "to": dict(zip("xy", kb[1][:2]), scale=kb[1][2])},
         "highlights": hl or []}
    if overlay:
        d["hostOverlay"] = {"corner": "bottom-left", "hostVariant": HOST, "expression": overlay[0], "movement": overlay[1],
                            "display": "sprite", "scale": 1}
    if note: d["note"] = note
    return d


PLANTA, TEXTO, ROSAS, BANHO, PLANTA2 = "voynich_banhos_2.jpg", "voynich_plantas_3.jpg", "voynich_plantas_2.jpg", "voynich_plantas_1.jpg", "voynich_astronomia_2.jpg"
OPEN_KB = ((0.5, 0.42, 1.1), (0.5, 0.38, 1.3))

scenes, graphics, stamps, sfx = [], [], [], []
S = scenes.append


def stamp(at, to, text, color="primary", x=0.6, y=0.3, size=88, rot=-8):
    stamps.append({"atMs": at, "toMs": to, "text": text, "color": color, "x": x, "y": y, "rotation": rot, "size": size})
    sfx.append({"id": "stamp_hit", "atMs": at, "volume": 0.8})


# ── GANCHO: a página real nos primeiros 2s ─────────────────────────────
S(broll("gancho", 0, 2300, PLANTA, "[ SÉCULO XV · ??? ]", OPEN_KB, trans="cut",
        hl=[{"atMs": 700, "rect": [0.08, 0.1, 0.55, 0.3], "style": "lens", "color": "accent"}], overlay=("chocado", "apontando"),
        note="Ninguém no mundo consegue ler esse livro."))
stamp(900, 2250, "ILEGÍVEL", y=0.62, x=0.62)
S(s3d("tentativa", 2300, 4150, "biblioteca", [host("desconfiado", "andando")], sky="night", trans="whip",
      note="E não foi falta de tentativa (placar entra)"))
# ── ROUND 1 ────────────────────────────────────────────────────────────
S(s3d("r1-escriba", 4150, 6100, "medieval", [host("curioso", "apontando")], sky="sunset", trans="layer_wipe",
      props=[{"type": "face_prop", "id": "pergaminho", "kind": "paper", "position": [0.8, 0.9, -0.3], "scale": 0.9,
              "expressions": [{"atMs": 0, "expression": "pensativo"}]}],
      note="Primeiro round: alguém escreve 240 páginas"))
graphics.append({"kind": "title_card", "startMs": 4200, "endMs": 6050, "y": 0.18, "title": "1º ROUND", "subtitle": "O LIVRO É ESCRITO", "color": "accent"})
S(broll("escrita", 6100, 8300, TEXTO, "[ MS 408 · ESCRITA DESCONHECIDA ]", ((0.4, 0.3, 1.3), (0.4, 0.25, 1.7)), trans="cut",
        hl=[{"atMs": 6400, "rect": [0.1, 0.08, 0.6, 0.18], "style": "marker", "color": "accent"}]))
graphics.append({"kind": "stat", "startMs": 6150, "endMs": 8250, "y": 0.2, "value": 240, "suffix": "", "label": "PÁGINAS", "countMs": 800, "color": "accent"})
S(s3d("carbono", 8300, 10400, "laboratorio", [host("curioso", "segurando")],
      trans="whip", props=[{"type": "face_prop", "id": "amostra", "kind": "paper", "position": [0.8, 1.0, -0.3], "scale": 0.7,
                             "expressions": [{"atMs": 0, "expression": "neutro"}]}],
      particles=[{"atMs": 9700, "kind": "sparkle", "position": [0.8, 1.2, -0.3], "count": 30}],
      note="O carbono do pergaminho diz:"))
S(s3d("carbono-close", 10400, 12550, "laboratorio", [host("chocado", "apontando", x=-1.05)], trans="cut", start=(0.25, 1.5, 6.0), push=(0.3, 1.5, 5.7),
      props=[{"type": "face_prop", "id": "amostra2", "kind": "paper", "position": [0.8, 1.0, -0.3], "scale": 0.7,
              "expressions": [{"atMs": 0, "expression": "chocado"}]}], note="entre 1404 e 1438"))
graphics.append({"kind": "year_counter", "startMs": 8400, "endMs": 12450, "y": 0.16, "from": 1404, "to": 1438, "countMs": 2400,
                 "label": "CARBONO-14 · PERGAMINHO"})
S(broll("planta", 12550, 14700, PLANTA2, "[ ESPÉCIE DESCONHECIDA ]", ((0.55, 0.5, 1.4), (0.55, 0.48, 1.8)), trans="flash",
        hl=[{"atMs": 12900, "rect": [0.3, 0.12, 0.45, 0.6], "style": "circle", "color": "primary", "label": "ESPÉCIE ???"}],
        overlay=("desconfiado", "apontando")))
if have(BANHO):
    S(broll("piscinas", 14700, 16700, BANHO, "[ AS PISCINAS VERDES ]", ((0.5, 0.35, 1.3), (0.5, 0.3, 1.6)), trans="cut",
            hl=[{"atMs": 15100, "rect": [0.35, 0.08, 0.35, 0.55], "style": "box", "color": "accent"}], overlay=("chocado", "apontando")))
else:  # plano B: sem a página, a frase fica só com a planta
    S(broll("piscinas", 14700, 16700, ROSAS, "[ MS 408 ]", ((0.5, 0.5, 1.2), (0.5, 0.45, 1.5)), trans="cut"))
S(s3d("ponto1", 16700, 18000, "estadio", [host("furioso", "em_panico")], sky="night", trans="whip", note="Ponto pro livro."))
sfx.append({"id": "vine_boom_soft", "atMs": 16750, "volume": 0.9, "word": "ponto"})
# ── ROUND 2: imperador ─────────────────────────────────────────────────
graphics.append({"kind": "title_card", "startMs": 18050, "endMs": 20400, "y": 0.18, "title": "2º ROUND", "subtitle": "RODOLFO II · IMPERADOR", "color": "accent"})
if have("rodolfo_ii_1.jpg"):
    S(broll("imperador", 18000, 20600, "rodolfo_ii_1.jpg", "[ RODOLFO II · PRAGA ]", ((0.5, 0.35, 1.1), (0.5, 0.3, 1.35)), trans="layer_wipe",
            overlay=("curioso", "apontando")))
else:  # plano B: corte de museu, sem rosto
    S(s3d("imperador", 18000, 20600, "museu", [host("curioso", "andando")], trans="layer_wipe"))
S(s3d("fortuna", 20600, 25000, "museu", [host("chocado", "segurando", x=-0.9)], sky="day", trans="whip",
      props=[{"type": "face_prop", "id": "bau", "kind": "box", "position": [0.85, 0.45, -0.2], "scale": 0.9, "color": "#B45309",
              "expressions": [{"atMs": 0, "expression": "sorrindo"}]}],
      particles=[{"atMs": 21700, "kind": "sparkle", "position": [0.85, 1.0, -0.2], "count": 40}],
      note="colecionador de esquisitices, teria pago uma fortuna"))
graphics.append({"kind": "title_card", "startMs": 21400, "endMs": 23450, "y": 0.2, "title": "UMA FORTUNA", "subtitle": "SEGUNDO UMA CARTA DE 1665", "color": "primary"})
sfx.append({"id": "cash_register", "atMs": wt("fortuna"), "volume": 0.8, "word": "fortuna"})
stamp(23650, 24950, "SEM TRADUÇÃO", y=0.3)
sfx.append({"id": "vine_boom_soft", "atMs": wt("traduziu"), "volume": 0.8, "word": "traduziu"})
# ── ROUND 3: Voynich ───────────────────────────────────────────────────
S(s3d("r3-1912", 25000, 27450, "cidade_pequena", [host("curioso", "andando")], sky="sunset", trans="layer_wipe",
      note="Terceiro round: 1912, perto de Roma"))
graphics.append({"kind": "year_counter", "startMs": 25050, "endMs": 27400, "y": 0.16, "from": 1665, "to": 1912, "countMs": 1100, "label": "3º ROUND"})
if have("wilfrid_voynich_1.jpg"):
    S(broll("livreiro", 27450, 29900, "wilfrid_voynich_1.jpg", "[ WILFRID VOYNICH · LIVREIRO ]", ((0.5, 0.35, 1.1), (0.5, 0.3, 1.35)),
            overlay=("curioso", "apontando")))
else:  # plano B: sem rosto, a compra vira cena 3D
    S(s3d("livreiro", 27450, 29900, "biblioteca", [host("curioso", "segurando")], trans="whip"))
S(broll("nome", 29900, 31950, BANHO, "[ MS 408 · AS PISCINAS ]", ((0.5, 0.42, 1.2), (0.5, 0.4, 1.45)), trans="cut", overlay=("curioso", "parado")))
graphics.append({"kind": "title_card", "startMs": 29950, "endMs": 31900, "y": 0.2, "title": "MANUSCRITO VOYNICH", "color": "accent"})
S(s3d("18anos", 31950, 35200, "biblioteca", [host("suando_frio", "parado", keys=[{"atMs": 33650, "expression": "chocado"}, {"atMs": 33650, "movement": "caindo"}])],
      sky="night", trans="whip", note="Tenta por dezoito anos. Morre sem ler uma linha."))
graphics.append({"kind": "year_counter", "startMs": 32000, "endMs": 33600, "y": 0.16, "from": 1912, "to": 1930, "countMs": 1400, "label": "TENTANDO LER"})
stamp(33700, 35150, "0 LINHAS", y=0.3)
# ── ROUND 4: Friedman ──────────────────────────────────────────────────
if have("friedman_1.jpg"):
    S(broll("friedman", 35200, 37700, "friedman_1.jpg", "[ WILLIAM FRIEDMAN · DECIFRADOR ]", ((0.5, 0.35, 1.1), (0.5, 0.3, 1.4)),
            trans="layer_wipe", overlay=("curioso", "apontando")))
else:  # plano B: a sala de guerra em 3D
    S(s3d("friedman", 35200, 37700, "base_militar", [host("curioso", "andando", variant="soldado_guerra")], trans="layer_wipe"))
S(s3d("equipe", 37700, 38950, "base_militar", [host("curioso", "segurando", variant="soldado_guerra")], trans="whip", note="monta uma equipe"))
graphics.append({"kind": "flow_nodes", "startMs": 35300, "endMs": 38900, "y": 0.18, "title": "4º ROUND",
                 "nodes": [{"label": "CÓDIGO JAPONÊS ✔"}, {"label": "VOYNICH ?", "atMs": 37200}]})
S(s3d("perde", 38950, 40550, "base_militar", [host("furioso", "em_panico")], sky="storm", trans="cut",
      particles=[{"atMs": 39600, "kind": "dust", "position": [-1.0, 0.1, 0], "count": 16, "scale": 0.6}]))
stamp(39600, 40500, "PERDEU", y=0.3, size=100)
# ── ROUND 5: computadores ──────────────────────────────────────────────
S(s3d("computadores", 40550, 43550, "escritorio", [host("curioso", "apontando")], sky="night", trans="whip",
      models=[{"id": "tela", "model": "furn.computerScreen", "position": [0.9, 0.75, -0.3], "rotationY": -0.5, "height": 0.6},
              {"id": "mesa", "model": "furn.desk", "position": [0.9, 0, -0.3], "rotationY": -0.5, "height": 0.75}],
      note="Quinto round: computadores e inteligência artificial"))
graphics.append({"kind": "title_card", "startMs": 40600, "endMs": 43450, "y": 0.18, "title": "5º ROUND", "subtitle": "COMPUTADORES · IA", "color": "accent"})
S(s3d("decifrei", 43550, 47300, "estudio_tv", [host("desconfiado", "parado")], trans="cut",
      labels=[{"text": "DECIFRADO!", "position": [0.9, 1.6, -0.5], "size": [1.5, 0.45], "bg": "#EF4444", "fg": "#FFFFFF"}],
      note="Toda hora alguém grita: decifrei! Nunca se confirma."))
stamp(45950, 47250, "NUNCA CONFIRMADO", y=0.3, size=76)
# ── VIRADA ─────────────────────────────────────────────────────────────
S(s3d("espera", 47300, 50050, "biblioteca", [host("desconfiado", "parado", x=-0.6)], sky="night", trans="zoom",
      start=(0, 1.5, 5.4), push=(0, 1.5, 4.9), note="Espera… e se a gente estiver jogando o jogo errado?"))
sfx.append({"id": "record_scratch", "atMs": 47350, "volume": 0.9, "word": "espera"})
S(broll("lingua", 50050, 52150, TEXTO, "[ MS 408 · TEXTO ]", ((0.45, 0.45, 1.4), (0.45, 0.4, 1.8)), trans="flash",
        hl=[{"atMs": 50300, "rect": [0.1, 0.35, 0.65, 0.12], "style": "marker", "color": "primary"}], overlay=("curioso", "apontando")))
graphics.append({"kind": "title_card", "startMs": 50100, "endMs": 52100, "y": 0.2, "title": "PARECE LÍNGUA", "subtitle": "MAS NINGUÉM LÊ", "color": "primary"})
CARTAO = {"type": "shape", "id": "cartao", "position": [0.75, 1.1, -0.2], "color": "#D6C7A1",
          "parts": [{"kind": "box", "size": [1.1, 0.8, 0.03]},
                    {"kind": "array", "count": 4, "step": [0.24, 0, 0], "offset": [-0.36, 0.2, 0], "of": {"kind": "box", "size": [0.12, 0.08, 0.05], "color": "#1F2937"}},
                    {"kind": "array", "count": 4, "step": [0.24, 0, 0], "offset": [-0.3, -0.05, 0], "of": {"kind": "box", "size": [0.12, 0.08, 0.05], "color": "#1F2937"}},
                    {"kind": "array", "count": 4, "step": [0.24, 0, 0], "offset": [-0.36, -0.28, 0], "of": {"kind": "box", "size": [0.12, 0.08, 0.05], "color": "#1F2937"}}]}
S(s3d("cartao", 52150, 54700, "laboratorio", [host("curioso", "apontando")], trans="whip", props=[CARTAO],
      note="Em 2004, um pesquisador fabricou um texto… usando um cartão cheio de furos"))
graphics.append({"kind": "year_counter", "startMs": 52200, "endMs": 54650, "y": 0.16, "from": 1912, "to": 2004, "countMs": 900, "label": "UM CARTÃO COM FUROS"})
S(s3d("cartao-close", 54700, 56650, "laboratorio", [host("chocado", "segurando")], trans="cut", props=[CARTAO],
      start=(0.4, 1.5, 5.4), push=(0.5, 1.5, 5.0),
      particles=[{"atMs": 55200, "kind": "sparkle", "position": [0.75, 1.1, 0], "count": 30}]))
S(broll("sem-sentido", 56650, 58750, TEXTO, "[ MS 408 ]", ((0.5, 0.5, 1.2), (0.5, 0.5, 1.5)), trans="flash", overlay=("desconfiado", "parado")))
stamp(57250, 58700, "SEM SENTIDO?", y=0.3)
# ── DILEMA + PLACAR FINAL ──────────────────────────────────────────────
S(s3d("lingua-perdida", 58750, 60200, "ruinas", [host("curioso", "andando")], sky="sunset", trans="cut"))
graphics.append({"kind": "title_card", "startMs": 58800, "endMs": 60150, "y": 0.18, "title": "LÍNGUA PERDIDA?", "color": "secondary"})
graphics.append({"kind": "title_card", "startMs": 60250, "endMs": 62450, "y": 0.18, "title": "OU GOLPE?", "subtitle": "PRA VENDER CARO A UM IMPERADOR", "color": "primary"})
S(s3d("golpe", 60200, 62500, "tribunal", [host("desconfiado", "apontando")], trans="whip", note="ou golpe pra arrancar dinheiro de um imperador"))
S(s3d("placar-final", 62500, 65150, "estadio", [host("chocado", "pulando")], sky="night", trans="layer_wipe",
      particles=[{"atMs": 63100, "kind": "sparkle", "position": [0, 2.0, -1], "count": 60}]))
sfx.append({"id": "crowd_gasp", "atMs": 63050, "volume": 0.8, "word": "livro"})
if have("beinecke_1.jpg"):
    S(broll("yale", 65150, 68250, "beinecke_1.jpg", "[ BIBLIOTECA BEINECKE · YALE ]", ((0.5, 0.45, 1.1), (0.5, 0.42, 1.3)),
            overlay=("curioso", "apontando")))
else:  # plano B: o host convida, sem foto de prédio
    S(s3d("yale", 65150, 68250, "biblioteca", [host("curioso", "apontando", facing="camera", x=-0.8)], trans="whip"))
graphics.append({"kind": "title_card", "startMs": 65200, "endMs": 68200, "y": 0.2, "title": "DE GRAÇA NA INTERNET", "subtitle": "QUER TENTAR?", "color": "accent"})
# ── LOOP: volta à mesma página do gancho ───────────────────────────────
S(broll("loop", 68250, 71400, PLANTA, "[ SÉCULO XV · ??? ]", OPEN_KB, trans="flash", overlay=("chocado", "apontando")))
stamp(69400, 71350, "ILEGÍVEL", y=0.62, x=0.62)

# transições e entradas de foto
for sc in scenes[1:]:
    sid = "camera_click" if sc["sceneType"] == "archival_broll" else "whoosh_fast"
    sfx.append({"id": sid, "atMs": sc["startMs"], "volume": 0.55})
sfx.append({"id": "tension_riser", "atMs": 45900, "volume": 0.6})
for at in (16748, 23596, 33650, 39601, 45905):
    sfx.append({"id": "ding_idea" if at == 16748 else "pop_in", "atMs": at, "volume": 0.6})
sfx.sort(key=lambda c: c["atMs"])

sb = {
    "slug": SLUG,
    "title": "O livro que ninguém no mundo consegue ler",
    "format": "vertical", "fps": 30, "badge": "MISTERIOS", "hostVariant": HOST, "brandWatermark": True,
    "estrutura": "transmissao", "formato": "padrao", "durationMs": 71400,
    "audio": {"narration": f"{EP}/audio/narration.mp3", "captions": f"{EP}/audio/captions.json",
              "bgm": {"id": "bgm_mystery", "volume": 0.2}},
    "scoreboard": {"left": "LIVRO", "right": "HUMANIDADE", "leftColor": "accent", "rightColor": "secondary", "fromMs": 2400, "live": True,
                   "keys": [{"atMs": 2400, "left": 0, "right": 0, "caption": "600 ANOS DE JOGO"},
                            {"atMs": 16748, "left": 1, "right": 0, "caption": "1º ROUND"},
                            {"atMs": 23596, "left": 2, "right": 0, "caption": "2º ROUND"},
                            {"atMs": 33650, "left": 3, "right": 0, "caption": "3º ROUND"},
                            {"atMs": 39601, "left": 4, "right": 0, "caption": "4º ROUND"},
                            {"atMs": 45905, "left": 5, "right": 0, "caption": "5º ROUND"},
                            {"atMs": 63016, "left": 5, "right": 0, "caption": "ATÉ HOJE", "final": True}]},
    "emphasis": [{"word": w, "color": c} for w, c in [("ninguém", "primary"), ("1404", "accent"), ("1438", "accent"), ("fortuna", "accent"),
                                                        ("1912", "accent"), ("voynich", "primary"), ("perde", "primary"), ("decifrei", "primary"),
                                                        ("espera…", "primary"), ("2004", "accent"), ("golpe", "primary"), ("zero", "accent")]],
    "graphics": graphics, "stamps": stamps, "scenes": scenes, "sfx": sfx,
}
json.dump(sb, open(f"{EP}/storyboard.json", "w"), ensure_ascii=False, indent=1)
print("cenas:", len(scenes), "· gráficos:", len(graphics), "· carimbos:", len(stamps), "· sfx:", len(sfx))
print("plano B:", [f for f in ("rodolfo_ii_1.jpg", "wilfrid_voynich_1.jpg", "friedman_1.jpg", "beinecke_1.jpg") if not have(f)])
