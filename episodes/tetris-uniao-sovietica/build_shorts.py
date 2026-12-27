import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from doc_kit import *
L = "tetris-uniao-sovietica"


def teclado():
    c = Short(L + "-teclado", "A palavra que custou milhões: teclado", "investigacao", badge="CIENCIA", emphasis=[("palavra", "accent"), ("Stein.", "primary"), ("videogame.", "accent"), ("multas", "primary"), ("isca.", "accent"), ("teclado.", "primary"), ("milhões.", "accent")], bgm="bgm_quirky", longo=L); e = c.e
    c.foto("abre", e("E ele assinou"), "b_assin", (.3, .5, 1.05), (.5, .5, 1.3))
    c.reusa("assina", e("Moscou"), "c08:papel", .7)
    c.foto("moscou", e("Quem vende"), "v_basilio", (.4, .5, 1.05), (.55, .5, 1.15))
    c.foto("stein", e("Só que ele"), "b_st2", (.5, .5, 1.05), (.5, .45, 1.2))
    c.foto("pc", e("E já tem"), "c64", (.5, .5, 1.0), (.5, .5, 1.12), layout="card")
    c.foto("video", e("O funcionário"), "hvc", (.5, .5, 1.05), (.5, .45, 1.25), look="vivo")
    c.foto("belikov", e("Ele chama"), "b_belikov", (.5, .5, 1.05), (.45, .5, 1.2))
    c.reusa("multas", e("Stein fica"), "c08:papel", .55, None, (.2, -.1))
    c.reusa("briga", e("Belikov resmunga"), "c08:briga", .8)
    c.foto("mao", e("Só que a multa"), "b_mao", (.4, .5, 1.05), (.5, .5, 1.25))
    c.reusa("isca", e("Lá no meio"), "c08:isca", .8)
    c.foto("clausula", e("processador"), "b_clausula", (.4, .5, 1.1), (.55, .5, 1.4))
    c.foto("teclas", e("Agora olha"), "ec", (.5, .5, 1.05), (.5, .6, 1.3))
    c.foto("cade", e("Pronto"), "gbmao", (.5, .5, 1.05), (.5, .5, 1.25), look="vivo")
    c.reusa("separa", e("Os russos"), "c08:separa", .9)
    c.foto("nintendo", e("Todo mundo"), "gbeu", (.5, .5, 1.05), (.5, .5, 1.2), look="vivo")
    c.foto("fim", c.fim(1700), "b_assin", (.5, .5, 1.3), (.35, .5, 1.05))
    c.tit(("abre", "Uma palavra custou caro", "O contrato do Tetris"), ("assina", "E ele assinou"), ("moscou", "O jogo é do governo", "Moscou, 1989"), ("stein", "Robert Stein vende"), ("pc", "Só para computador"), ("video", "E isto aqui?"), ("belikov", "Belikov percebe"), ("multas", "Contrato novo"), ("briga", "Ele briga pela multa"), ("mao", "E assina, aliviado"), ("isca", "A multa era a isca"), ("clausula", "O que é computador?"), ("teclas", "Tem que ter teclado"), ("cade", "Cadê o teclado?"), ("separa", "Não era mais dele"), ("nintendo", "Vai para a Nintendo"))
    c.fecho(c.sc[-1]["startMs"] + 900)
    c.sons(("impacto", "abre"), ("toque", "assina"), ("vento", "moscou"), ("passagem", "stein"), ("clique", "pc"), ("clique", "video"), ("impacto", "belikov"), ("toque", "multas"), ("toque", "briga"), ("passagem", "mao"), ("impacto", "isca"), ("passagem", "clausula"), ("clique", "teclas", 300), ("impacto", "cade"), ("passagem", "separa"), ("toque", "nintendo"), ("carimbo", "fim"))
    c.salva()


def travou():
    c = Short(L + "-travou", "O garoto que fez o Tetris desistir", "fim_primeiro", badge="CIENCIA", emphasis=[("ganhou", "accent"), ("treze", "primary"), ("final.", "accent"), ("escondido,", "primary"), ("trava.", "accent"), ("jogo.", "primary")], bgm="bgm_quirky", longo=L); e = c.e
    c.foto("abre", e("Até encontrar"), "j_nes2", (.45, .5, 1.05), (.45, .5, 1.25))
    c.foto("garoto", e("Esse jogo"), "scuti", (.45, .5, 1.05), (.5, .45, 1.2))
    c.reusa("caem", e("até você"), "c02:caem", .85)
    c.foto("perde", e("Quem inventou"), "nesover", (.45, .5, 1.05), (.45, .5, 1.25))
    c.reusa("noite", e("Alexey"), "c02:noite", .6)
    c.foto("paj", e("E quem"), "b_pajcasa2", (.4, .5, 1.05), (.45, .45, 1.2))
    c.foto("primeiro", e("Num instituto"), "v_tela", (.45, .5, 1.05), (.5, .5, 1.15))
    c.reusa("instituto", e("um psicólogo"), "c03:instituto", .75)
    c.reusa("apaga", e("Não adiantou"), "c03:apaga", .7)
    c.foto("mundo", e("E continuou"), "gbtet", (.4, .5, 1.05), (.5, .5, 1.25))
    c.foto("ganha", e("Até dezembro"), "j_gb2", (.4, .5, 1.05), (.45, .5, 1.2))
    c.foto("scuti", e("Quarenta"), "scuti3", (.5, .5, 1.0), (.5, .5, 1.12), layout="card")
    c.foto("rapido", e("E, de"), "j_nes3", (.45, .5, 1.05), (.45, .5, 1.3))
    c.foto("trava", e("Não foi"), "j_nes4", (.45, .5, 1.2), (.45, .5, 1.22))
    c.reusa("culpa", e("Semanas"), "c03:culpa", .9)
    c.foto("parabens", e("O homem"), "scuti2", (.5, .5, 1.0), (.5, .5, 1.12), layout="card")
    c.foto("fim", c.fim(1700), "paj08b", (.5, .4, 1.05), (.5, .35, 1.2))
    c.tit(("abre", "30 anos sem perder"), ("garoto", "Ele tem 13 anos", "E zerou o Tetris"), ("caem", "Cada vez mais rápido"), ("perde", "Ninguém ganha"), ("noite", "Feito escondido", "Moscou, 1984"), ("paj", "Alexey Pajitnov"), ("primeiro", "O primeiro Tetris"), ("instituto", "Ninguém trabalhava"), ("apaga", "Ele apaga tudo"), ("mundo", "Não adiantou"), ("ganha", "Seguiu ganhando"), ("scuti", "Versão de 1989", "Dezembro de 2023"), ("rapido", "40 minutos sem errar"), ("trava", "A tela trava"), ("culpa", "O jogo desistiu"), ("parabens", "Parabéns do criador"))
    c.fecho(c.sc[-1]["startMs"] + 900)
    c.sons(("impacto", "abre"), ("passagem", "garoto"), ("clique", "caem", 300), ("toque", "perde"), ("passagem", "noite"), ("passagem", "paj"), ("clique", "primeiro"), ("toque", "instituto"), ("clique", "apaga", 300), ("passagem", "mundo"), ("toque", "ganha"), ("subida", "scuti"), ("motor", "rapido"), ("impacto", "trava"), ("toque", "culpa"), ("passagem", "parabens"), ("impacto", "fim"))
    c.salva()


for f in sys.argv[1:] or ["teclado", "travou"]: globals()[f]()
