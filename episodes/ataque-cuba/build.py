"""Primeiro Short jornalístico (badge NOTICIA): ataque dos EUA a Cuba, 28/12/2026. Peças em motion10.tsx."""
import sys, json; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
AQUI = Path(__file__).resolve().parent
from doc_kit import *

WC = "https://commons.wikimedia.org/wiki/File:"
F = dict(
    havana_rua=("Moradores com lanternas em Havana, 28/12/2026", "AFP, via O Tempo", "Uso jornalístico", "https://www.otempo.com.br/mundo/2026/12/28/moradores-de-havana-relatam-panico-e-fumaca-densa-apos-ataque-dos-eua-ao-porto-da-capital-cubana"),
    moradores=("Moradores de Casablanca na entrada do estaleiro, 28/12/2026", "Yamil Lage/AFP", "Uso jornalístico", "https://www.brasildefato.com.br/2026/12/28/agressao-dos-eua-a-cuba-o-que-se-sabe-ate-agora-sobre-o-ataque-do-governo-trump-a-havana/"),
    estaleiro=("Estaleiro no porto de Havana, 28/12/2026", "reprodução CNBC-TV18", "Uso jornalístico", "https://www.youtube.com/watch?v=JNZC6uPMMc8"),
    imagem_eua=("Imagem publicada por Donald Trump, 28/12/2026", "Governo dos EUA, via AFP", "Uso jornalístico", "https://www.youtube.com/watch?v=-Ff7qNJqWc4"),
    havana_dia=("Havana na manhã de 28/12/2026", "reprodução AP", "Uso jornalístico", "https://www.youtube.com/watch?v=F0_tOiQD7t0"),
    canel=("Miguel Díaz-Canel, 2023", "Khamenei.ir", "CC BY 4.0", WC + "Visit_by_Cuban_President_Miguel_Díaz-Canel_to_Khamenei's_office_in_2023_(8)_(cropped).jpg"),
    canel2=("Miguel Díaz-Canel, 2018", "Presidência da Rússia", "CC BY 4.0", WC + "Miguel_Díaz-Canel_(2018-11-02).jpg"),
    trump=("Donald Trump, retrato oficial, 2025", "Casa Branca", "Domínio público", WC + "Official_Presidential_Portrait_of_President_Donald_J._Trump_(2025).jpg"),
    f35=("F-35A em voo (arquivo)", "Força Aérea dos EUA", "Domínio público", WC + "F-35A_flight_(cropped).jpg"),
    porcos=("Avião B-26 na operação da Baía dos Porcos, 1961", "CIA", "Domínio público", WC + "BayofPigsPrep2.jpg"),
    satelite=("Havana vista do espaço", "NASA", "Domínio público", WC + "La_Habana_Nasa.jpg"),
    capitolio=("Capitólio dos EUA", "Wikimedia Commons", "Licença livre", "https://en.wikipedia.org/wiki/United_States_Capitol"),
)
(AQUI / "broll/manifest.json").write_text(json.dumps({f"{k}.jpg": dict(title=t, author=a, source="Wikimedia Commons" if "wikimedia" in u else a, license=l, url=u, file=f"episodes/ataque-cuba/broll/{k}.jpg") for k, (t, a, l, u) in F.items() if (AQUI / f"broll/{k}.jpg").exists()}, ensure_ascii=False, indent=1) + "\n")

c = Short("ataque-cuba", "EUA atacam Cuba: o que se sabe até agora", arco="investigacao", badge="NOTICIA", bgm="bgm_mystery", volume=.1,
          emphasis=[("bombardearam", "primary"), ("1961.", "accent"), ("F-35", "accent"), ("estaleiro", "accent"), ("nega.", "primary"), ("falsa.", "primary"), ("condenou", "accent"), ("guerra,", "accent")])
A = 120
HAV = [-82.35, 23.13]
CUBA = dict(paises=["Cuba"], origem=HAV, cor="#EF4444")
c.foto("gancho", c.t("Explosões") - A, "moradores", (.32, .5, 1.04), (.42, .5, 1.2), look="natural")
c.motion("mapa", c.t("É") - A, P("Mapa", tema="satelite", camera=[dict(atMs=0, lon=-80, lat=27, graus=30), dict(atMs=2600, lon=-81.6, lat=23.4, graus=9)], territorios=[dict(CUBA, emMs=250, durMs=1500)], pinos=[dict(em=HAV, texto="HAVANA", emMs=700)]), entra="falha")
c.motion("desde", c.t("desde") - A, P("NumeroNoticia", y=.45, ate=65, texto="anos", durMs=1100), entra="chicote")
c.motion("porcos", c.e("O que"), P("AnoGigante", ano="1961", frase="A invasão da Baía dos Porcos", foto=c.figura("porcos", .5, .3)), entra="zoom")
c.motion("sabe", c.t("Segundo") - A, P("Manchete", linhas=["O QUE", "SE SABE", "ATÉ AGORA"], corpo=104), entra="cobre:diagonal")
c.foto("f35", c.t("trinta") - A, "f35", (.45, .5, 1.05), (.4, .52, 1.3))
c.motion("bombas", c.e("de fora"), P("NumeroNoticia", y=.45, ate=32, texto="bombas guiadas"), entra="zoom")
c.motion("fora", c.e("O alvo") - 350, P("Mapa", tema="digital", inclina=40, camera=[dict(atMs=0, lon=-80, lat=22.5, graus=17), dict(atMs=2300, lon=-80, lat=22.8, graus=13)], territorios=[dict(CUBA, emMs=0, durMs=900)]), entra="chicote")
c.motion("alvo", c.e("Trump diz") - 1900, P("Alvo", rotulo="PORTO DE HAVANA", fx=.56, fy=.45, zoom=[1, 2.3], durMs=900, children=c.figura("satelite")), entra="falha")
c.motion("estaleiro", c.e("Trump diz"), P("Alvo", rotulo="ESTALEIRO MILITAR", fx=.45, fy=.45, zoom=[1.05, 1.3], durMs=2600, mira=330, altura=520, children=c.figura("estaleiro", .3, .5)), entra="zoom")
c.motion("trump", c.e("O governo"), P("Citacao", foto=c.figura("trump", .5, .2), nome="Donald Trump", cargo="presidente dos EUA", aspas=False, frase="Diz que Cuba fazia drones de ataque", emMs=400, passoMs=230), entra="chicote")
c.motion("imagem", c.e("Cuba nega"), P("Alvo", rotulo="IMAGEM DO GOVERNO DOS EUA", fx=.545, fy=.5, topo=260, zoom=[1, 1.35], durMs=3000, altura=535, mira=170, children=c.figura("imagem_eua")), P("Carimbo", y=.36, ini=c.r("não"), texto="SEM CONFIRMAÇÃO", corpo=62, giro=-7), entra="falha")
c.motion("nega", c.e("Segundo ele"), P("Citacao", foto=c.figura("canel", .5, .15), nome="Miguel Díaz-Canel", cargo="presidente de Cuba", frase="Totalmente calunioso e falso", onde="sobre a justificativa dos EUA", emMs=c.r("chama") - 300, passoMs=330, corpo=60), entra="chicote")
c.foto("danos", c.e("Até agora"), "havana_rua", (.5, .5, 1.04), (.52, .5, 1.16), look="natural")
i = c.sc[-1]["startMs"]
c.foto("mortes", c.e("Mas isso"), "havana_dia", (.6, .5, 1.05), (.5, .5, 1.2), look="escuro")
c.sobre(i, c.sc[-1]["endMs"], P("FichaFatos", y=.42, itens=[dict(valor="1", texto="pessoa ferida", emMs=c.t("pessoa") - i), dict(valor="✓", texto="incêndio apagado", emMs=c.t("incêndio") - i), dict(valor="0", texto="mortes registradas até agora", emMs=c.t("nenhuma") - i)]))
c.motion("antes", c.e("Em janeiro"), P("Calendario", y=.4, folhas=["28 DEZ", "NOV", "SET", "JUL", "MAI", "MAR", "JAN"], durMs=1900, tamanho=370), entra="cobre:faixas")
c.motion("janeiro", c.e("Em dezembro"), P("Trecho", antes="Em 29 de janeiro, uma ordem executiva declarou que as ações do governo cubano são uma", frase="ameaça à segurança nacional", depois="e à política externa dos Estados Unidos.", marcaMs=c.r("ameaça"), corpo=46, largura=600), entra="chicote", reconstruction=True)
c.motion("caribe", c.e("E ontem"), P("Mapa", tema="digital", inclina=35, camera=[dict(atMs=0, lon=-76, lat=22, graus=34), dict(atMs=3800, lon=-78, lat=22, graus=22)], territorios=[dict(CUBA, emMs=c.r("sanções") - 300, durMs=900)], pinos=[dict(em=[-79.5, 21.9], texto="NOVAS SANÇÕES", emMs=c.r("sanções") - 200, somemMs=c.r("manobras") - 100), dict(em=[-75, 20.2], texto="MANOBRAS", sub="militares dos EUA", lado="esquerda", emMs=c.r("manobras"))]), entra="chicote")
c.motion("vespera", c.e("O Brasil"), P("Citacao", foto=c.figura("canel2", .5, .2), nome="Miguel Díaz-Canel", cargo="na véspera do ataque", frase="Não queremos guerra, mas não a tememos", onde="27 de dezembro, na rede X", emMs=c.t("escreveu:") + 550 - c.ini(), passoMs=260, corpo=62), entra="zoom")
c.motion("brasil", c.e("Nos Estados"), P("Mapa", tema="digital", camera=[dict(atMs=0, lon=-58, lat=-6, graus=70), dict(atMs=2200, lon=-54, lat=-10, graus=48)], territorios=[dict(paises=["Brazil"], origem=[-47.9, -15.8], emMs=0, durMs=900, cor="#22C55E")], pinos=[dict(em=[-47.9, -15.8], texto="BRASIL CONDENA", lado="esquerda", emMs=c.r("condenou"))]), entra="chicote")
if "capitolio" in c.fotos: c.foto("congresso", c.e("E agora"), "capitolio", (.5, .45, 1.08), (.5, .4, 1.28), look="contraste")
else: c.motion("congresso", c.e("E agora"), P("Manchete", linhas=["SEM AVAL", "DO", "CONGRESSO"], corpo=92), entra="chicote")
c.motion("agora", c.e("Trump promete"), P("Manchete", linhas=["E AGORA?"], corpo=124), entra="cobre:diagonal")
c.motion("lados", c.e("Mas Trump"), P("Versoes", lados=[dict(foto=c.figura("trump", .5, .15), quem="WASHINGTON", diz="Resposta muito mais forte, se Cuba reagir", emMs=0, cor="#3B82F6"), dict(foto=c.figura("canel", .5, .1), quem="HAVANA", diz="Pronta para se defender", emMs=c.t("diz", 2) - 350 - c.ini())]), entra="chicote")
c.motion("contato", c.e("Falta saber"), P("Citacao", foto=c.figura("trump", .5, .2), nome="Donald Trump", cargo="ao site Politico, nesta segunda", frase="Querem conversar", onde="Cuba não confirmou o contato", emMs=c.r("contato,"), passoMs=300, corpo=68), entra="chicote")
c.foto("fim", c.fim(700), "moradores", (.42, .5, 1.2), (.32, .5, 1.04), look="natural")
c.tit(("gancho", "Explosões em Havana", "Hoje, 2h da manhã"), ("mapa", "EUA bombardeiam Cuba", None, dict(size=52)), ("desde", "A ação mais direta em"), ("f35", "Caças F-35", "Segundo os EUA"), ("bombas", "Segundo os EUA"),
      ("fora", "De fora do espaço aéreo", None, dict(size=46)), ("alvo", "O alvo"), ("estaleiro", "Um estaleiro militar"), ("imagem", "A prova?"), ("danos", "O que diz Cuba"), ("mortes", "Até agora"), ("antes", "Não começou hoje"), ("janeiro", "Janeiro"), ("caribe", "Dezembro"), ("brasil", "“Flagrante violação”", "Itamaraty"),
      ("congresso", "E o Congresso?", "Nos EUA"), ("lados", "O que diz cada lado"), ("fim", "Quem dá o próximo passo?"))
c.sobre(0, c.sc[-1]["endMs"], P("Plantao", texto="28 DEZ 2026 · ATÉ 9H30"))
c.sons(("impacto", "gancho"), ("impacto", "mapa"), ("passagem", "desde"), ("impacto", "porcos"), ("impacto", "bombas", 650), ("motor", "f35"), ("passagem", "fora"), ("clique", "alvo", 700), ("toque", "nega"), ("carimbo", "imagem", int(c.sc[[s["id"] for s in c.sc].index("imagem")]["layers"][1]["fromMs"])), ("impacto", "agora"), ("passagem", "lados"), ("impacto", "fim"))
for s in c.sc[4:]: c.efeito("whoosh_fast", s["startMs"] - 170, .12)
c.salva()
