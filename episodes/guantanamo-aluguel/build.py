"""O aluguel de Guantánamo: a gaveta de Fidel. Peças novas (Cheque, Gaveta) em motion11.tsx."""
import sys, json; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
AQUI = Path(__file__).resolve().parent
from doc_kit import *

WC, PD = "https://commons.wikimedia.org/wiki/File:", "Domínio público"
F = dict(
    ilha=("Ilha de Cuba vista do espaço", "NASA", PD, WC + "Cuba_Nasa.jpg"),
    prisao=("Entrada do Camp Delta, prisão de Guantánamo", "Wikimedia Commons", "Licença livre", WC + "Camp_Delta,_Guantanamo_Bay,_Cuba.jpg"),
    portao=("Portão do Camp America, Guantánamo", "Wikimedia Commons", "Licença livre", WC + "Camp_America_gate_-_Guantanamo.jpg"),
    havana=("Rua de Havana", "Wikimedia Commons", "Licença livre", WC + "La_Habana_Cuba.jpg"),
    satelite=("Baía de Guantánamo vista do espaço", "NASA", PD, WC + "Guantanamo_bay_satellite_image.jpg"),
    fronteira=("Cerca da base de Guantánamo", "panoramio", "Licença livre", WC + "U.S-Cuban_Border._Guantanamo_Bay_US_Naval_Base._-_panoramio.jpg"),
    fidel2=("Fidel Castro em Havana, 2003", "Agência Brasil", "CC BY 3.0 BR", WC + "Cuba.FidelCastro.02.jpg"),
    fidel59=("Fidel Castro em Montreal, 1959", "Wikimedia Commons", "Licença livre", WC + "Fidel_Castro_Montreal_1959_1.jpg"),
    korda=("Camilo Cienfuegos e Fidel Castro entram em Havana, 1959", "Luis Korda", PD, WC + "Luis_Korda_02.jpg"),
    palma=("Tomás Estrada Palma, presidente de Cuba em 1903", "Wikimedia Commons", PD, WC + "Portrait_of_Tomás_Estrada_Palma.jpg"),
    predio=("Sede da base naval de Guantánamo, 2010", "Marinha dos EUA", PD, WC + "US_Navy_100506-N-8241M-191_An_aerial_view_of_Bulkeley_Hall_at_Naval_Station_Guantanamo_Bay,_Cuba._Bulkeley_Hall_is_the_naval_station_headquarters_and_administration_building.jpg"),
)
(AQUI / "broll/manifest.json").write_text(json.dumps({f"{k}.jpg": dict(title=t, author=a, source="Wikimedia Commons", license=l, url=u, file=f"episodes/guantanamo-aluguel/broll/{k}.jpg") for k, (t, a, l, u) in F.items()}, ensure_ascii=False, indent=1) + "\n")

c = Short("guantanamo-aluguel", "Por que Fidel tinha uma gaveta cheia de cheques dos EUA", arco="investigacao", bgm="bgm_quirky", volume=.12,
          emphasis=[("gaveta", "accent"), ("aluguel.", "accent"), ("Guantánamo,", "accent"), ("onze", "accent"), ("1903.", "accent"), ("ilegal.", "primary"), ("não", "primary")])
A = 120
GTMO = [-75.15, 19.95]
chq = lambda valor="US$ 4.085", **k: P("Cheque", y=.45, pagador="ESTADOS UNIDOS", favorecido="República de Cuba", valor=valor, **k)
c.motion("gancho", c.e("Fidel Castro"), P("Gaveta", de=.35, ate=.85, abreMs=1500, cheques=9), reconstruction=True)
c.foto("fidel", c.e("Cheia de"), "fidel59", (.5, .4, 1.02), (.5, .36, 1.12), entra="chicote", look="contraste")
c.motion("cheia", c.e("Por que"), P("Gaveta", de=.85, ate=1, abreMs=500, cheques=9, caem=[80, 420, 800, 1150, 1500, 1800]), entra="zoom", reconstruction=True)
c.motion("inimigo", c.e("Uma pista"), P("Mapa", tema="digital", inclina=30, camera=[dict(atMs=0, lon=-82, lat=30, graus=62), dict(atMs=2700, lon=-81, lat=27, graus=36)], territorios=[dict(paises=["United States of America"], origem=[-90, 38], emMs=0, durMs=900, cor="#3B82F6"), dict(paises=["Cuba"], origem=[-80, 22], emMs=c.r("Cuba") - 200, durMs=600, cor="#EF4444")], rotas=[dict(de=[-77, 38.9], ate=[-82.35, 23.1], curva=.25, emMs=c.r("recebia"), durMs=900)]), entra="chicote")
c.motion("pista", c.e("Quatro mil"), chq(datas=["1975", "1984", "1993", "2002", "2011", "2015"], passoMs=300), entra="chicote", reconstruction=True)
c.motion("valor", c.e("É aluguel"), P("NumeroNoticia", y=.45, ate=4085, texto="dólares por ano", durMs=1500, corpo=230), entra="zoom")
c.motion("aluguel", c.e("O imóvel"), P("Manchete", linhas=["É UM", "ALUGUEL"], corpo=128), entra="cobre:diagonal")
c.motion("mapa", c.e("uma base"), P("Alvo", rotulo="GUANTÁNAMO", fx=.895, fy=.655, zoom=[1, 2.1], durMs=1100, altura=560, mira=170, topo=280, children=c.figura("ilha")), entra="chicote")
c.foto("base", c.e("dentro da"), "predio", (.35, .5, 1.05), (.6, .5, 1.2), entra="zoom", look="vivo")
c.foto("ilha", c.e("É lá"), "ilha", (.5, .5, 1.02), (.55, .5, 1.12), entra="chicote", look="vivo", layout="card")
c.foto("prisao", c.e("O terreno"), "prisao", (.17, .5, 1.02), (.62, .5, 1.1), entra="chicote", look="vivo")
c.motion("tamanho", c.e("Sai por"), P("Alvo", rotulo="117 km²", fx=.47, fy=.62, zoom=[1, 1.45], durMs=1700, altura=540, mira=330, topo=290, children=c.figura("satelite")), entra="falha")
c.motion("onze", c.e("O contrato"), P("Rolagem", y=.44, valores=["4085", "340", "11"], em=[0, 250, 650], tamanho=330, rotulo="dólares por dia"), entra="chicote")
c.motion("contrato", c.e("E só"), P("AnoGigante", ano="1903", frase="Presidente Estrada Palma", foto=c.figura("palma", .5, .2)), entra="zoom")
c.foto("saida", c.e("Cuba diz"), "fronteira", (.3, .5, 1.05), (.7, .5, 1.2), entra="chicote", look="escuro")
i = c.sc[-1]["startMs"]
c.sobre(i, c.sc[-1]["endMs"], P("FichaFatos", y=.46, itens=[dict(valor="1", texto="os dois países concordam", emMs=c.t("dois") - i), dict(valor="2", texto="os americanos vão embora", emMs=c.t("americanos") - i)]))
c.motion("ilegal", c.e("Por isso"), P("Citacao", foto=c.figura("fidel2", .55, .55), nome="Fidel Castro", cargo="governou Cuba de 1959 a 2008", aspas=False, frase="Para Cuba, a base é ilegal", emMs=250, passoMs=200, corpo=64), entra="chicote")
c.motion("recusa", c.e("Só um"), chq(datas=["2015"], carimbo="NÃO DESCONTADO", carimboMs=c.r("desconta"), corpo=58), entra="zoom", reconstruction=True)
c.motion("um", c.e("na confusão"), chq(valor="US$ 3.386", datas=["1959"], carimbo="DESCONTADO", carimboMs=c.r("descontado,"), cor="#1C7C46", corpo=66), entra="chicote", reconstruction=True)
c.foto("revolucao", c.e("O resto"), "korda", (.5, .3, 1.04), (.6, .25, 1.2), entra="chicote", look="contraste")
c.motion("resto", c.e("O inquilino"), P("Gaveta", de=1, ate=.25, abreMs=1800, cheques=15), entra="zoom", reconstruction=True)
c.foto("inquilino", c.e("O dono"), "portao", (.5, .45, 1.02), (.5, .45, 1.1), entra="chicote", look="vivo", layout="card")
c.foto("dono", c.e("E, no"), "havana", (.35, .5, 1.04), (.6, .5, 1.18), entra="chicote", look="vivo")
c.motion("fim", c.fim(800), P("Gaveta", de=.35, ate=.85, abreMs=1100, cheques=15, caem=[c.r("chega")]), entra="zoom", reconstruction=True)
c.tit(("gancho", "A gaveta de Fidel"), ("fidel", "Fidel Castro", "Escritório de"), ("cheia", "Cheques dos EUA"), ("inimigo", "Pagos pelo inimigo?"), ("pista", "Sempre o mesmo valor"), ("valor", "Todo ano, igual"), ("mapa", "O imóvel"), ("base", "Base militar dos EUA"), ("ilha", "Dentro de Cuba"), ("prisao", "A prisão famosa", "Guantánamo"), ("tamanho", "Maior que Vitória (ES)"), ("onze", "Aluguel barato"),
      ("contrato", "O contrato"), ("saida", "Só acaba se…", "Contrato de 1903"), ("recusa", "Cuba não desconta"), ("um", "Um só foi descontado"), ("revolucao", "A confusão da revolução", "1959", dict(size=44)), ("resto", "O resto? Gaveta."), ("inquilino", "O inquilino não sai"), ("dono", "O dono não aceita"), ("fim", "Chega outro cheque"))
c.sons(("impacto", "gancho"), ("passagem", "fidel"), ("impacto", "cheia"), ("passagem", "inimigo"), ("clique", "pista"), ("impacto", "valor", 1450), ("impacto", "aluguel"), ("passagem", "mapa"), ("clique", "onze", 650), ("impacto", "contrato"), ("clique", "saida", 700), ("toque", "ilegal"),
       ("carimbo", "recusa", int(c.t("desconta") - next(s["startMs"] for s in c.sc if s["id"] == "recusa"))), ("carimbo", "um", int(c.t("descontado,") - next(s["startMs"] for s in c.sc if s["id"] == "um"))), ("passagem", "revolucao"), ("impacto", "resto"), ("impacto", "fim", int(c.t("chega") + 480 - c.sc[-1]["startMs"])))
for s in c.sc[1:]: c.efeito("whoosh_fast", s["startMs"] - 170, .12)
c.salva()
