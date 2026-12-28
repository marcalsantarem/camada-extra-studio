"""A história da Revolução Cubana (~73s) — episódio vitrine das melhorias da branch `teste`.

Exercita:
  - `auto_sons=True` (SFX automáticos com prioridade, cooldown e anti-metralhadora em `som_documental.py`)
  - `c.trilha_partes(...)` com trilha tensa -> corte para `"silencio"` no pivô -> retomada em `fromSec=81.5` (medido por `ouvir_trilha.py`)
  - Telestração sobre foto (`EscureceFoco`, `FluxoTraco`, `RotuloFio`, `Proibido`)
  - Revelações físicas e descarte (`AmassarLixeira`, `JanelaRasgada`, `Descasca`)
  - Boil em degraus calibrado (`boil="paper"`, `"ink"`, `"type"`)
  - Retrato 2,5D na vertical com palavra-camada gigante atrás do sujeito (`c.retrato(..., palavra="1959")`)
  - Look `noite_duotone` (sombras quentes + médios azulados)
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
AQUI = Path(__file__).resolve().parent
from doc_kit import *

WC = "https://commons.wikimedia.org/wiki/File:"
PD = "Domínio público"

# Referências verificadas no Wikimedia Commons (usadas como manifesto padrão se fetch_broll.py ainda não tiver preenchido)
F = dict(
    granma=("Iate Granma no Museu da Revolução, Havana", "Catskingloves", "CC BY-SA 3.0", WC + "20101118_granma-yatch.jpg"),
    ilha=("Ilha de Cuba vista do espaço", "NASA", PD, WC + "Cuba_Nasa.jpg"),
    batista=("Fulgencio Batista em Washington, 1938", "Harris & Ewing / LoC", PD, WC + "Fulgencio_Batista,_1938.jpg"),
    batista_golpe=("Fulgencio Batista no golpe de 10 de março de 1952", "Acervo histórico de Cuba", PD, WC + "Fulgencio_Batista,_Coup_d%27%C3%A9tat_Camp_Columbia_Press_Conference,_10-Mar-1952._Havana,_Cuba.jpg"),
    moncada=("Fidel Castro preso após o ataque ao Quartel Moncada, 1953", "Arquivo de Cuba", PD, WC + "Fidel_Castro_under_arrest_after_the_Moncada_attack.jpg"),
    che=("Ernesto Che Guevara em Santa Clara, janeiro de 1959", "Arquivo histórico", PD, WC + "Che_SClara.jpg"),
    sierra=("Fidel Castro e guerrilheiros na Sierra Maestra", "Arquivo histórico", PD, WC + "Fidel_Castro_and_his_men_in_the_Sierra_Maestra.jpg"),
    trem=("Memorial do Trem Blindado em Santa Clara", "Wikimedia Commons", "Licença livre", WC + "Tren_Blindado_memorial_in_Santa_Clara_(inside_park).jpg"),
    fidel59=("Fidel Castro em Montreal, 1959", "La Presse / Wikimedia Commons", PD, WC + "Fidel_Castro_Montreal_1959_1.jpg"),
    havana59=("Camilo Cienfuegos e Fidel Castro entram em Havana, 8 jan 1959", "Luis Korda", PD, WC + "Luis_Korda_02.jpg"),
)

(AQUI / "broll").mkdir(exist_ok=True)
manifest_path = AQUI / "broll/manifest.json"
if not manifest_path.exists():
    manifest_path.write_text(
        json.dumps(
            {
                f"{k}.jpg": dict(
                    title=t, author=a, source="Wikimedia Commons", license=l, url=u,
                    file=f"episodes/revolucao-cubana/broll/{k}.jpg",
                )
                for k, (t, a, l, u) in F.items()
            },
            ensure_ascii=False,
            indent=1,
        ) + "\n",
        encoding="utf-8",
    )

c = Short(
    "revolucao-cubana",
    "82 homens num barco para 12: a história da Revolução Cubana",
    arco="cronologico",
    badge="HISTORIA",
    bgm=None,  # controlada em partes via c.trilha_partes()
    auto_sons=True,
    emphasis=[
        ("doze...", "accent"),
        ("1952.", "accent"),
        ("golpe,", "primary"),
        ("lixo.", "primary"),
        ("Moncada.", "accent"),
        ("quinze", "primary"),
        ("Guevara.", "accent"),
        ("Granma,", "accent"),
        ("morreu.", "primary"),
        ("Não.", "accent"),
        ("Rebelde", "accent"),
        ("Santa", "accent"),
        ("1959,", "accent"),
        ("Havana,", "accent"),
    ],
)

# 1. GANCHO — iate Granma + telestração RotuloFio (82 em 12)
c.foto("gancho", c.e("para derrubar"), "granma", (.5, .52, 1.04), (.52, .48, 1.18), look="contraste")
g0, g1 = c.sc[-1]["startMs"], c.sc[-1]["endMs"]
c.sobre(g0 + 350, g1 - 120, P("EscureceFoco", fator=.32, desfoca=2, durMs=260))
c.sobre(g0 + 420, g1 - 120, P("RotuloFio", x=.52, y=.36, texto="82 HOMENS", sub="LOTAÇÃO: 12", dx=-12, dy=150, corpo=38))

# 2. Exército inteiro / ilha de Cuba + FluxoTraco apontando a ilha
c.foto("ilha", c.e("A Revolução"), "ilha", (.5, .5, 1.04), (.54, .48, 1.16), entra="chicote", look="vivo")
i0, i1 = c.sc[-1]["startMs"], c.sc[-1]["endMs"]
c.sobre(i0 + 180, i1 - 100, P("FluxoTraco", pts=[[110, 440], [290, 520], [450, 610], [560, 665]], cor="#EF4444", espessura=9, durMs=620))

# 3. 10 de março de 1952 — AnoGigante com boil="paper"
c.motion(
    "ano52", c.e("Fulgencio Batista"),
    P("AnoGigante", ano="1952", frase="10 de março — golpe em Cuba", foto=c.figura("batista", .5, .28), boil="paper"),
    entra="zoom",
)

# 4. Batista dá golpe e cancela eleições — foto + EscureceFoco + Proibido + RotuloFio
c.foto("golpe", c.e("Um jovem"), "batista_golpe", (.48, .42, 1.04), (.52, .38, 1.16), entra="chicote", look="sepia")
b0, b1 = c.sc[-1]["startMs"], c.sc[-1]["endMs"]
t_canc = max(b0 + 450, c.t("cancela") - 80)
c.sobre(t_canc, b1 - 120, P("EscureceFoco", fator=.45, desfoca=3, durMs=240))
c.sobre(t_canc + 80, b1 - 120, P("Proibido", x=.5, y=.50, tamanho=270, cor="#EF4444", durMs=480))
c.sobre(b0 + 220, b1 - 120, P("RotuloFio", x=.68, y=.34, texto="BATISTA", sub="GOLPE MILITAR", dx=-70, dy=110, corpo=32))

# 5. Fidel tenta na Justiça — pedido vai para o lixo (AmassarLixeira com hold >= 350ms!)
t_lixo = max(650, c.r("lixo.") - 260)
c.motion(
    "justica", c.e("Em vinte"),
    P("AmassarLixeira", titulo="AÇÃO CONTRA O GOLPE", sub="Fidel Castro — Justiça de Cuba, 1952", amassaMs=t_lixo, rotuloLixeira="ARQUIVADO", boil="paper"),
    entra="chicote",
    reconstruction=True,
)

# 6. 26 de julho de 1953 — Quartel Moncada
c.foto("moncada", c.e("Dá tudo"), "moncada", (.46, .42, 1.05), (.54, .38, 1.18), entra="zoom", look="contraste")

# 7. Condenado a 15 anos — NumeroNoticia + Carimbo com boil="ink"
t_15 = max(420, c.r("quinze") - 100)
c.motion(
    "prisao", c.e("Mas sai"),
    P("NumeroNoticia", y=.43, ate=15, texto="anos de prisão", durMs=950, corpo=240),
    P("Carimbo", x=.52, y=.62, ini=t_15, texto="PRESO", cor="#EF4444", corpo=78, giro=-9, boil="ink"),
    entra="chicote",
)

# 8. Anistia em 1955 -> México -> Che Guevara (JanelaRasgada stop-motion 10 qps!)
t_che = max(450, c.r("Guevara.") - 650)
c.motion(
    "mexico", c.e("Em dezembro"),
    P("JanelaRasgada", fora=c.figura("moncada", .5, .4), dentro=c.figura("che", .5, .28, 1.1), fx=.5, fy=.49, abreMs=t_che, durMs=620, raio=.40),
    entra="cobre:diagonal",
)

# 9. Dezembro de 1956 — rota Tuxpan -> Playa Las Coloradas no Mapa
c.motion(
    "travessia", c.e("Encalham no"),
    P(
        "Mapa",
        tema="digital",
        inclina=28,
        camera=[dict(atMs=0, lon=-87.5, lat=21.0, graus=26), dict(atMs=3200, lon=-79.5, lat=20.2, graus=14)],
        territorios=[dict(paises=["Cuba"], origem=[-77.5, 20.0], emMs=200, durMs=750, cor="#EF4444")],
        rotas=[dict(de=[-97.4, 20.95], ate=[-77.7, 19.9], curva=.22, emMs=260, durMs=1400, icone="navio")],
        pinos=[
            dict(em=[-97.4, 20.95], texto="Tuxpan", sub="México", emMs=120, lado="left"),
            dict(em=[-77.7, 19.9], texto="Granma", sub="2 dez 1956", emMs=1450, lado="right"),
        ],
    ),
    entra="chicote",
)

# 10. Mangue, emboscada, ~20 sobreviventes na Sierra Maestra
c.foto("sierra", c.e("Batista chega"), "sierra", (.44, .46, 1.04), (.56, .42, 1.18), entra="zoom", look="contraste")
s0, s1 = c.sc[-1]["startMs"], c.sc[-1]["endMs"]
c.sobre(max(s0 + 400, c.t("vinte") - 80), s1 - 120, P("RotuloFio", x=.50, y=.36, texto="~20 SOBREVIVENTES", sub="DE 82 NO GRANMA", dx=0, dy=120, corpo=32))

# 11. Batista anuncia que Fidel morreu — noite_duotone + EscureceFoco
c.foto("boato", c.e("Espera:"), "batista", (.5, .36, 1.04), (.5, .32, 1.14), entra="chicote", look="noite_duotone")
bo0, bo1 = c.sc[-1]["startMs"], c.sc[-1]["endMs"]
c.sobre(bo0 + 380, bo1 - 120, P("RotuloFio", x=.50, y=.34, texto="BOATO OFICIAL", sub="'FIDEL MORREU'", fundo="#EF4444", cor="#F8FAFC", dx=0, dy=110, corpo=32))

# 12. PIVÔ EM SILÊNCIO NA TRILHA — "Espera: acabou? Não."
t_pivo_ini = c.ini()
c.motion(
    "pivo", c.e("Nas montanhas"),
    P("Manchete", linhas=["ESPERA:", "ACABOU?"], sub="NÃO.", corpo=118, boil="type"),
    entra="cobre:diagonal",
)
t_pivo_fim = c.ini()

# 13. Rádio Rebelde nas montanhas — Descasca (rasgo físico revelando Sierra Maestra) + Espectro de rádio
c.motion(
    "radio", c.e("Em 1958"),
    P("Descasca", cima=c.figura("batista", .5, .3), baixo=c.figura("sierra", .5, .44), direcao="dir", abreMs=260, durMs=680),
    P("Espectro", x=.5, y=.66, ini=720, barras=24, largura=440, altura=96, cor="#F59E0B"),
    entra="chicote",
)

# 14. EUA suspendem armas em 1958 — Mapa + Proibido em boil
c.motion(
    "embargo", c.e("No fim"),
    P(
        "Mapa",
        tema="digital",
        inclina=24,
        camera=[dict(atMs=0, lon=-81.5, lat=28.0, graus=38), dict(atMs=2600, lon=-80.5, lat=24.5, graus=26)],
        territorios=[
            dict(paises=["United States of America"], origem=[-84, 33], emMs=0, durMs=600, cor="#3B82F6"),
            dict(paises=["Cuba"], origem=[-79, 22], emMs=260, durMs=600, cor="#EF4444"),
        ],
        rotas=[dict(de=[-80.2, 25.8], ate=[-82.35, 23.1], curva=.2, emMs=280, durMs=620)],
    ),
    P("Proibido", x=.5, y=.50, ini=max(420, c.r("suspendem") - 80), tamanho=250, cor="#EF4444", durMs=460),
    entra="zoom",
)

# 15. Dezembro de 1958 — Che descarrila o trem blindado em Santa Clara (noite_duotone + FluxoTraco)
c.foto("santa_clara", c.e("Menos de"), "trem", (.42, .52, 1.05), (.58, .48, 1.18), entra="chicote", look="noite_duotone")
sc0, sc1 = c.sc[-1]["startMs"], c.sc[-1]["endMs"]
c.sobre(sc0 + 260, sc1 - 120, P("FluxoTraco", pts=[[590, 690], [430, 610], [280, 535], [160, 480]], cor="#F59E0B", espessura=9, durMs=650))
c.sobre(max(sc0 + 480, c.t("trator") - 120), sc1 - 120, P("RotuloFio", x=.52, y=.36, texto="TREM BLINDADO", sub="SANTA CLARA, DEZ 1958", dx=-20, dy=120, corpo=30))

# 16. Menos de 12 horas depois — 1º de janeiro de 1959, Batista foge de avião
c.motion(
    "fuga", c.e("No dia oito"),
    P(
        "Mapa",
        tema="digital",
        inclina=26,
        camera=[dict(atMs=0, lon=-78.5, lat=21.8, graus=22), dict(atMs=3000, lon=-74.5, lat=20.0, graus=22)],
        territorios=[dict(paises=["Cuba"], origem=[-82, 23], emMs=0, durMs=500, cor="#EF4444")],
        rotas=[dict(de=[-82.36, 23.11], ate=[-69.93, 18.48], curva=.24, emMs=360, durMs=1350, icone="aviao")],
        pinos=[
            dict(em=[-82.36, 23.11], texto="Havana", sub="3h — 1º jan 1959", emMs=160, lado="left"),
            dict(em=[-69.93, 18.48], texto="Rep. Dominicana", sub="exílio", emMs=1450, lado="right"),
        ],
    ),
    entra="chicote",
)

# 17. 8 de janeiro de 1959 — Retrato 2,5D de Fidel com PALAVRA-CAMADA "1959" gigante atrás!
# (Requer `python3 scripts/recorte_retrato.py episodes/revolucao-cubana/broll/fidel59.jpg`)
c.retrato(
    "fidel_1959", c.e("e o barco"), "fidel59",
    lado="right",
    palavra=dict(text="1959", y=.33, size=204, color="#F59E0B", opacity=.92, enterMs=100),
    entra="zoom",
)

# 18. Entrada em Havana (Korda) + retorno ao Granma fechando o loop
t_guerra = c.e("muda a")
c.foto("havana", t_guerra, "havana59", (.52, .32, 1.04), (.58, .28, 1.16), entra="chicote", look="contraste")
c.foto("loop_fim", c.fim(900), "granma", (.52, .48, 1.14), (.5, .52, 1.04), entra="zoom", look="contraste")
lf0, lf1 = c.sc[-1]["startMs"], c.sc[-1]["endMs"]
c.sobre(lf0 + 250, lf1 - 120, P("RotuloFio", x=.5, y=.36, texto="82 EM 12", sub="MUDOU A GUERRA FRIA", dx=0, dy=130, corpo=36))

# Textos do alto (respeitando zona segura e teste do mudo)
c.tit(
    ("gancho", "82 num barco para 12"),
    ("ilha", "Contra um exército", "Cuba"),
    ("golpe", "Eleições canceladas", "10 mar 1952"),
    ("justica", "Pedido recusado", "Justiça de Cuba"),
    ("moncada", "Quartel Moncada", "26 jul 1953"),
    ("prisao", "Condenado"),
    ("mexico", "Exílio e Che Guevara", "México, 1955"),
    ("travessia", "A volta no Granma", "Dezembro de 1956"),
    ("sierra", "Sierra Maestra"),
    ("boato", "Dado como morto"),
    ("radio", "Rádio Rebelde", "Fevereiro de 1958"),
    ("embargo", "EUA cortam armas", "Março de 1958"),
    ("santa_clara", "Santa Clara cai", "Dezembro de 1958"),
    ("fuga", "Batista foge", "1º de janeiro de 1959"),
    ("fidel_1959", "Fidel entra em Havana", "8 de janeiro de 1959"),
    ("havana", "Vitória rebelde", "8 jan 1959"),
    ("loop_fim", "De 12 lugares à Guerra Fria"),
)

# Trilha por partes (bgmParts): tensão -> SILÊNCIO total no pivô -> virada em fromSec=81.5 (ouvir_trilha.py)
c.trilha_partes(
    (0, "bgm_mystery", .14, 0.0, 500),
    (t_pivo_ini, "silencio", 0.0, 0.0, 260),
    (t_pivo_fim, "bgm_quirky", .12, 81.5, 550),
)

# Pontuações manuais principais (os demais cortes/peças entram por autoSounds=True sem metralhadora)
c.sons(
    ("impacto", "gancho"),
    ("impacto", "ano52"),
    ("carimbo", "golpe", max(0, c.t("cancela") - b0)),
    ("papel", "justica", t_lixo),
    ("impacto", "pivo"),
    ("impacto", "santa_clara"),
    ("impacto", "fidel_1959"),
    ("impacto", "loop_fim"),
)

c.salva()
