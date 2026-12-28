import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from doc_kit import *
L = "super-el-nino"


def tomate():
    c = Short(L + "-tomate", "Um mar do outro lado do mundo no preço do tomate", "investigacao", badge="CIENCIA", emphasis=[("tomate", "accent"), ("Niño.", "primary"), ("engarrafamento", "accent"), ("estraga.", "primary"), ("verde.", "accent"), ("luz.", "primary")], bgm="bgm_quirky", longo=L); e = c.e
    c.reusa("abre", e("por causa"), "c09:tomate", .9)
    c.reusa("mar", e("O preço"), "c01:pacifico")
    c.reusa("alta", e("O suspeito"), "c09:alta")
    c.reusa("salada", e("Funciona"), "c09:salada", .9)
    c.foto("quente", e("Esse calor"), "PIA01140", (.3, .5, 1.05), (.3, .5, 1.25), look="vivo")
    c.reusa("jato", e("E o vento"), "c05:jato")
    c.reusa("transito", e("É um engarrafamento"), "c05:transito", .8)
    c.foto("chuva", e("Resultado"), "nuvem_rio", (.5, .5, 1.05), (.65, .5, 1.2))
    c.foto("rio", e("e plantação"), "abc_bote", (.5, .5, 1.05), (.6, .5, 1.2))
    c.foto("agua", e("O tomate atrasa"), "rm1", (.4, .5, 1.05), (.6, .5, 1.2))
    c.reusa("pe", e("Mas teve"), "c09:tomate", .55, None, (.2, -.1))
    c.foto("itaipu", e("as hidrelétricas"), "itaipu", (.5, .5, 1.05), (.6, .5, 1.25), look="vivo")
    c.reusa("represa", e("E a conta"), "c09:represa", .8)
    c.reusa("verde", e("Ou seja"), "c09:bandeira")
    c.reusa("balanca", e("e segurou"), "c09:balanca")
    c.reusa("fim", c.fim(1700), "c09:salada", 1.0, None, (.2, -.1))
    c.tit(("abre", "Por que tão caro?", "Tomate"), ("mar", "Culpa deste mar"), ("salada", "Tem El Niño aqui"), ("quente", "O Pacífico esquenta"), ("jato", "O vento muda"), ("transito", "A chuva não anda"), ("chuva", "E trava aqui"), ("rio", "Cidade alagada"), ("agua", "Plantação também"), ("pe", "O tomate estraga"), ("itaipu", "O outro lado"), ("represa", "Muita água na represa"), ("verde", "Conta de luz: verde"), ("balanca", "Salada sobe, luz segura"))
    c.fecho(c.sc[-1]["startMs"] + 700, "Já no canal")
    c.sons(("impacto", "abre"), ("vento", "mar"), ("clique", "alta", 300), ("toque", "salada"), ("subida", "quente"), ("vento", "jato"), ("motor", "transito"), ("passagem", "chuva"), ("impacto", "rio"), ("passagem", "agua"), ("toque", "pe"), ("passagem", "itaipu"), ("toque", "represa"), ("clique", "verde", 300), ("toque", "balanca"), ("impacto", "fim"))
    c.salva()


def depois():
    c = Short(L + "-depois", "O pior do El Niño pode vir depois do auge", "fim_primeiro", badge="CIENCIA", emphasis=[("auge", "accent"), ("depois.", "primary"), ("maior", "accent"), ("panela:", "primary"), ("2027.", "accent"), ("CEP", "primary")], bgm="bgm_mystery", longo=L); e = c.e
    c.reusa("abre", e("E o pior"), "c01:promessa", 1.0)
    c.foto("mar", e("Parece errado"), "underway", (.5, .5, 1.05), (.55, .5, 1.25), look="vivo")
    c.foto("poa", e("Porto Alegre"), "ca5", (.4, .5, 1.05), (.55, .5, 1.2))
    c.foto("aero", e("Naquele"), "rm2", (.4, .5, 1.05), (.55, .5, 1.25))
    c.reusa("linha", e("Por que a"), "c10:linha"); c.sc[-1]["layers"][0]["scale"] = 1.75
    c.foto("porque", e("Porque o mar"), "boia", (.5, .5, 1.05), (.5, .6, 1.25))
    c.maq("panela", e("Enquanto"), (2.6, 2.9, 8.4), (1.4, 2.6, 7.4), (.2, 1.0, 0), [cil(.95, .7, .85, [0, .6, 0], "#8E9AA5"), cil(.86, .04, .86, [0, .95, 0], "#3E86B8"), bloco([.9, .1, .2], [1.35, .8, 0], "#2B2F36"), cil(1.1, .08, 1.1, [0, .2, 0], "#2B2F36")] + [bola(.07, [-.5 + .2 * i, 1.1 + .1 * (i % 2), .1 * (i % 3)], "#F4F8FF", moves=[dict(atMs=c.ini() + 200 + i * 150, position=[-.5 + .2 * i, 1.1, .1 * (i % 3)]), dict(atMs=c.ini() + 3400 + i * 150, position=[-.45 + .2 * i, 2.6, .1 * (i % 3)])]) for i in range(6)] + [luz([1.2, 2.2, 1.6], i=6, d=6), placa("FOGO: APAGADO", [.1, 1.72, -1.2], 1.6, cor="#D9483B")])
    c.reusa("jato", e("E segura"), "c10:jato")
    c.foto("chuva", e("Por isso"), "raio_rg", (.4, .5, 1.05), (.55, .5, 1.2))
    c.reusa("ondas", e("Isso não"), "c10:ondas", 1.0)
    c.foto("cidade", e("Quer dizer que ainda"), "centro_poa", (.4, .5, 1.05), (.6, .5, 1.2))
    c.foto("defesa", e("Então, faz"), "defesa", (.5, .5, 1.05), (.55, .5, 1.2))
    a = c.ini(); c.motion("sms", e("O auge passa"), P("Baloes", y=.42, s=1.15, largura=520, corpo=44, itens=[dict(texto="Para: 40199", lado="e", emMs=200), dict(texto="00000-000 (seu CEP)", lado="d", emMs=c.t("CEP") - a), dict(texto="Cadastro feito. Defesa Civil", lado="e", emMs=c.t("alerta") - a)]))
    c.reusa("fim", c.fim(1700), "c10:ondas", 1.0, None, (.2, -.1))
    c.tit(("abre", "O auge é agora", "Super El Niño"), ("mar", "O pior pode vir depois"), ("poa", "Porto Alegre", "Maio de 2024"), ("aero", "A maior enchente do RS"), ("porque", "Por que depois?"), ("panela", "O mar é igual panela"), ("jato", "O vento segue forte"), ("chuva", "E segura a chuva"), ("ondas", "O risco volta"), ("cidade", "Pode não repetir"), ("defesa", "Mas não relaxe"), ("sms", "Alerta grátis no celular"), ("linha", "5 meses depois"))
    c.fecho(c.sc[-1]["startMs"] + 900, "Já no canal")
    c.sons(("impacto", "abre"), ("subida", "mar"), ("impacto", "poa"), ("passagem", "aero"), ("clique", "linha", 300), ("vento", "porque"), ("toque", "panela"), ("vento", "jato"), ("impacto", "chuva"), ("passagem", "ondas"), ("passagem", "cidade"), ("toque", "defesa"), ("clique", "sms", 300), ("toque", "fim"))
    c.salva()


for f in sys.argv[1:] or ["tomate", "depois"]: globals()[f]()
