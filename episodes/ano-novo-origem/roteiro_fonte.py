#!/usr/bin/env python3
"""Fonte única do roteiro: gera narration.txt de cada capítulo, versoes/para-leitor.md e roteiro.md."""
from pathlib import Path
R = Path(__file__).resolve().parents[2]; S = "ano-novo-origem"
TIT = "Quem decidiu que o ano começa em 1º de janeiro?"
CAPA = 'Capa: o rosto de Júlio César em mármore, bem de perto; um personagem de desenho com cara de susto; texto "445 DIAS" e tarja vermelha "UM ANO SÓ".'
COMENT = "Pegou a estrada para o ano passado: o que você faria diferente lá? 🐎"
# (título, papel, [(fala, na tela, tipo)])
C = [
("Um ano de 445 dias", "gancho", [
 ("Este é Júlio César. E ele fez um ano durar 445 dias.", "busto de Júlio César, muito perto · texto: 445 dias", "RETRATO"),
 ("Foi em Roma, em 46 antes de Cristo. Oitenta dias a mais do que um ano nosso.", "Fórum Romano · texto: +80 dias", "FOTO"),
 ("Hoje, o ano vira em primeiro de janeiro e ninguém discute.", "fogos numa cidade", "FOTO"),
 ("Só que, no céu, não acontece nada nesse dia. Nenhuma estação começa. Alguém escolheu essa data. Quem?", "a Terra vista do espaço, girando · texto: Quem escolheu?", "GLOBO"),
 ("Por que dezembro quer dizer dez, se ele é o mês doze?", "página antiga de dezembro; acende a camada 1", "PÁGINA"),
 ("O que um muro na Espanha fez com o seu réveillon?", "ruína de muralha; camada 2", "FOTO"),
 ("E por que um menino de catorze anos mexeu nessa data?", "retrato de um menino rei; camada 3", "FOTO"),
 ("Guarde essa: já existiu uma estrada que levava ao ano passado. Dava para ir a cavalo.", "o explorador diante de uma placa de estrada com um ano escrito; camada 4, vermelha", "MAQUETE"),
 ("A primeira pista está na parede da sua casa.", "calendário antigo de perto", "PÁGINA"),
]),
("O mês dez que é doze", "contexto", [
 ("Setembro vem de sete. Outubro, de oito. Novembro, de nove. E dezembro, de dez. Os números estão certos. O começo é que mudou de lugar.", "doze blocos em fila com os nomes; os quatro últimos ganham 7, 8, 9, 10 · camada 1 paga", "MAQUETE"),
 ("Para os romanos antigos, o ano começava em março, o mês de Marte, o deus da guerra. O inverno acabava, e o exército voltava para a estrada.", "estátua de Marte; soldados romanos em relevo · texto: Março, mês de Marte", "FOTO"),
 ("E janeiro e fevereiro? Segundo a tradição romana, no primeiro calendário eles nem existiam. Era só inverno: uns sessenta dias sem nome, que ninguém contava.", "paisagem de inverno · texto: 60 dias sem nome", "FOTO"),
 ("É aquele limbo entre o Natal e o ano novo, em que ninguém sabe que dia é. Só que durava dois meses.", "o personagem largado no sofá com sobras da ceia", "MAQUETE"),
 ("Depois, os dois ganharam nome e lugar na fila. Só que Roma contava os anos pelos seus dois chefes, os cônsules. E eles tomavam posse em quinze de março.", "Cônsules em relevo romano · texto: 15 de março: posse", "FOTO"),
 ("Mudar a posse era mudar o ano. E ela mudou... por causa de uma obra, numa cidade de que quase ninguém ouviu falar.", "globo desce de Roma até a Espanha", "GLOBO"),
]),
("A culpa é do muro", "desenvolvimento", [
 ("Espanha, 154 antes de Cristo. A cidade se chama Segeda. Ela traz os vizinhos para morar ali, e começa um muro de sete quilômetros em volta de tudo.", "globo em Segeda; depois blocos de pedra subindo · texto: 7 km de muro", "GLOBO/MAQUETE"),
 ("Roma manda parar. Existe um tratado: é proibido construir cidade nova.", "documento/inscrição romana · texto: Proibido cidade nova", "FOTO"),
 ("Segeda responde: nova, sim. Mas ninguém falou em aumentar uma que já existe.", "dois personagens frente a frente", "MAQUETE"),
 ("É o vizinho que lê a convenção do condomínio melhor que o síndico. Só que esse síndico tinha legiões.", "o personagem com o papel na mão; atrás do soldado romano aparecem centenas de soldados", "MAQUETE"),
 ("O Senado declara guerra. E esbarra na agenda: o cônsul só assume em quinze de março. Até ele chegar à Espanha, já teria perdido o começo da temporada de guerra.", "Senado romano em pintura; globo com a rota Roma–Espanha", "FOTO/GLOBO"),
 ("Então, em 153 antes de Cristo, Roma faz uma coisa inédita. Puxa a posse para primeiro de janeiro, o mês de Jano, o deus das portas.", "marcador desliza de 15 de março para 1º de janeiro · camada 2 paga", "MAQUETE"),
 ("O cônsul Nobilior chega cedo, com quase trinta mil homens. Cai numa emboscada. Segundo o historiador Apiano, perde seis mil num dia só.", "relevo de batalha · texto: 6 mil mortos", "FOTO"),
 ("Depois, leva dez elefantes até as muralhas de Numância. Uma pedra acerta um deles. O bicho se assusta, os outros também... e atropelam o próprio exército romano.", "elefantes de guerra em gravura · texto: 10 elefantes", "FOTO"),
 ("A campanha foi um desastre. A data ficou.", "ruínas · texto: 1º de janeiro", "FOTO"),
 ("Resolvido, então? Não. Essa data ainda ia ser apagada. E, antes disso, o calendário inteiro quebrou.", "blocos dos meses desabam", "MAQUETE"),
]),
("Por decreto", "desenvolvimento", [
 ("O ano romano tinha 355 dias. Dez a menos do que a volta da Terra em torno do Sol. Para compensar, de vez em quando, os sacerdotes encaixavam um mês extra.", "Terra girando em volta do Sol · texto: 355 dias", "GLOBO"),
 ("Só que os sacerdotes, muitas vezes, eram políticos. E a acusação era esta: o amigo está no poder? Este ano ganha um mês. É o inimigo? Que pena, este ano fica curto.", "relevo de sacerdotes; ampulheta/blocos", "FOTO/MAQUETE"),
 ("É como deixar a torcida da casa decidir os acréscimos.", "personagem pulando com a placa de +27", "MAQUETE"),
 ("E o chefe dos sacerdotes era... Júlio César. Ele passou anos longe, em guerra, e quase ninguém encaixou os meses. O calendário já corria três meses na frente do Sol. A festa da colheita chegava, e o campo ainda estava verde.", "campo ainda verde · texto: 3 meses de erro", "FOTO"),
 ("Em 46 antes de Cristo, ele volta, chama os melhores matemáticos e manda esticar o ano, até o Sol alcançar o calendário.", "busto de César; pintura", "RETRATO"),
 ("Fevereiro já tinha ganhado um mês extra. César enfia mais dois antes de dezembro. São noventa dias além do ano romano comum. Total: 445. O ano mais comprido de que se tem registro.", "fila de blocos cresce; contador até 445", "MAQUETE"),
 ("Dali em diante, 365 dias, e mais um a cada quatro anos. O calendário novo estreia em... primeiro de janeiro.", "moeda de César · texto: 45 a.C.", "FOTO"),
 ("Teve quem não engoliu. Alguém comentou com Cícero que, no dia seguinte, a constelação da Lira ia nascer. Ele respondeu: sim... por decreto.", "busto de Cícero; céu estrelado · texto: Por decreto", "RETRATO/FOTO"),
 ("Agora, era só ninguém mexer mais. Aí veio a Idade Média.", "ruínas de Roma ao entardecer", "FOTO"),
]),
("A estrada para o ano passado", "climax", [
 ("Para muitos cristãos, primeiro de janeiro tinha cara de festa pagã. O ano passou a virar num dia importante para a fé. E cada lugar escolheu o seu.", "catedral medieval; iluminura", "FOTO"),
 ("Natal. O dia 25 de março, quando o anjo falou com Maria. Ou a Páscoa, que muda de data todo ano.", "três pinturas, uma por palavra · texto: Natal / 25 de março / Páscoa", "FOTO"),
 ("Agora, suba no cavalo. É março de 1245, e você sai de Veneza. Aqui, o ano virou no dia primeiro de março. Já é 1245.", "mapa com a rota; placa 1245", "GLOBO/MAQUETE"),
 ("Alguns dias de estrada, e aparece Florença. Lá, o ano só vira no dia 25. Ainda é 1244. Você acaba de chegar ao ano passado.", "vista de Florença; placa muda para 1244 · camada 4 paga", "FOTO/MAQUETE"),
 ("Descanse umas semanas e siga até Pisa, logo ali do lado. Pisa também vira em 25 de março. Só que, lá, a contagem começou um ano antes. Já é 1246.", "torre de Pisa; placa 1246", "FOTO/MAQUETE"),
 ("De lá, corra para a corte do rei da França, antes da Páscoa. E é 1244... de novo.", "rota até a França; placa 1244", "GLOBO"),
 ("Quatro paradas. Três anos diferentes. E você não envelheceu nem dois meses.", "as quatro placas lado a lado", "MAQUETE"),
 ("Quem imaginou uma viagem assim foi o historiador Reginald Poole. O cavaleiro é inventado. Os calendários, não. Florença e Pisa só foram acertar o ano novo em 1750.", "manuscrito com calendário medieval · texto: Até 1750", "PÁGINA"),
 ("Imagine assinar uma dívida: pago no ano que vem. Tá. No ano que vem de quem?", "dois personagens e um papel", "MAQUETE"),
]),
("O rei de catorze anos", "fechamento", [
 ("França, 1564. Em Lyon, o ano vira no Natal. Em Vienne, ali perto, em 25 de março.", "retrato do rei; globo com as duas cidades", "FOTO/GLOBO"),
 ("Em agosto, de viagem pelo reino, o rei manda publicar a ordem: na França inteira, o ano vai começar em primeiro de janeiro. O nome dele é Carlos Nono. A idade... catorze anos. Do lado, quem mandava de verdade: a mãe, Catarina de Médici.", "retrato de Carlos IX menino · camada 3 paga", "FOTO"),
 ("Por que janeiro? Porque, desde Roma, era ele que abria a folha do calendário.", "página de janeiro de um livro medieval · texto: Janeiro, sempre o primeiro", "PÁGINA"),
 ("A Inglaterra só cedeu em 1752. Lá, o ano ia de março a março. Para mudar, foi preciso cortar 1751 em dezembro, com 282 dias.", "Londres no século 18 · texto: 282 dias", "FOTO"),
 ("No Brasil, a República tinha só dois meses quando fez do primeiro de janeiro uma festa nacional.", "praia do Rio antigo; bandeira · texto: 1890", "FOTO"),
 ("E dá para apagar um dia até hoje. Em 2011, Samoa, no Pacífico, quis ficar na mesma data da Austrália, para fazer negócio. O país dormiu na quinta, dia 29 de dezembro... e acordou no sábado, 31. Aquela sexta-feira nunca existiu.", "globo em Samoa; folha do dia 30 some", "GLOBO/MAQUETE"),
 ("Então, quem decidiu? Primeiro, um Senado com pressa. Depois, César, que construiu o ano em volta dessa data. E, por fim, reis como aquele menino, que foram buscá-la de volta.", "as três imagens: Senado, César, Carlos IX", "FOTO"),
 ("O céu nunca marcou nada. À meia-noite, quem vira o ano somos nós. Quase todos juntos, por combinação.", "fogos; Terra à noite", "FOTO"),
 ("E pensar que o empurrão veio de um muro... que nem chegou a ficar pronto.", "ruína da muralha, imagem calma, tela limpa", "FOTO"),
]),
]
if __name__ == "__main__":
    E = R / "episodes" / S; n = 0; t = 0.0
    L = ["# Capa e título", CAPA, f'Título: "{TIT}"', ""]; M = [f"# {TIT} — vídeo longo", "Pergunta central: quem pôs o começo do ano em 1º de janeiro?", "Loop principal: aberto no cap. 1 (\"uma estrada que levava ao ano passado\"), pago no cap. 5.", "Arco: investigacao · Moldura: nenhuma", ""]
    for i, (tit, papel, fs) in enumerate(C, 1):
        d = R / "episodes" / f"{S}-c0{i}"; d.mkdir(parents=True, exist_ok=True)
        (d / "narration.txt").write_text("\n".join(f for f, *_ in fs) + "\n")
        for X in (L, M): X += [f"## Cap. {i} — {tit}" + (f" ({papel})" if X is M else ""), "| Tempo | Texto falado | Na tela |" + (" Tipo |" if X is M else ""), "|---|---|---|" + ("---|" if X is M else "")]
        for f, v, k in fs:
            m = f"{int(t//60)}:{int(t%60):02d}"; L.append(f"| {m} | {f} | {v} |"); M.append(f"| {m} | {f} | {v} | {k} |"); w = len(f.split()); n += w; t += w / 2.42
        L.append(""); M.append(""); t += 2
    L += ["## Comentário fixado do canal", COMENT]
    M += ["## Camadas", "Pergunta 1 → cap. 2 · pergunta 2 → cap. 3 · pergunta 3 → cap. 6 · promessa → cap. 5", "", "## Gancho de comentário", COMENT]
    (E / "versoes/para-leitor.md").write_text("\n".join(L) + "\n")
    v = E / "roteiro_notas.md"; (E / "roteiro.md").write_text("\n".join(M) + "\n" + (v.read_text() if v.exists() else ""))
    (E / "comentario.txt").write_text(COMENT + "\n")
    print(n, "palavras", f"~{int(t//60)}:{int(t%60):02d}")
